# A plain right hand holding the ball, built from rounded bones (a distance field, then a mesh). Also needs scikit-image.
#   v/bin/python hand.py OUT.png --grip=four|two|slider|curve [--size=600] [--samples=16] [--cam=back|side|front|top] [--detail=300]
# Hand frame, inches: ball at 0,0,0; the throw goes +y; fingers over the top (+z); thumb side is -x (a right hand seen from behind).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
import bpy, ball as K
from mathutils import Matrix, Vector
R=K.R
def over(x,lean,tip,ls=(.92,1.05),r=.27):     # a finger laid over the ball: side offset, lean (degrees), where the tip rests past the top
    rho=R+r-.03; a=math.radians(tip); q=[]; h=math.asin(np.clip(x/rho,-1,1)); l=math.radians(lean)
    for L in(0,*ls): a-=L/(rho*math.cos(h)); p=np.array([rho*math.sin(h),rho*math.cos(h)*math.sin(a),rho*math.cos(h)*math.cos(a)]); q.append((p[0]*math.cos(l)+p[1]*math.sin(l),p[1]*math.cos(l)-p[0]*math.sin(l),p[2]))
    return q                                  # tip, last joint, middle joint
#        index: offset, lean, tip   middle: offset, lean, tip   thumb tip
GRIPS={'four':((-.36,0,24),(.40,0,30),(-.05,-.05,-1.70)),'two':((-.68,0,22),(.68,0,28),(-.05,-.05,-1.70)),
       'slider':((.10,5,24),(.72,5,30),(-.35,0,-1.70)),'curve':((-.08,-4,24),(.54,-4,32),(-.35,.10,-1.68))}
def seat(g):                                  # turn the ball until the fingers sit on the seams the grip asks for; returns ball-to-hand rotation and the misses
    from scipy.optimize import minimize
    from scipy.spatial.transform import Rotation as Q
    (i,m,t)=GRIPS[g]; un=lambda p:np.array(p)/np.linalg.norm(p); sl=lambda a,b,f:un(un(a)*(1-f)+un(b)*f); I=over(*i); M=over(*m,ls=(.95,1.15)); go=lambda F:un(np.array(F[0])-np.array(F[1]))
    along=lambda F:[sl(F[0],F[1],f) for f in(0,.35,.7,1)]
    on={'four':[un(I[0]),un(M[0])],'two':along(I)+along(M),'slider':along(M),'curve':along(M)+[un(t)]}[g]; on=np.array(on); fd=[(0,go(I)),(1,go(M))] if g=='four' else []
    P=K.S.P[::20]; T=K.S.T[::20]
    def cost(v,full=False):
        q=Q.from_rotvec(v).inv().apply(on); c=q@P.T; k=c.argmax(1); d=np.arccos(np.clip(c.max(1),-1,1))*R; e=(d**2).sum()
        for n,f in fd: e+=.15*(Q.from_rotvec(v).inv().apply(f)@T[k[n]])**2
        if g=='four': e-=.02*Q.from_rotvec(v).apply([[0,1,0],[0,-1,0],[1,0,0],[-1,0,0]])[:,0].max()          # the horseshoe opens beside the middle finger
        return d if full else e
    r=np.random.default_rng(3); st=[Q.random(random_state=r).as_rotvec() for _ in range(300)]; st=sorted(st,key=cost)[:14]
    b=min((minimize(cost,x,method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-7,maxiter=400)) for x in st),key=lambda o:o.fun).x; return Q.from_rotvec(b).as_matrix(),cost(b,True)
def bones(g):
    (i,m,t)=GRIPS[g]; I=over(*i); M=over(*m,ls=(.95,1.15)); k=[(-.86,-2.55,.30),(.02,-2.72,.42),(.86,-2.62,.22),(1.62,-2.45,-.22)]; W=(.25,-3.75,-2.75)
    F=[[I[0],I[1],I[2],k[0]],[M[0],M[1],M[2],k[1]],[(1.33,-.22,-1.08),(1.70,-.42,-.36),(1.68,-1.05,.46),k[2]],[(1.62,-1.12,-1.62),(2.12,-.98,-1.05),(2.20,-1.38,-.30),k[3]],[t,(-.62,-1.02,-1.66),(-1.12,-2.02,-1.62),(-.62,-3.05,-2.05)]]
    return F,k,W
