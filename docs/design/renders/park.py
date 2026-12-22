# Art test (Dec 22, 2026), not part of the game: run by hand with Blender as a Python module, which the game never needs.
#   python3 -m venv v && v/bin/pip install bpy==5.3.1 numpy pillow scipy
#   v/bin/python park.py WIDTH HEIGHT SAMPLES /full/path/out.png wide|tall     (draft: 960 540 20; full: 1920 1080 32; it writes its textures beside out.png)
# The Corner Lot at night (New York Bodegas; fences and walls from js/core/teams.js). Units: feet. Home at 0,0; center field +y; right field +x.
import bpy, numpy as np, math, sys
from PIL import Image, ImageDraw, ImageFont
W,H,SAMP,OUT,CAM=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],(sys.argv[5] if len(sys.argv)>5 else 'wide')
import os; T=os.path.dirname(OUT); rng=np.random.default_rng(7)
FENCE=[(-45,335),(-25,382),(0,405),(20,375),(30,330),(45,305)]; WALL=[(-45,8),(10,8),(20,26),(45,26)]
fi=lambda t,s:np.interp(s,[a for a,_ in t],[b for _,b in t])
pol=lambda s,r:(r*math.sin(math.radians(s)),r*math.cos(math.radians(s)))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,col,rough=.8,em=0,emc=None,metal=0,img=None,spec=.3):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Specular IOR Level'].default_value=spec
    if em: b.inputs['Emission Color'].default_value=(*(emc or col),1); b.inputs['Emission Strength'].default_value=em
    if img:
        t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); t.interpolation='Linear'
        m.node_tree.links.new(t.outputs['Color'],b.inputs['Base Color'])
        if em: m.node_tree.links.new(t.outputs['Color'],b.inputs['Emission Color'])
    return m
def mesh(n,v,f,m,uv=None,mi=None):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(map(float,p)) for p in v],[],f); 
    for x in (m if isinstance(m,list) else [m]): me.materials.append(x)
    if uv is not None:
        l=me.uv_layers.new(); l.data.foreach_set('uv',np.asarray(uv,dtype=np.float32).ravel())
    if mi is not None: me.polygons.foreach_set('material_index',np.asarray(mi,dtype=np.int32))
    me.update(); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); return o
def boxes(n,B,m,mi=None):  # B rows: cx,cy,z0,wx,wy,h,rot
    v=[];f=[];k=[]
    for i,(x,y,z,a,b,h,r) in enumerate(B):
        c,s=math.cos(r),math.sin(r); q=len(v)
        for zz in (z,z+h):
            for dx,dy in((-1,-1),(1,-1),(1,1),(-1,1)): px,py=dx*a/2,dy*b/2; v.append((x+px*c-py*s,y+px*s+py*c,zz))
        f+=[(q,q+3,q+2,q+1),(q+4,q+5,q+6,q+7)]+[(q+j,q+(j+1)%4,q+4+(j+1)%4,q+4+j) for j in range(4)]; k+=[0 if mi is None else mi[i]]*6
    return mesh(n,v,f,m,mi=k)
