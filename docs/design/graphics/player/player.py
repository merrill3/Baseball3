# The player in Blender (install lines in ../ball/ball.py's header, plus scikit-image). One recipe of dials makes one player.
#   v/bin/python player.py OUT.png swing|pitch --t=0 [--cam=side|front|back|three] [--size=540x540] [--samples=12] [--fine=.42] [--who=NAME]
#   a motion: --from=-1.05 --to=.62 --fps=60 writes OUT_000.png ...; --part=i/n renders every n-th, to split the work
import bpy,numpy as np,sys,math,os,json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,os.path.join(HERE,'../ball')]
import motion as M, body as B
from motion import unit,Z
from mathutils import Matrix,Vector
from ball import Nt
ZOOM=1.
WHO=dict(plain=dict(look={},swing={},pitch={}))
exec(open(os.path.join(HERE,'players.py')).read()) if os.path.exists(os.path.join(HERE,'players.py')) else None
sc=None
def put(n,vfr,m,mat=None):
    v,f,r=vfr; me=bpy.data.meshes.new(n); f=np.asarray(f,'i4'); q=f.shape[1]; me.vertices.add(len(v)); me.vertices.foreach_set('co',np.asarray(v,'f4').ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(len(f),dtype='i4')*q); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(r,'f4').ravel()); me.materials.append(m); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o)
    if mat is not None: o.matrix_world=mat
    return o
