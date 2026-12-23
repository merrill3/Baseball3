# The baseball, in Blender as a Python module (run by hand; the game never needs it). The seam itself is in seam.py.
#   python3 -m venv v && v/bin/pip install bpy==5.3.1 numpy pillow scipy
#   v/bin/python ball.py OUT.png [--size=700] [--samples=24] [--detail=420] [--view=four|two|slider|curve|close] [--turn=DEG]
#   any other pose: --axis=x,y,z (spin axis in the ball's frame, see seam.py) --point=x,y,z (where it points: +x right, +y away, +z up)
#   a spin: --frames=N writes OUT_000.png ... one full turn in N equal steps; --part=i/n renders every n-th frame, to split the work
import bpy, numpy as np, sys, math
from mathutils import Matrix, Vector
from scipy.spatial import cKDTree
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import seam as S
R=S.R; rng=np.random.default_rng(108); D2=math.pi/180
RIDGE=.042; HALF=.150; SLOPE=.62; WIRE=.0200   # seam height, half width and stitch slant, thread half thickness (inches)
# view: spin axis in the ball, where it points (right-hand rule), starting turn. Seen by the batter, right-handed pitcher:
# the ball comes toward -y, so -x is pure backspin (a fastball rides), +x topspin (a curve drops), -y pure bullet spin (a slider)
VIEWS={'four':((0,0,1),(-1,0,-.32),0),'two':((1,0,0),(-1,0,-.75),90),'slider':((1,1,0),(.14,-.86,.32),20),'curve':((0,0,1),(.86,-.25,.5),45),'close':((0,0,1),(.75,-.35,.6),30)}

def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
TREE=cKDTree(S.P)
JIT=rng.normal(0,1,(2,S.N_ST,3))
def lay(p):                                   # for points on the sphere: distance to the seam, side, place along the seam
    d,j=TREE.query(p,workers=-1); d=2*np.arcsin(d/2)*R; return d,np.where(np.einsum('ij,ij->i',p,S.SIDE[j])>0,1,-1),j*S.LEN/len(S.P)
def height(p,threads=False):                  # leather height above the sphere, inches
    d,sd,s=lay(p); w=(1-ss(.045,.185,d)); h=RIDGE*w
    h-=.026*np.exp(-(d/.011)**2)              # the slit where the two pieces meet
    ph=np.cos(2*np.pi*(s/S.PITCH-SLOPE*d/S.PITCH)); h-=.0075*ph*ss(.012,.05,d)*(1-ss(.12,.17,d))   # pulled down under each thread, puffed between
    k=np.round((s-SLOPE*HALF)/S.PITCH); e=np.hypot(s-SLOPE*HALF-k*S.PITCH,d-HALF); h-=.020*np.exp(-(e/.024)**2)   # the needle holes
    return h,d
def obj(n,v,f,m,smooth=True,col=None):
    me=bpy.data.meshes.new(n); me.vertices.add(len(v)); me.vertices.foreach_set('co',np.asarray(v,'f4').ravel())
    f=np.asarray(f,'i4'); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(len(f),dtype='i4')*4)
    me.update(calc_edges=True); me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    if col is not None: a=me.attributes.new('near','FLOAT','POINT'); a.data.foreach_set('value',col.astype('f4'))
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); return o
def leather_mesh(N,m):
    u=np.tan(np.linspace(-1,1,N+1)*math.pi/4); a,b=np.meshgrid(u,u,indexing='ij'); o=np.ones_like(a); V=[];F=[]
    for i,g in enumerate(((o,a,b),(-o,b,a),(b,o,a),(a,-o,b),(a,b,o),(b,a,-o))):
        V.append(np.stack(g,-1).reshape(-1,3)); q=np.arange((N+1)**2).reshape(N+1,N+1)+i*(N+1)**2; F.append(np.stack([q[:-1,:-1],q[1:,:-1],q[1:,1:],q[:-1,1:]],-1).reshape(-1,4))
    V=np.concatenate(V); V/=np.linalg.norm(V,axis=1)[:,None]; F=np.concatenate(F)
    _,first,inv=np.unique(np.round(V,7),axis=0,return_index=True,return_inverse=True); V=V[first]; F=inv.ravel()[F]
    h,d=height(V); return obj('leather',V*(R+h)[:,None],F,m,col=d)