# --- the field, painted: 480 ft square, x -240..240 is too small for the corners, so 700 x 560
PX=8; X0,Y0,FW,FH=-340,-110,680,560
xx,yy=np.meshgrid(X0+(np.arange(FW*PX)+.5)/PX,Y0+FH-(np.arange(FH*PX)+.5)/PX); xx=xx.astype('f4');yy=yy.astype('f4')
r=np.hypot(xx,yy); sp=np.degrees(np.arctan2(xx,yy)); fd=np.interp(sp,[a for a,_ in FENCE],[b for _,b in FENCE])
im=np.zeros((*xx.shape,3),'f4'); u,w=(xx+yy)/math.sqrt(2),(yy-xx)/math.sqrt(2)
ck=((np.floor(u/22)+np.floor(w/22))%2)[...,None]; im[:]=np.array([40,98,36])*(1-ck)+np.array([62,130,50])*ck
nz=np.kron(rng.random((FH*PX//4,FW*PX//4)),np.ones((4,4)))[...,None].astype('f4')*.14+.93
dirt=np.array([150,92,56],'f4'); fair=np.abs(sp)<=45
d=np.zeros(xx.shape,bool); d|=(np.hypot(xx,yy-60.5)<95)&(u>-6)&(w>-6); d&=~((u>4)&(u<86)&(w>4)&(w<86)); d&=(u>-3.5)&(w>-3.5)
for bx,by in((90,0),(0,90),(90,90)): d|=(np.hypot(u-bx,w-by)<13)&(u<99)&(w<99)&(u>-3.5)&(w>-3.5)
d|=(r<13)|(np.hypot(xx,yy-59)<9); d|=(r>fd-15)&fair; d|=((r>300)&~fair&(yy>0)&(np.minimum(np.abs(u),np.abs(w))>44))|((yy<0)&(r>52))|(((u<-44)|(w<-44)))
im[d]=dirt; im*=nz
ln=((np.abs(u)<.35)&(w>4)&(r<fd))|((np.abs(w)<.35)&(u>4)&(r<fd))
for s in(-1,1): bx=np.abs(xx-s*4.6);by=np.abs(yy-.2); ln|=(bx<2.1)&(by<3.1)&~((bx<1.8)&(by<2.8))
ln|=(np.abs(xx)<1)&(np.abs(yy-60.5)<.35)
im[ln]=245; ph=(np.abs(xx)<.8)&(yy>-1.4)&(yy<.3); im[ph]=250
Image.fromarray(np.clip(im,0,255).astype('u1')).save(T+'/field.png')
P=[(X0,Y0,0),(X0+FW,Y0,0),(X0+FW,Y0+FH,0),(X0,Y0+FH,0)]; mesh('field',P,[(0,1,2,3)],mat('grass',(1,1,1),.95,img=T+'/field.png',spec=.1),uv=[(0,0),(1,0),(1,1),(0,1)])
mesh('ground',[(-6000,-3000,-.6),(6000,-3000,-.6),(6000,9000,-.6),(-6000,9000,-.6)],[(0,1,2,3)],mat('street',(.02,.022,.03),.45))
boxes('bases',[(s*63.6,63.6,0,1.3,1.3,.4,math.pi/4) for s in(-1,1)]+[(0,127.3,0,1.3,1.3,.4,math.pi/4)],mat('base',(.95,.95,.95),.6,.25))
# --- outfield wall with a yellow line
S=np.arange(-45,45.01,1.); G=mat('wall',(.012,.075,.05),.6); Y=mat('yellow',(1,.72,.05),.5,1.2)
def ring(n,rad,z0,z1,m):
    v=[];f=[]
    for s,a,b,c in zip(S,rad,z0,z1): x,y=pol(s,a); v+=[(x,y,b),(x,y,c)]
    mesh(n,v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(S)-1)],m)
F=np.array([fi(FENCE,s) for s in S]);Wl=np.array([fi(WALL,s) for s in S]); ring('wall',F,0*S,Wl,G); ring('line',F-.2,Wl-.45,Wl+.15,Y)
# foul poles
boxes('poles',[(*pol(s,fi(FENCE,s)),0,.9,.9,62,0) for s in(-45,45)],Y)
# --- stands: stepped rows along a path; crowd in seats
CONC=mat('conc',(.13,.14,.17),.9); SEAT=None; rows=[];crowd=[]
def stand(path,n,z0,rise=1.5,run=2.7,fill=.86,gap=1):
    p=np.array(path,float); 
    for a,b in zip(p[:-1],p[1:]):
        t=b-a; L=np.hypot(*t); t/=L; nrm=np.array([t[1],-t[0]]); ang=math.atan2(t[1],t[0])
        for i in range(n):
            c=(a+b)/2+nrm*(run*(i+.5)); h=z0+rise*i; rows.append((c[0],c[1],0 if z0<30 else h-4,L+run*i*.12+1,run+.05,h if z0<30 else 4,ang))
            for q in np.arange(1,L,1.9):
                if rng.random()<fill and (q%38)>3.4: e=a+t*q+nrm*(run*(i+.55)); crowd.append((e[0],e[1],h,ang))
arc=lambda s0,s1,off,k=2.:[pol(s,fi(FENCE,s)+off) for s in np.arange(s0,s1+.01,k)][::-1]
def outward(path): return path
stand([tuple(x) for x in arc(-44,-8,4,4)][::-1] and [pol(s,fi(FENCE,s)+4) for s in np.arange(-8,-44.1,-4)],22,9)
stand([pol(s,fi(FENCE,s)+5) for s in np.arange(44,21,-3)],9,27,1.5)
c=math.sqrt(.5)
FL=[(-c*330-34,c*330-34),(-c*230-46,c*230-46),(-c*130-46,c*130-46),(-c*50-44,c*50-44),(-46,-36),(-22,-62),(22,-62),(46,-36),(c*50+44,c*50-44),(c*130+46,c*130-46),(c*230+42,c*230-42),(c*305+30,c*305-30)]
stand(FL,24,4); FL2=[(x*1.0+(-30 if x<0 else 30),y-34) for x,y in FL]; stand(FL2[:3],18,48,2.0); stand(FL2[9:],18,48,2.0)
boxes('stands',rows,CONC)
A=np.array(crowd); keep=np.hypot(A[:,0],A[:,1]-60)>0; A=A[keep]; print('crowd',len(A))
cols=[(.02,.16,.06),(.75,.75,.78),(.55,.05,.05),(.85,.45,.05),(.08,.08,.09),(.25,.35,.5),(.6,.5,.35)]; cm=[mat('c%d'%i,q,.9) for i,q in enumerate(cols)]+[mat('skin%d'%i,q,.8) for i,q in enumerate([(.55,.34,.22),(.28,.15,.09),(.72,.5,.37)])]
n=len(A); jj=rng.normal(0,.18,(n,2)); bod=[];mi=[]
for (x,y,z,a),(jx,jy) in zip(A,jj):
    hh=rng.uniform(1.9,3.1); bod.append((x+jx,y+jy,z,1.35,.9,hh,a)); mi.append(rng.choice(7,p=[.33,.2,.08,.12,.12,.1,.05])); bod.append((x+jx,y+jy,z+hh+.1,.62,.62,.8,a)); mi.append(7+rng.integers(3))
boxes('crowd',bod,cm,mi)
# phone lights in the crowd
ph=A[rng.random(n)<.012]; boxes('phones',[(x,y,z+3.2,.35,.35,.35,0) for x,y,z,a in ph],mat('phone',(1,1,1),.5,22,(.85,.92,1)))
# --- roof edge with the upper-deck ribbon lights
rb=[]
for a,b in list(zip(FL2[:2],FL2[1:3]))+list(zip(FL2[9:-1],FL2[10:])):
    a,b=np.array(a),np.array(b); L=np.hypot(*(b-a)); rb.append((*(a+b)/2,43,L+1,1,3,math.atan2(*(b-a)[::-1])))
boxes('ribbon',rb,mat('ribbon',(1,.35,.05),.5,4,(1,.36,.06)))
# --- players: legs, body, arms, head, cap
def pl(x,y,hd,home,crouch=0,bat=0):
    o=[];k=[]; s=math.sin(hd);cc=math.cos(hd); j=lambda dx,dy:(x+dx*cc-dy*s,y+dx*s+dy*cc); lh=2.9*(1-.5*crouch); 
    for q in(-.5,.5): o.append((*j(q*(1+.5*crouch),0),0,.55,.6,lh,hd)); k.append(0 if home else 1)
    o.append((*j(0,.1),lh,1.6,.9,2.1,hd)); k.append(0 if home else 1)
    for q in(-1.05,1.05): o.append((*j(q,.3),lh+.3,.4,.5,1.7,hd)); k.append(2)
    o.append((*j(0,.15),lh+2.2,.7,.75,.75,hd)); k.append(4); o.append((*j(0,.3),lh+2.85,.8,1.1,.3,hd)); k.append(2 if home else 3)
    if bat: o.append((*j(.9,-.3),lh+2,.22,.22,2.8,hd)); k.append(5)
    return o,k
PM=[mat('uh',(.9,.9,.92),.8),mat('ua',(.34,.36,.4),.8),mat('nv',(.012,.12,.05),.7),mat('rd',(.03,.2,.22),.7),mat('sk',(.5,.3,.2),.8),mat('bt',(.5,.3,.12),.5),mat('bk',(.02,.02,.025),.8)]
O=[];K=[]
for x,y,cr in[(0,60.5,0),(-1,-6,.9),(58,82,.4),(32,128,.4),(-38,126,.4),(-60,84,.4),(-120,255,.2),(5,305,.2),(112,235,.2)]:
    o,k=pl(x,y,math.atan2(-x,y)+(math.pi if y>0 else 0),True,cr); O+=o;K+=k
o,k=pl(-3.3,.4,-math.pi/2,False,.15,1); O+=o;K+=k
for x,y in[(.8,-10),(66,98),(-68,96)]:
    o,k=pl(x,y,0,False,.2); O+=o;K+=[6 if q<4 else q for q in k]
boxes('players',O,PM,K)
m=mesh('mound',[(9*math.cos(t),59+9*math.sin(t),0.02) for t in np.linspace(0,2*math.pi,33)[:-1]]+[(0,60.5,.9)],[(i,(i+1)%32,32) for i in range(32)],mat('md',(.31,.12,.045),.95))
# --- scoreboard in left-center
def board():
    im=Image.new('RGB',(1600,760),(5,8,16)); d=ImageDraw.Draw(im); f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
    d.rectangle((0,0,1600,170),fill=(22,84,50)); d.text((800,88),'BODEGAS',font=f(130),fill=(255,196,60),anchor='mm')
    for i in range(9): d.text((520+i*82,235),str(i+1),font=f(46),fill=(130,150,190),anchor='mm')
    for q,t in((1340,'R'),(1430,'H'),(1520,'E')): d.text((q,235),t,font=f(46),fill=(255,196,60),anchor='mm')
    for j,(nm,l,t) in enumerate((('SWANS','010200',(3,7,0)),('BODEGAS','00102',(3,8,1)))):
        y=345+j*115; d.text((60,y),nm,font=f(66),fill=(255,255,255),anchor='lm')
        for i,cx in enumerate(l): d.text((520+i*82,y),cx,font=f(66),fill=(255,255,255),anchor='mm')
        for q,v in zip((1340,1430,1520),t): d.text((q,y),str(v),font=f(66),fill=(255,196,60),anchor='mm')
    d.text((60,650),'BALL',font=f(50),fill=(130,150,190),anchor='lm'); d.text((560,650),'STRIKE',font=f(50),fill=(130,150,190),anchor='lm'); d.text((1130,650),'OUT',font=f(50),fill=(130,150,190),anchor='lm')
    for x0,nq,on,cq in((250,3,3,(70,230,110)),(800,2,2,(255,196,60)),(1290,2,2,(255,70,60))):
        for i in range(nq): d.ellipse((x0+i*80,622,x0+i*80+56,678),fill=cq if i<on else (30,34,44))
    im.save(T+'/board.png')
board(); bx,by=pol(-1,478); an=math.radians(1)
def panel(n,x,y,z,w,h,a,m):
    dx,dy=math.cos(a)*w/2,math.sin(a)*w/2; mesh(n,[(x-dx,y-dy,z),(x+dx,y+dy,z),(x+dx,y+dy,z+h),(x-dx,y-dy,z+h)],[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)])