def smooth_n(o,k): m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=k; return o
def frame(x,y,z,p,s=1.): return Matrix.Translation(Vector(p))@Matrix(np.stack([x,y,z],1).tolist()).to_4x4()@Matrix.Scale(s,4)
def rest(n): return n('ShaderNodeAttribute',attribute_name='rest').outputs['Vector']
def felt(L):                                    # the letters on the chest and the number on the back, painted once: red channel the letter, green its edge
    from PIL import Image,ImageDraw,ImageFont; from tempfile import gettempdir
    F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s); o=[]
    for n,t,w,hh,sz in(('front',L['team'],560,200,96),('back',L['number'],400,400,370)):
        a=Image.new('RGB',(w,hh)); d=ImageDraw.Draw(a); d.text((w/2,hh/2),t,font=F(sz),fill=(0,255,0),stroke_width=max(4,sz//22),stroke_fill=(0,255,0),anchor='mm'); d.text((w/2,hh/2),t,font=F(sz),fill=(255,255,0),anchor='mm'); p=os.path.join(gettempdir(),f'felt_{os.getpid()}_{n}.png'); a.save(p); i=bpy.data.images.load(p); i.colorspace_settings.name='Non-Color'; i.pack(); os.remove(p); o.append(i)
    return o
def cloth(name,col,trim=None,belt=False,side=False,folds=.30,L=None):
    n=Nt(name); b=n.b; n.co=rest(n); n.link(n.mix(n.ramp(n.noise(.35,3),.3,.7),col,tuple(c*.90 for c in col)),b.inputs['Base Color']); cur=b.inputs['Base Color'].links[0].from_socket
    s=n('ShaderNodeSeparateXYZ'); n.link(n.co,s.inputs[0]); x,y,z=s.outputs
    band=lambda v,a,c,e=.04:n.math('MULTIPLY',n.ramp(v,a-e,a+e),n.ramp(v,c-e,c+e,1,0))
    if belt: body=n.ramp(z,3.1,3.2); cur=n.mix(n.math('MULTIPLY',band(z,3.2,9),body),cur,trim); buck=n.math('MULTIPLY',n.math('MULTIPLY',band(z,3.2,9),body),n.math('MULTIPLY',band(x,-.8,.8),n.ramp(y,2,2.1))); cur=n.mix(buck,cur,(.55,.52,.45))
    if side: ax=n.math('ABSOLUTE',x,0); cur=n.mix(n.math('MULTIPLY',n.ramp(ax,20,20.1),n.math('MULTIPLY',band(z,28.7,34.),1.)),cur,trim); pk=n.math('MULTIPLY',band(x,-.42,.42,.03),n.ramp(y,0,.1)); cur=n.mix(n.math('MULTIPLY',pk,n.ramp(ax,.36,.39,0,1)),cur,trim); cur=n.mix(n.math('MULTIPLY',n.ramp(z,20.9,21.0),n.ramp(ax,12,12.1,1,0)),cur,trim)
    if L:
        for img,front,w,hh,z0 in zip(felt(L),(1,0),(13.,8.5),(4.65,8.5),(14.0,12.6)):
            cb=n('ShaderNodeCombineXYZ'); u=n.math('ADD',n.math('MULTIPLY',x,(1 if front else -1)*L.get('flip',1)/w),.5); n.link(u,cb.inputs[0]); n.link(n.math('ADD',n.math('MULTIPLY',n.math('SUBTRACT',z,z0),1/hh),.5),cb.inputs[1]); tx=n('ShaderNodeTexImage',image=img,extension='CLIP'); n.link(cb.outputs[0],tx.inputs[0]); sp=n('ShaderNodeSeparateColor'); n.link(tx.outputs[0],sp.inputs[0]); on=n.ramp(y,0,.05) if front else n.ramp(y,-.05,0,1,0)
            cur=n.mix(n.math('MULTIPLY',sp.outputs[1],on),cur,L['accent']); cur=n.mix(n.math('MULTIPLY',sp.outputs[0],on),cur,trim)
    n.link(cur,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.85; b.inputs['Specular IOR Level'].default_value=.2; b.inputs['Sheen Weight'].default_value=.15
    mp=n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.10,.10,.24); n.link(n.co,mp.inputs['Vector']); w=n('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=1.; w.inputs['Detail'].default_value=2.5; w.inputs['Distortion'].default_value=1.2; n.link(mp.outputs[0],w.inputs['Vector']); q=n.bump(w.outputs[0],folds*3.2,.42); q=n.bump(n.noise(9,2),.02,.25,q); n.link(q,b.inputs['Normal']); return n.m
def plain(name,col,rough=.6,spec=.35,sss=0,bump=0,scale=6,coat=0,metal=0):
    n=Nt(name); b=n.b; n.link(n.mix(n.ramp(n.noise(.8,3),.3,.7),col,tuple(c*.85 for c in col)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Coat Weight'].default_value=coat; b.inputs['Metallic'].default_value=metal
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.5,.2,.1); b.inputs['Subsurface Scale'].default_value=.6
    if bump: n.link(n.bump(n.noise(scale,3),bump,.5),b.inputs['Normal'])
    return n.m
def two(name,a,b_,axis,at,rough=.5,coat=0):   # two colours split along the part's own axis
    n=Nt(name); s=n('ShaderNodeSeparateXYZ'); n.link(rest(n),s.inputs[0]); n.link(n.mix(n.ramp(s.outputs[axis],at-.03,at+.03),a,b_),n.b.inputs['Base Color']); n.b.inputs['Roughness'].default_value=rough; n.b.inputs['Coat Weight'].default_value=coat; return n.m
def mats(L):
    sk=L['skin']; dk=tuple(c*.55 for c in sk)
    return dict(jersey=cloth('jersey',L['jersey'],L['trim'],side=True,L=L),pants=cloth('pants',L['pants'],L['trim'],belt=True,folds=.36),skin=plain('skin',sk,.5,.4,.12,.01,5),sleeve=cloth('sleeve',L['trim'],folds=.12),socks=cloth('socks',L['trim'],folds=.05),shoe=two('shoe',(.75,.75,.73),L['shoe'],0,.42,.55,0),
      cap=two('cap',L['trim'],L['trim'],0,.5,.8),helmet=plain('helmet',L['trim'],.18,.5,coat=.8),hair=plain('hair',L['hair'],.75,.2,bump=.05,scale=14),bat=two('bat',(.05,.05,.055),L['bat'],2,9.5,.3,.6),bglove=plain('bglove',L['accent'],.6,.3,bump=.02,scale=5),mitt=plain('mitt',L['glove'],.55,.4,bump=.03,scale=3),eye=plain('eye',(.75,.74,.72),.2),iris=plain('iris',(.03,.015,.008),.2),brow=plain('brow',L['hair'],.9),lip=plain('lip',tuple(c*k for c,k in zip(sk,(.72,.55,.55))),.5),ball=plain('ball',(.86,.84,.80),.5))
class Player:
    def __init__(s,who,move,fine=.42):
        w=WHO[who]; s.flip=-1 if w.get('bats' if move=='swing' else 'throws','R')=='L' else 1; s.L={**B.LOOK,**w.get('look',{}),'flip':s.flip}; s.st=w.get(move,{}); s.move=move; s.fine=fine; s.m=mats(s.L); s.k=s.L['height']/74.; s.live=[]; L=s.L
        s.stiff=dict(head=(B.head(L),'skin'),hair=(B.hairmesh(L),'hair'),hat=(B.dome(L,move=='swing'),'helmet' if move=='swing' else 'cap'))
        if L['beard']: s.stiff['beard']=(B.beard(L),'hair')
        s.grip=(B.fist(),'bglove'); s.hand=(B.throwhand(),'skin'); s.mitt=(B.mitt(),'mitt'); s.batm=(B.bat(),'bat')
        if move=='pitch': J=M.pitch(0,**s.st); d=unit(J['handB']-J['wrB']); s.rel=(J['handB']+d*2.2)*s.k+np.array([0,1.5,0])
    def clear(s):
        for o in s.live: me=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
        s.live=[]
    def pose(s,t):
        s.clear(); L=s.L; J=M.MOVES[s.move][0](t,**s.st); s.J=J; gz=M.ground if s.move=='pitch' else (lambda y:0.); R=Matrix.Diagonal((s.k*s.flip,s.k,s.k,1)); add=lambda n,g,m,mt=None,sm=0:s.live.append(smooth_n(put(n,g,s.m[m],R@(mt or Matrix())),sm) if sm else put(n,g,s.m[m],R@(mt or Matrix()))); h=s.fine
        add('jersey',B.jersey(J,L,h),'jersey',None,3); add('pants',B.pants(J,L,h),'pants',None,3); add('arms',B.arms(J,L,h*.8),'sleeve' if L['sleeves'] else 'skin',None,3); add('shoes',B.shoes(J,L,h*.55,gz),'shoe',None,2)
        if L['sleeves']: n=J['neck']; V=B.Vol([J['sc'],J['head']],4,h*.7); V.bone(J['sc']+J['up']*2-J['sf']*.3,J['head']-n*2.2-J['look']*.6,[2.65,2.55,2.5],1.); add('neck',V.mesh(),'skin',None,3)
        if L['highsocks']: add('socks',B.socks(J,L,h*.8),'socks',None,2)
        y=J['look']; up=unit(J['neck']*.8+Z*.4); z=unit(up-y*(up@y)); x=np.cross(y,z); F=frame(x,y,z,J['head'])
        for k,(g,m) in s.stiff.items(): add(k,g,m,F@Matrix.Scale(1.05,4))
        for sx in(-1,1):
            for q,r,m in(((sx*1.22,2.72,.20),.47,'eye'),((sx*1.20,3.06,.18),.25,'iris')): add('eye',sphere(q,r),m,F@Matrix.Scale(1.05,4))
            V=B.Vol([(sx*.5,2.5,.4),(sx*2,3.6,1.6)],.3,.09); V.bone((sx*.62,3.22,.92),(sx*1.95,2.72,1.02),[.13,.16,.09],.1); add('brow',V.mesh(),'brow',F@Matrix.Scale(1.05,4))
        fly=lambda p,v:add('ball',sphere(np.array(p)/s.k,1.45),'ball') if p[1]<900 else None       # the ball in the air, in true inches: about 90 mph in, 100 off the bat
        if s.move=='swing':
            k0,b0=M.swing(0,**s.st)['bat']; c=(k0+b0*28)*s.k+np.array([0,1.5,1.2]); q=min(t,0); p=c+(np.array([-10,-1500.,-150])*q if t<0 else np.array([-150,1650.,560])*t); fly(p,0)
        elif t>0: h0=s.rel; fly(h0+np.array([-15,1580.,-60])*t,0)
        if 'bat' in J:
            kn,b=J['bat']; q=unit(np.cross(b,[.2,.3,.9])); add('bat',s.batm[0],'bat',frame(q,np.cross(b,q),b,kn))
            for sd,sg in(('F',1),('B',-1)):
                hd=J['hand'+sd]; y=unit((hd-J['wr'+sd])-b*((hd-J['wr'+sd])@b)); go=J.get('letgo',0) if sd=='B' else 0
                add('fist',s.grip[0],'bglove',frame(np.cross(y,b),y,b,hd) if go<.05 else frame(*(lambda y,z:(np.cross(y,z),y,z))(unit(hd-J['wr'+sd]),unit(np.cross(unit(hd-J['wr'+sd]),J['sl']))),hd))
        else:
            d=unit(J['handB']-J['wrB']); f=J['sf'] if t>-.35 else (J['sf']*.4-J['up']); ti=unit(M.speed(lambda q:M.pitch(q,**s.st)['handB'],min(t,-.01))) if -.12<t<=.0 else f; pn=unit(ti-d*(ti@d)); add('hand',s.hand[0],'skin',frame(pn,d,np.cross(pn,d),J['handB']-d*0))
            if t<=0: add('ball',sphere(J['handB']+d*2.2+pn*1.5,1.45),'ball')
            d=unit(J['handF']-J['wrF']); f=(-J['sl'] if t<-.62 else J['sf']*.6-J['up']*.7+Z*0) if t<-.62 or t>-.05 else unit(J['sf']*.2-J['up']+.0*Z); pn=unit(f-d*(f@d)); add('mitt',s.mitt[0],'mitt',frame(pn,d,np.cross(pn,d),J['handF']+d*.6))
        return J
def sphere(c,r,n=20):
    a=np.linspace(0,np.pi,n); b=np.linspace(0,2*np.pi,n*2,endpoint=False); v=np.stack([np.outer(np.sin(a),np.cos(b)),np.outer(np.sin(a),np.sin(b)),np.repeat(np.cos(a)[:,None],2*n,1)],-1).reshape(-1,3); f=[(i*2*n+j,(i+1)*2*n+j,(i+1)*2*n+(j+1)%(2*n),i*2*n+(j+1)%(2*n)) for i in range(n-1) for j in range(2*n)]; return v*r+np.array(c),f,v
def lamp(loc,to,size,w,col):
    l=bpy.data.lights.new('l','AREA'); l.size=size; l.energy=w; l.color=col; o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
def flat(n,p,col,z,rough=.9): put(n,(np.array([(*q,z) for q in p]),[tuple(range(len(p)))],np.zeros((len(p),3))),plain(n,col,rough))
def scene(move,W,H,samples,cam='side',flip=1):    # flip -1: a left-hander, everything about the middle of the plate mirrored
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; bg.inputs[0].default_value=(.012,.016,.042,1); bg.inputs[1].default_value=1.
    dirt=Nt('dirt'); g=dirt.noise(.12,6,.7); dirt.link(dirt.mix(dirt.ramp(g,.3,.7),(.30,.135,.065),(.21,.09,.043)),dirt.b.inputs['Base Color']); dirt.b.inputs['Roughness'].default_value=.95; dirt.link(dirt.bump(dirt.noise(.9,6,.75),.5,.6),dirt.b.inputs['Normal'])
    def dist(n,c): v=n('ShaderNodeVectorMath',operation='DISTANCE'); g=n('ShaderNodeNewGeometry'); m=n('ShaderNodeVectorMath',operation='MULTIPLY'); m.inputs[1].default_value=(1,1,0); n.link(g.outputs['Position'],m.inputs[0]); n.link(m.outputs[0],v.inputs[0]); v.inputs[1].default_value=(*c,0); return n.math('ADD',v.outputs['Value'],n.math('MULTIPLY',n.noise(.25,3),5))
    def grass(edge):                           # dirt inside a circle, mown grass outside
        n=dirt; b=n.b; col=b.inputs['Base Color'].links[0].from_socket; g=n.mix(n.ramp(n.noise(.55,5,.8),.3,.7),(.030,.115,.022),(.055,.17,.035)); n.link(n.mix(edge(n),col,g),b.inputs['Base Color']); return n.m
    if move=='swing':
        put('ground',(np.array([(-900,-900,0),(900,-900,0),(900,900,0),(-900,900,0)])*[1,1,1.],[(0,1,2,3)],np.zeros((4,3))),grass(lambda n:n.ramp(dist(n,(33,-8)),158,160))); wt=(.78,.78,.76); px=33.*flip; fy=9.; flat('plate',[(px-8.5,fy),(px-8.5,fy-8.5),(px,fy-17),(px+8.5,fy-8.5),(px+8.5,fy)],wt,.12)
        x1=33.-8.5-6; bx=lambda a,b,c,d,n:flat(n,[(a*flip,c),(b*flip,c),(b*flip,d),(a*flip,d)],wt,.05); [bx(a,b,c,d,f'box{i}') for i,(a,b,c,d) in enumerate(((x1-3,x1,-36,36),(x1-48,x1-45,-36,36),(x1-45,x1-3,33,36)))]
        tgt,ds=(6,2,41),1.02
    else:
        y=np.array([-900,-60,-30,6,80,120,900.]); z=np.array([-10,-10,-.05,-.05,-6.2,-10,-10]); v=[(x,a,b) for a,b in zip(y,z) for x in(-900,900)]; put('ground',(np.array(v,float),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(y)-1)],np.zeros((len(v),3))),grass(lambda n:n.ramp(dist(n,(0,18)),107,109))); put('rubber',((lambda c:c)(np.array([(-12,-6,-.6),(12,-6,-.6),(12,0,-.6),(-12,0,-.6),(-12,-6,.25),(12,-6,.25),(12,0,.25),(-12,0,.25)],float)),[(4,5,6,7),(2,3,7,6),(0,1,5,4),(1,2,6,5),(3,0,4,7)],np.zeros((8,3))),plain('rubber',(.75,.75,.73),.7)); tgt,ds=(2,30,33),1.22
    a=np.linspace(0,2*np.pi,97)[:-1]; ring=lambda R,z0,z1:(np.array([(R*math.cos(q),R*math.sin(q),z) for q in a for z in(z0,z1)]),[(2*i,2*((i+1)%96),2*((i+1)%96)+1,2*i+1) for i in range(96)],np.zeros((192,3)))    # the ballpark behind, out of focus: wall, yellow line, crowd
    def glow(n,c,e): m=plain(n,c,.8); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=e; return m
    put('wall',ring(880,-12,96),glow('wall',(.010,.075,.045),.55)); put('line',ring(879,93,97),glow('line',(1,.62,.05),.9)); n=Nt('crowd'); v=n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=.085; n.link(n.co,v.inputs['Vector']); bw=n('ShaderNodeRGBToBW'); n.link(v.outputs['Color'],bw.inputs[0]); n.link(n.mix(n.ramp(v.outputs['Distance'],.42,.5),n.mix(n.ramp(n.noise(.05,1),.44,.56),n.mix(n.ramp(bw.outputs[0],.35,.4),(.05,.16,.08),(.75,.72,.66)),n.mix(n.ramp(bw.outputs[0],.5,.55),(.55,.26,.06),(.30,.32,.38))),(.01,.012,.02)),n.b.inputs['Emission Color']); n.b.inputs['Emission Strength'].default_value=.20; n.b.inputs['Base Color'].default_value=(.01,.01,.015,1); put('crowd',ring(900,96,330),n.m); put('ring',ring(890,322,330),glow('ribbon',(1,.33,.05),1.6))
    dirs={'side':(1,-.05,.10),'front':(.25,1,.12),'back':(.22,-1,.14),'three':(.80,.62,.14),'glove':(-1,.25,.1)}[cam]; dirs=(dirs[0]*flip,*dirs[1:]); tgt=(tgt[0]*flip,*tgt[1:]); d=unit(dirs)*330*ds*float(ZOOM); loc=np.array(tgt)+d; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.lens=100; c.clip_end=9000; c.dof.use_dof=True; c.dof.focus_distance=np.linalg.norm(d); c.dof.aperture_fstop=.10*.35
    r=lambda x,y,z:tuple(np.array(tgt)+x*np.cross(Z,unit(d*[1,1,0]))+y*unit(d*[1,1,0])+z*Z)    # lights placed as the camera sees them: stadium lamps high left and right, one behind
    lamp(r(-190,200,240),tgt,70,1.15e6,(1,.96,.88)); lamp(r(240,130,170),tgt,120,3.2e5,(.80,.87,1)); lamp(r(120,-230,210),tgt,60,1.1e6,(.70,.80,1)); lamp(r(-160,-200,120),tgt,60,3.5e5,(1,.62,.40))
    l=bpy.data.lights.new('sky','SUN'); l.energy=.55; l.angle=1.; l.color=(.85,.92,1); o=bpy.data.objects.new('sky',l); o.rotation_euler=(.5,.3,0); sc.collection.objects.link(o)
    sc.render.engine='CYCLES'; y=sc.cycles; y.device='CPU'; y.samples=samples; y.use_denoising=True; y.max_bounces=4; y.adaptive_threshold=.03; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.image_settings.file_format='PNG'
if __name__=='__main__':
    opt=dict(a[2:].split('=',1) if '=' in a else (a[2:],'1') for a in sys.argv[1:] if a.startswith('--')); out,move=[a for a in sys.argv[1:] if not a.startswith('--')]
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; ZOOM=opt.get('zoom',1); W,H=map(int,opt.get('size','540x540').split('x')); scene(move,W,H,int(opt.get('samples',12)),opt.get('cam','side'),-1 if WHO[opt.get('who','plain')].get('bats' if move=='swing' else 'throws','R')=='L' else 1); p=Player(opt.get('who','plain'),move,float(opt.get('fine',.42)))
    if 'threads' in opt: sc.render.threads_mode='FIXED'; sc.render.threads=int(opt['threads'])
    if 'clip' in opt:                         # every frame a clip needs, numbered in 1/120 s from contact or release: 60 a second, and 120 a second through the action for slow motion
        S=M.MOVES[move][1]; K=[k for k in range(math.ceil(S['t0']*120),int(S['t1']*120)+1) if k%2==0 or -72<=k<=60]; i,m=map(int,opt.get('part','0/1').split('/'))
        for k in K[i::m]:
            q=os.path.abspath(out.replace('.png',f'_{k+1000:04d}.png'))
            if not os.path.exists(q): p.pose(k/120); sc.render.filepath=q; bpy.ops.render.render(write_still=True)
        sys.exit()
    if 'from' in opt: T=np.arange(float(opt['from']),float(opt['to'])+1e-6,1/float(opt.get('fps',60)))
    else: T=[float(q) for q in opt.get('t','0').split(',')]
    i,m=map(int,opt.get('part','0/1').split('/'))
    for k in range(i,len(T),m): p.pose(T[k]); sc.render.filepath=os.path.abspath(out if len(T)==1 else out.replace('.png',f'_{k:03d}.png')); bpy.ops.render.render(write_still=True)