def thread_mesh(m,NU=48,NA=24):               # 216 legs, each its own tube with a two-ply twist, no two quite alike
    V=[];F=[];q=0; u=np.linspace(0,1,NU); an=np.linspace(0,2*np.pi,NA,endpoint=False)
    for si in(1,-1):
        for k in range(S.N_ST):
            j=JIT[(si+1)//2,k]; dd=.004+u*(HALF-.002+j[0]*.004); s=(k+j[1]*.022)*S.PITCH+SLOPE*dd*(1+.05*j[2])+.004*j[0]*np.sin(np.pi*u)
            p=S.on(s,si*dd); base=height(p)[0]; pad=np.r_[[base[3]]*3,base[3:-4],[base[-5]]*4]; base=np.convolve(np.pad(pad,2,mode='edge'),np.ones(5)/5,'valid')
            lift=WIRE*.62-.075*np.clip(1-u/.10,0,1)**2-.080*np.clip((u-.86)/.14,0,1)**1.6
            c=p*(R+base+lift)[:,None]; t=np.gradient(c,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; b=np.cross(t,p); b/=np.linalg.norm(b,axis=1)[:,None]; n=np.cross(b,t)
            r=WIRE*(1+.03*j[1])*(1-.13*np.clip((u-.8)/.2,0,1)); tw=.86+.24*np.abs(np.cos(an[None]-u[:,None]*9-j[2]))**.7
            V.append((c[:,None]+(r[:,None]*tw*1.12*np.cos(an))[...,None]*b[:,None]+(r[:,None]*tw*.86*np.sin(an))[...,None]*n[:,None]).reshape(-1,3))
            g=np.arange(NU*NA).reshape(NU,NA)+q; h=np.roll(g,-1,1); F.append(np.stack([g[:-1],g[1:],h[1:],h[:-1]],-1).reshape(-1,4)); q+=NU*NA
    return obj('threads',np.concatenate(V),np.concatenate(F),m)

class Nt:                                     # short names for shader nodes
    def __init__(s,n): s.m=bpy.data.materials.new(n); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.co=s('ShaderNodeTexCoord').outputs['Object']
    def __call__(s,k,**a):
        n=s.t.nodes.new(k)
        for q,v in a.items(): setattr(n,q,v)
        return n
    def link(s,a,b): s.t.links.new(a,b)
    def noise(s,sc,det=4,ro=.6): n=s('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ro; s.link(s.co,n.inputs['Vector']); return n.outputs[0]
    def ramp(s,x,a,b,c0=0,c1=1): n=s('ShaderNodeMapRange'); n.inputs[1].default_value=a; n.inputs[2].default_value=b; n.inputs[3].default_value=c0; n.inputs[4].default_value=c1; s.link(x,n.inputs[0]); return n.outputs[0]
    def math(s,op,x,y): n=s('ShaderNodeMath',operation=op); [s.link(v,n.inputs[i]) if hasattr(v,'node') else setattr(n.inputs[i],'default_value',v) for i,v in enumerate((x,y))]; return n.outputs[0]
    def mix(s,f,a,b):
        n=s('ShaderNodeMix',data_type='RGBA'); s.link(f,n.inputs[0]); [s.link(v,n.inputs[i]) if hasattr(v,'node') else setattr(n.inputs[i],'default_value',(*v,1)) for i,v in((6,a),(7,b))]; return n.outputs[2]
    def bump(s,h,dist,st=1,nx=None): n=s('ShaderNodeBump'); n.inputs['Strength'].default_value=st; n.inputs['Distance'].default_value=dist; s.link(h,n.inputs['Height']); nx and s.link(nx,n.inputs['Normal']); return n.outputs[0]
def leather():
    n=Nt('leather'); b=n.b; near=n('ShaderNodeAttribute',attribute_name='near').outputs['Fac']
    v=n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value=34; cell=n.ramp(v.outputs[0],0,.2)
    wob=n('ShaderNodeTexNoise'); wob.inputs['Scale'].default_value=11; n.link(n.co,wob.inputs['Vector']); add=n('ShaderNodeVectorMath',operation='MULTIPLY_ADD'); add.inputs[1].default_value=(.10,.10,.10); n.link(wob.outputs[1],add.inputs[0]); n.link(n.co,add.inputs[2]); n.link(add.outputs[0],v.inputs['Vector'])
    pore=n.ramp(n.noise(75,2),.60,.72); blot=n.ramp(n.noise(1.3,3),.35,.7); fine=n.noise(9,6,.7)
    col=n.mix(blot,(.86,.815,.735),(.80,.74,.645)); col=n.mix(n.math('MULTIPLY',n.ramp(fine,.42,.72),.35),col,(.62,.53,.42))      # rubbed-up leather, not paper white
    dirt=n.math('MULTIPLY',n.ramp(near,.20,.0),n.ramp(n.noise(5,4),.3,.7,.25,.75)); col=n.mix(dirt,col,(.36,.25,.17))                # grime collects by the stitches
    scuff=n.math('MULTIPLY',n.ramp(n.noise(2.1,8,.75),.56,.70),.6); col=n.mix(scuff,col,(.47,.38,.29)); col=n.mix(n.math('MULTIPLY',pore,.22),col,(.35,.26,.18))
    n.link(col,b.inputs['Base Color']); n.link(n.ramp(fine,.3,.7,.40,.60),b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=.42
    b.inputs['Subsurface Weight'].default_value=.08; b.inputs['Subsurface Radius'].default_value=(.05,.03,.02); b.inputs['Subsurface Scale'].default_value=1
    q=n.bump(cell,.0013,.5); q=n.bump(n.noise(40,5,.7),.0045,.6,q); n.link(q,b.inputs['Normal']); return n.m
def thread():
    n=Nt('thread'); b=n.b; n.link(n.mix(n.ramp(n.noise(7,4),.35,.7),(.50,.012,.022),(.33,.010,.016)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.62; b.inputs['Specular IOR Level'].default_value=.35
    b.inputs['Sheen Weight'].default_value=.15; n.link(n.bump(n.noise(150,3),.003,.8),b.inputs['Normal']); return n.m
def unit(a): a=np.array(a,float); return a/np.linalg.norm(a)
def pose(axis,point,turn):                    # the rotation that points the ball's spin axis along `point`, then turns it (right-hand rule)
    a,w=Vector(unit(axis)),Vector(unit(point)); return Matrix.Rotation(turn*D2,3,w)@a.rotation_difference(w).to_matrix()
def ball(detail=420):
    e=bpy.data.objects.new('ball',None); bpy.context.scene.collection.objects.link(e); e.rotation_mode='QUATERNION'
    for o in(leather_mesh(detail,leather()),thread_mesh(thread())): o.parent=e
    return e
def light(n,loc,size,watts,col,to=(0,0,0)):
    l=bpy.data.lights.new(n,'AREA'); l.energy=watts; l.size=size; l.color=col; o=bpy.data.objects.new(n,l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o)
def studio(size,samples,clear=False,close=False):    # one warm key high left, cool rim behind, dark blue behind it (it suits the night park)
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.013,.030,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
    light('key',(-5,-6,7),2.6,1050,(1,.95,.88)); light('fill',(7,-7,-1),7,300,(.80,.86,1)); light('rim',(5,5,4),3,520,(.62,.72,1)); light('low',(-3,4,-6),4,110,(1,.62,.55))
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; c.lens=100; o.location=(0,-10.2,0); o.rotation_euler=(math.pi/2,0,0)
    if close: o.location=(-.1,-5.6,.25); c.dof.use_dof=True; c.dof.focus_distance=5.6-R+.06; c.dof.aperture_fstop=5.6*.6
    sc.render.engine='CYCLES'; y=sc.cycles; y.device='CPU'; y.samples=samples; y.use_denoising=True; y.max_bounces=5; y.use_adaptive_sampling=True; y.adaptive_threshold=.02
    sc.render.resolution_x=sc.render.resolution_y=size; sc.render.resolution_percentage=100; sc.render.film_transparent=clear; sc.render.use_persistent_data=True
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.image_settings.file_format='PNG'
def shoot(out): bpy.context.scene.render.filepath=os.path.abspath(out); bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    opt=dict(a[2:].split('=',1) if '=' in a else (a[2:],'1') for a in sys.argv[1:] if a.startswith('--')); out=[a for a in sys.argv[1:] if not a.startswith('--')][0]
    vec=lambda k,d:tuple(map(float,opt[k].split(','))) if k in opt else d
    name=opt.get('view','four'); ax,pt,t0=VIEWS[name]; ax=vec('axis',ax); pt=vec('point',pt); t0=float(opt.get('turn',t0))
    bpy.ops.wm.read_factory_settings(use_empty=True); studio(int(opt.get('size',700)),int(opt.get('samples',24)),'clear' in opt,name=='close'); b=ball(int(opt.get('detail',420)))
    if 'threads' in opt: bpy.context.scene.render.threads_mode='FIXED'; bpy.context.scene.render.threads=int(opt['threads'])
    n=int(opt.get('frames',0)); i,m=map(int,opt.get('part','0/1').split('/'))
    for f in(range(i,n,m) if n else [None]):
        b.rotation_quaternion=pose(ax,pt,t0+(360*f/n if n else 0)).to_quaternion(); shoot(out if f is None else out.replace('.png',f'_{f:03d}.png'))