boxes('bframe',[(bx,by+3,34,138,4,70,an),(bx-50,by+4,0,5,5,36,an),(bx+50,by+4,0,5,5,36,an)],mat('steel',(.03,.035,.045),.5,metal=.6)); panel('board',bx,by,37,132,63,an,mat('bd',(0,0,0),.6,2.4,img=T+'/board.png'))
boxes('eye',[(*pol(4,424),0,70,3,30,-.07)],G)
# --- light towers
ST=mat('tower',(.05,.055,.07),.5,metal=.5); LAMP=mat('lamp',(1,1,1),.5,70,(1,.97,.9)); tw=[];lp=[]
for x,y,h in[(-335,215,150),(-215,440,155),(200,425,150),(300,205,145),(-215,-55,165),(215,-55,165)]:
    a=math.atan2(x,-(y-150)) ; cx,cy=x,y; tw+=[(cx-9*math.cos(a),cy-9*math.sin(a),0,2,2,h,a),(cx+9*math.cos(a),cy+9*math.sin(a),0,2,2,h,a)]+[(cx,cy,q,20,1,1,a) for q in range(20,h,18)]+[(cx,cy,h-1,48,2,27,a)]
    n=np.array([-x,150-y]);n=n/np.hypot(*n)
    for i in range(9):
        for j in range(4): e=(i-4)*5; lp.append((cx+math.cos(a)*e+n[0]*2,cy+math.sin(a)*e+n[1]*2,h+2+j*6,3.4,1.2,3.4,a))
    l=bpy.data.lights.new('s','SPOT'); l.energy=3.5e6; l.spot_size=math.radians(95); l.spot_blend=.8; l.shadow_soft_size=14; l.color=(1,.965,.9); o=bpy.data.objects.new('s',l); o.location=(x+n[0]*10,y+n[1]*10,h+12)
    from mathutils import Vector
    o.rotation_euler=(Vector((0,130,0))-o.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
boxes('towers',tw,ST); boxes('lamps',lp,LAMP)
# --- the city: window textures, world-sized
def win(fn,lit,warm,seed,hz=0):
    g=np.random.default_rng(seed); N,M=64,96; a=np.zeros((M*8,N*8,3),'f4'); a[:]=(3,4,8)
    fl=g.random(M)<.06
    for i in range(M):
        for j in range(N):
            if g.random()<(lit if not fl[i] else .85):
                q=np.array((255,190,105) if g.random()<warm else (190,215,255))*g.uniform(.25,1); a[i*8+2:i*8+7,j*8+2:j*8+6]=q
            else: a[i*8+2:i*8+7,j*8+2:j*8+6]=(9,12,20)
    a=a*(1-hz*.75)+np.array([62,38,70])*hz
    Image.fromarray(a.astype('u1')).save(fn)
BM=[]
for ro in range(5):
    for i,(l,wm) in enumerate(((.30,.8),(.18,.55),(.38,.7),(.12,.9))): win(T+f'/w{ro}{i}.png',l,wm,ro*4+i,ro*.17); BM.append(mat(f'b{ro}{i}',(.05,.05,.07),.5,1.5,img=T+f'/w{ro}{i}.png'))
ROOF=mat('roof',(.015,.017,.025),.9); v=[];f=[];uv=[];mk=[]
def bld(x,y,z0,a,b,h,k):
    q=len(v); ox,oz=rng.integers(0,64)/64,rng.integers(0,96)/96
    for z in(z0,z0+h): v.extend([(x-a/2,y-b/2,z),(x+a/2,y-b/2,z),(x+a/2,y+b/2,z),(x-a/2,y+b/2,z)])
    for j in range(4):
        L=(a,b)[j%2]; f.append((q+j,q+(j+1)%4,q+4+(j+1)%4,q+4+j)); U=round(L/9)/64; V=round(h/12)/96; uv.extend([(ox,oz),(ox+U,oz),(ox+U,oz+V),(ox,oz+V)]); mk.append(k)
    f.append((q+4,q+5,q+6,q+7)); uv.extend([(0,0)]*4); mk.append(20)
beac=[];tanks=[]
for row,(y0,hl,hh,wd,g) in enumerate(((620,38,72,85,14),(780,55,115,95,20),(1000,80,190,105,26),(1350,110,300,115,40),(1850,150,430,130,60))):
    x=-1500-row*260
    while x<1500+row*260:
        a=rng.uniform(.6,1.25)*wd; b=rng.uniform(.6,1.1)*wd; pk=math.exp(-((x+430)/300)**2)+.9*math.exp(-((x-560)/330)**2); h=(hl+(hh-hl)*rng.random()**1.6)*(.62+(.85 if row>1 else .2)*pk); y=y0+rng.uniform(-20,40); k=row*4+int(rng.integers(4)); bld(x+a/2,y,0,a,b,h,k)
        if row>1 and rng.random()<.5: bld(x+a/2,y,h,a*.62,b*.62,h*.22,k); h*=1.22
        if row>2 and rng.random()<.35: tanks.append((x+a/2,y,h,3,3,rng.uniform(50,120),0)); beac.append((x+a/2,y,h+tanks[-1][5],6,6,6,0))
        if row<2 and rng.random()<.55: wx=x+a*rng.uniform(.3,.7); [tanks.append((wx+dx,y+dy,h,.8,.8,9,0)) for dx in(-4,4) for dy in(-4,4)]; bpy.ops.mesh.primitive_cylinder_add(radius=7,depth=13,location=(wx,y,h+15.5)); bpy.context.object.data.materials.append(ROOF); bpy.ops.mesh.primitive_cone_add(radius1=7.6,depth=5,location=(wx,y,h+24.5)); bpy.context.object.data.materials.append(ROOF)
        x+=a+rng.uniform(4,g)
# side streets: buildings down both flanks
for s in(-1,1):
    for y in range(-60,620,92): bld(s*(500+rng.uniform(0,40)),y,0,80,82,rng.uniform(60,150),int(rng.integers(4))); bld(s*(640+rng.uniform(0,60)),y,0,90,84,rng.uniform(120,300),int(rng.integers(4)))
for x,y,a,h,k,sp in((-400,1500,120,560,14,150),(520,1600,130,500,13,60),(690,1420,90,430,12,120)):
    bld(x,y,0,a,a,h*.7,k); bld(x,y,h*.7,a*.72,a*.72,h*.2,k); bld(x,y,h*.9,a*.42,a*.42,h*.1,k); tanks.append((x,y,h,5,5,sp,0)); beac.append((x,y,h+sp,7,7,7,0))
mesh('city',v,f,BM+[ROOF],uv=uv,mi=mk); boxes('masts',tanks,ROOF); boxes('beacons',beac,mat('beacon',(1,.05,.03),.5,30))
# --- sky: dusk glow under deep blue
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); se=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'],se.inputs[0]); nt.links.new(se.outputs['Z'],cr.inputs[0]); nt.links.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1
e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.42,.15,.10,1); e[1].position=1; e[1].color=(.002,.004,.016,1)
for p,q in((.07,(.24,.075,.13,1)),(.16,(.07,.04,.14,1)),(.34,(.012,.018,.07,1))): x=e.new(p); x.color=q
# --- camera and render
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.clip_end=20000
loc,tgt,lens={'wide':((-30,-205,120),(8,330,50),22.5),'tall':((-14,-215,125),(4,330,78),26)}[CAM]
co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cam.lens=lens
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SAMP; cy.use_denoising=True; cy.max_bounces=4; cy.sample_clamp_indirect=4
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=0
sc.render.image_settings.file_format='PNG'; sc.render.filepath=OUT; bpy.ops.render.render(write_still=True)

im=np.asarray(Image.open(OUT).convert('RGB')).astype('f4')/255
from scipy.ndimage import gaussian_filter as gf
k=max(W,H)/1920; b=np.clip(im-.955,0,1)*np.array([1,.95,.85])/.045; hot=np.stack([gf(b[...,c],3*k)*.05+gf(b[...,c],16*k)*.20+gf(b[...,c],60*k)*.28 for c in range(3)],-1)
o=1-(1-im)*(1-np.clip(hot,0,1)*.8); Image.fromarray((np.clip(o,0,1)*255).astype('u1')).save(OUT)