RAD=[(.255,.285,.325,.40),(.265,.295,.335,.41),(.25,.28,.32,.40),(.215,.24,.275,.36),(.32,.36,.42,.58)]
def cone(P,a,b,ra,rb):                        # distance to a bone whose thickness runs from ra to rb
    a,b=np.array(a,'f4'),np.array(b,'f4'); d=b-a; h=np.clip(((P-a)@d)/(d@d),0,1); return np.linalg.norm(P-a-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def field(P,g):
    F,k,W=bones(g); D=None; W=np.array(W); fs=[]
    for f,r in zip(F,RAD):
        d=cone(P,f[0],f[1],r[0],r[1])
        for n in(1,2): d=smin(d,cone(P,f[n],f[n+1],r[n]*(1 if n==1 else .97),r[n+1]),.10)
        fs.append(d)
    palm=None; wr=[W+np.array([x,0,0]) for x in(-.55,-.15,.25,.6)]
    for n in range(4): d=cone(P,k[n],wr[n],.42,.62); palm=d if palm is None else smin(palm,d,.35)
    palm=smin(palm,cone(P,(-.75,-2.6,-1.55),(-.3,-3.6,-2.5),.62,.66),.35)                       # the ball of the thumb
    palm=smin(palm,cone(P,(1.35,-2.75,-1.3),(.75,-3.6,-2.5),.55,.62),.35)                       # the heel, little-finger side
    fa=W+np.array([.3,-4.2,-9.6]); arm=np.minimum(cone(P,W+np.array([-.42,0,-.1]),fa+np.array([-.6,0,0]),.78,1.5),1e9); arm=smin(arm,cone(P,W+np.array([.42,0,-.1]),fa+np.array([.6,0,0]),.78,1.5),.5)
    palm=smin(palm,arm,.6); D=fs[0]
    for d in fs[1:4]: D=smin(D,d,.05)
    D=smin(D,fs[4],.05); D=smin(D,palm,.28)
    b=R+.018-np.linalg.norm(P,axis=-1); return np.maximum(D,b)                                   # skin flattens against the ball
def nails(v,g):                               # 1 on the fingernails, by place on the last bone, away from the ball
    out=np.zeros(len(v)); F=bones(g)[0]
    for f,r in zip(F,RAD):
        a,b=np.array(f[0]),np.array(f[1]); t=(a-b)/np.linalg.norm(a-b); up=a/np.linalg.norm(a); up-=t*(up@t); up/=np.linalg.norm(up); s=np.cross(t,up)
        q=v-a; x,y,z=(q@t)/r[0],(q@s)/r[0],(q@up)/r[0]; e=np.abs((x-.08)/.92)**2.8+np.abs(y/.78)**2.8; out=np.maximum(out,(1-K.ss(.72,1.0,e))*K.ss(.05,.3,z))
    return out
def hand(g,m,vox=.036):
    lo,hi=np.array([-2.8,-9.6,-13.]),np.array([3.6,1.6,2.6]); ax=[np.arange(a,b,vox,dtype='f4') for a,b in zip(lo,hi)]; D=np.empty([len(a) for a in ax],'f4')
    for i in range(0,len(ax[0]),16): D[i:i+16]=field(np.stack(np.meshgrid(ax[0][i:i+16],ax[1],ax[2],indexing='ij'),-1),g)
    v,f,_,_=marching_cubes(gaussian_filter(D,1.1),0); v=v*vox+lo; n=nails(v,g)
    me=bpy.data.meshes.new('hand'); me.from_pydata(v.tolist(),[],f[:,::-1].tolist()); me.materials.append(m); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); a=me.attributes.new('near','FLOAT','POINT'); a.data.foreach_set('value',n.astype('f4'))
    o=bpy.data.objects.new('hand',me); bpy.context.scene.collection.objects.link(o); return o
def skin():
    n=K.Nt('skin'); b=n.b; nail=n('ShaderNodeAttribute',attribute_name='near').outputs['Fac']; col=n.mix(n.ramp(n.noise(1.6,4),.3,.7),(.50,.275,.175),(.40,.205,.125)); col=n.mix(n.math('MULTIPLY',nail,.75),col,(.62,.385,.29))
    n.link(col,b.inputs['Base Color']); n.link(n.math('SUBTRACT',.52,n.math('MULTIPLY',nail,.24)),b.inputs['Roughness']); b.inputs['Subsurface Weight'].default_value=.18; b.inputs['Subsurface Radius'].default_value=(.16,.06,.03); b.inputs['Subsurface Scale'].default_value=1
    q=n.bump(n.noise(22,4),.006,.4); q=n.bump(nail,.018,.9,q); n.link(q,b.inputs['Normal']); return n.m
CAMS={'back':((-3.5,-15,7.5),(.1,-.9,-.35)),'side':((-15,-3,3.5),(0,-1.1,-.4)),'front':((-5,15,4),(.2,-.8,-.3)),'top':((-6,8.5,11.5),(-.05,-1.0,-.35))}
if __name__=='__main__':
    opt=dict(a[2:].split('=',1) for a in sys.argv[1:] if a.startswith('--')); out=[a for a in sys.argv[1:] if not a.startswith('--')][0]; g=opt.get('grip','four')
    bpy.ops.wm.read_factory_settings(use_empty=True); K.studio(int(opt.get('size',600)),int(opt.get('samples',16))); b=K.ball(int(opt.get('detail',300))); hand(g,skin())
    M3,miss=seat(g); print(g,'grip: fingers miss the seam by',np.round(miss,2),'in'); b.rotation_quaternion=Matrix(M3.tolist()).to_quaternion()
    loc,to=CAMS[opt.get('cam','back')]; c=bpy.context.scene.camera; c.location=loc; c.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.data.lens=98
    if 'threads' in opt: bpy.context.scene.render.threads_mode='FIXED'; bpy.context.scene.render.threads=int(opt['threads'])
    r=Matrix.Rotation(math.atan2(loc[0],-loc[1]),3,'Z')       # the lights walk round with the camera
    for o in bpy.context.scene.objects:
        if o.type=='LIGHT': o.location=r@o.location; o.location*=1.5; o.data.energy*=1.9; o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
    K.shoot(out)
