# The player's body from joint positions: rounded shapes blended together, one mesh each for jersey, pants and skin, plus stiff parts (head, cap, helmet, bat, glove).
# numpy and scikit-image only; player.py puts it in Blender. Inches. A LOOK is one player's recipe of dials (Claude's defaults below).
import numpy as np, math
from skimage.measure import marching_cubes
from motion import unit,face,Z
LOOK=dict(height=74,build=0.,belly=0.,legs=0.,skin=(.40,.205,.125),hair=(.012,.009,.008),hairlen=.3,beard=0.,highsocks=0,sleeves=0,pad=1,
          jersey=(.80,.80,.78),pants=(.80,.80,.78),trim=(.010,.115,.045),accent=(.80,.27,.025),shoe=(.012,.012,.014),number='7',team='BODEGAS',bat=(.62,.38,.17),glove=(.30,.12,.045))
class Vol:                                    # a box of space filled shape by shape; each shape only touches its own neighbourhood
    def __init__(s,pts,pad,h): p=np.array(pts); s.h=h; s.lo=p.min(0)-pad; s.n=np.ceil((p.max(0)+pad-s.lo)/h).astype(int)+1; s.D=np.full(s.n,50.,'f4'); s.W=np.zeros((*s.n,4),'f4')
    def cut(s,a,b): i=np.clip(np.floor((np.minimum(a,b)-s.lo)/s.h).astype(int),0,s.n-1); j=np.clip(np.ceil((np.maximum(a,b)-s.lo)/s.h).astype(int)+1,1,s.n); return tuple(slice(x,y) for x,y in zip(i,j))
    def pts(s,c): g=[s.lo[k]+np.arange(c[k].start,c[k].stop)*s.h for k in range(3)]; return np.stack(np.meshgrid(*g,indexing='ij'),-1).astype('f4')
    def add(s,c,d,k,rest=None):               # smooth union; `rest` is where this skin point sits on an unmoved body, so cloth folds and stitches travel with the player
        e=s.D[c]; h=np.clip(.5+.5*(e-d)/k,0,1); s.D[c]=e*(1-h)+d*h-k*h*(1-h)
        if rest is not None: w=np.exp(-np.clip(d,-3,9)/.55)[...,None].astype('f4'); s.W[c]+=np.concatenate([rest*w,w],-1)
    def bone(s,a,b,rs,k,fwd=None,org=(0,0,0),r2=None,flat=1.):  # radius along the bone from a list; fwd gives it a front
        a,b=np.asarray(a,float),np.asarray(b,float); m=max(rs)+2.2; c=s.cut(np.minimum(a,b)-m,np.maximum(a,b)+m); P=s.pts(c); d=b-a; L=np.linalg.norm(d); d=d/L; q=P-a; t=q@d.astype('f4'); u=np.clip(t/L,0,1); f=unit(fwd-d*(fwd@d)) if fwd is not None else unit(np.cross(d,[.3,.5,.8])); g=np.cross(f,d)
        x,y=q@g.astype('f4'),q@f.astype('f4'); r=np.interp(u,np.linspace(0,1,len(rs)),rs); ov=t-u*L; y2=y-(0 if r2 is None else np.interp(u,np.linspace(0,1,len(r2)),r2)); D=np.sqrt((x/flat)**2+y2*y2+ov*ov)-r; s.add(c,D,k,np.stack([x,y,t],-1)+np.array(org,'f4'))
    def ball(s,c0,r,k,rest=None): c0=np.asarray(c0,float); r=np.broadcast_to(r,3); c=s.cut(c0-r-2,c0+r+2); q=(s.pts(c)-c0)/r; s.add(c,(np.linalg.norm(q,axis=-1)-1)*r.min(),k)
    def mesh(s):
        v,f,_,_=marching_cubes(s.D,0); i=np.clip(np.round(v).astype(int),0,s.n-1); w=s.W[i[:,0],i[:,1],i[:,2]]; return v*s.h+s.lo,f[:,::-1],w[:,:3]/np.maximum(w[:,3:],1e-9)
T_=[-.30,-.12,0,.12,.22,.45,.75,.92,1.03,1.14]
def torso(V,J,L,lo,hi,puff,k=1.2):            # one loft from crotch to collar that twists from the hips' turn to the chest's
    b=L['build']; a_=np.array([4.6,6.7,7.2,6.8,6.3+.6*b,6.8+.4*b,8.4+.6*b,7.8+.5*b,5.4,2.9]); d_=np.array([3.4,4.6,4.8,4.5,4.2+.4*b,4.4+.3*b,5.1+.4*b,4.3+.3*b,3.4,2.7]); be=np.array([0,0,.3,1.,1.5,1.0,.2,0,0,0])*L['belly']
    p,s=J['pc'],J['sc']; H=np.linalg.norm(s-p); u=(s-p)/H; m=np.array([12,12,12.]); c=V.cut(p-m,s+m); c=tuple(slice(x.start,y.stop) if 0 else x for x,y in zip(c,c)); P=V.pts(c)-p; t=(P@u.astype('f4'))/H
    w=np.clip((t-.1)/.75,0,1); w=w*w*(3-2*w); l0=unit(J['hl']-u*(J['hl']@u)); l1=unit(J['sl']-u*(J['sl']@u)); an=math.acos(np.clip(l0@l1,-1,1)); an=an if np.cross(l0,l1)@u>0 else -an; f0=np.cross(l0,u); x0,y0=P@l0.astype('f4'),P@f0.astype('f4'); cs,sn=np.cos(an*w),np.sin(an*w)
    x=x0*cs-y0*sn; y=y0*cs+x0*sn                # f0 is the front; a turn by +an carries the front side toward the back of the frame
    curve=.9*np.sin(np.clip(t,0,1)*np.pi); y=y+curve*.5; a=np.interp(t,T_,a_)+puff; d=np.interp(t,T_,d_)+puff+np.where(y>0,np.interp(t,T_,be),0); q=(np.abs(x/a)**2.35+np.abs(y/d)**2.35)**(1/2.35); D=(q-1)*np.minimum(a,d)*.95
    D=np.maximum(D,np.maximum((lo-t)*H,(t-hi)*H)); V.add(c,D.astype('f4'),k,np.stack([x,y,t*H],-1).astype('f4'))
def fwdleg(J,s): return unit(face(J['foot'+s][1])*.6+J['hf']*.4)
def jersey(J,L,h):
    V=Vol([J['pc'],J['sc'],J['shF'],J['shB'],J['elbF'],J['elbB']],7,h); b=L['build']; torso(V,J,L,.262,1.10,.30)
    for s,sg in(('F',1),('B',-1)):
        a,e=J['sh'+s],J['elb'+s]; up=J['up']; V.ball(a-up*.3,(2.55+.35*b),2.6); V.bone(a+J['sl']*sg*-2.5,a+(e-a)*.74,[2.7+.3*b,2.75+.35*b,2.8+.4*b,2.85+.4*b,2.95+.4*b],2.0,J['sf'],(sg*30,0,20),flat=1.)
        V.bone(J['sc']+up*1.5+J['sl']*sg*2.0-J['sf']*.9,a-J['sl']*sg*.6+up*1.0-J['sf']*.5,[2.0+.3*b,1.75+.4*b,1.5+.4*b],2.2,J['sf'],(sg*7,0,18.3))      # the muscle that slopes from the neck down to the shoulder
    return V.mesh()
def pants(J,L,h):
    V=Vol([J['pc'],J['sc'],J['kneeF'],J['kneeB'],J['ankF'],J['ankB']],10,h); g=L['legs']+.5*L['build']; torso(V,J,L,-.26,.27,.27)
    for s,sg in(('F',1),('B',-1)):
        f=fwdleg(J,s); hp,kn,an=J['hip'+s],J['knee'+s],J['ank'+s]; V.ball(J['pc']+J['hl']*sg*2.9-J['hf']*1.7-Z*.8,(3.9+.3*g),2.2); V.bone(hp,kn,[4.3+.4*g,4.15+.45*g,3.6+.35*g,3.05+.2*g,2.75+.2*g],1.6,f,(0,0,-60),flat=.96)
        if L['highsocks']: V.bone(kn,kn+(an-kn)*.30,[2.85+.2*g,2.75+.2*g,2.45],1.0,f,(0,0,-42.5))
        else: V.bone(kn,kn+(an-kn)*.99,[2.85+.2*g,2.95+.2*g,2.75+.1*g,2.4,2.1,2.05],1.0,f,(0,0,-42.5),r2=[0,-.35,-.4,-.15,0,0])
    return V.mesh()
def socks(J,L,h):
    V=Vol([J['kneeF'],J['kneeB'],J['ankF'],J['ankB']],5,h)
    for s,sg in(('F',1),('B',-1)): f=fwdleg(J,s); kn,an=J['knee'+s],J['ank'+s]; V.bone(kn+(an-kn)*.22,an,[2.2,2.4,2.1,1.6,1.45,1.5],.5,f,(0,0,-42.5),r2=[-.3,-.5,-.4,-.15,0,0])
    return V.mesh()
def throat(J): return J['sc']-J['sf']*.5-J['up']*.5,J['head']-J['neck']*1.7-unit(J['look']*[1,1,0])*.9       # the neck runs from between the shoulders to the back of the skull
def collar(J,L,n=48,m=10):                   # a band round the bottom of the neck, dipping at the front
    b=L['build']; a,e=throat(J); d=unit(e-a); u=J['up']; f=unit(J['sf']-u*(J['sf']@u)); l=np.cross(f,u); c=a+d*((3.25)/(d@u)); T=np.linspace(0,2*np.pi,n,endpoint=False); q=np.linspace(0,2*np.pi,m,endpoint=False); R=3.02+.38*b; v=[]
    for t in T: o=l*math.sin(t)*1.0+f*math.cos(t)*1.0; p=c+o*R-u*(.95*max(0,math.cos(t))**2-.25*max(0,-math.cos(t))); v+=[p+(o*math.cos(k)*.30+u*math.sin(k)*.50) for k in q]
    v=np.array(v); return v,np.array([(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)]),v
def arms(J,L,h):
    V=Vol([J['shF'],J['shB'],J['elbF'],J['elbB'],J['wrF'],J['wrB'],J['head']],5,h); b=L['build']; n=J['neck']; V.bone(*throat(J),[3.0+.4*b,2.75+.35*b,2.6+.3*b],1.,J['sf'],(0,0,60))
    for s,sg in(('F',1),('B',-1)):
        a,e,w=J['sh'+s],J['elb'+s],J['wr'+s]; f=J['sf']; V.bone(a+(e-a)*.60,e,[1.8,1.95+.3*b,1.95+.3*b,1.8+.2*b,1.7+.1*b],.8,f,(sg*30,0,20)); V.bone(e,w,[1.7+.1*b,2.05+.25*b,1.85+.2*b,1.4+.1*b,1.2],.7,f,(sg*30,0,32),flat=1.06)
    return V.mesh()
def shoes(J,L,h,gz=lambda y:0.):
    o=[]
    for s in 'FB':
        ball,yaw,pit=J['foot'+s]; f=face(yaw); c,q=math.cos(pit*math.pi/180),math.sin(pit*math.pi/180); d=f*c-Z*q; n=f*q+Z*c; hi=np.clip((ball[2]-gz(ball[1]))/2.5,0,1); d2=unit(d*hi+f*(1-hi)); n2=unit(n*hi+Z*(1-hi)); V=Vol([ball-d*8,ball+d2*4,ball+n*5],2.5,h)
        V.bone(ball-d*7.0+n*1.25,ball+n*1.15,[1.35,1.25,1.5,1.62],.9,n,flat=1.); V.bone(ball+n*1.15,ball+d2*2.3+n2*.95,[1.62,1.5,1.12],.9,n2,flat=1.18); V.bone(ball-d*6.6+n*1.6,ball-d*5.4+n*3.9,[1.45,1.6,1.65],1.,f); V.bone(ball-d*4.8+n*2.7,ball-d*1.2+n*1.6,[1.45,1.25],1.2,n)
        P=V.pts(tuple(slice(0,x) for x in V.n))-ball; x=P@d.astype('f4'); sole=np.where(x>0,P@n2.astype('f4'),P@n.astype('f4')); V.D=np.maximum(V.D,-sole-.02); v,fa,r=V.mesh(); w=np.where((v-ball)@d>0,(v-ball)@n2,(v-ball)@n); o.append((v,fa,np.stack([w,w*0,w*0],1)))
    k=len(o[0][0]); return np.concatenate([o[0][0],o[1][0]]),np.concatenate([o[0][1],o[1][1]+k]),np.concatenate([o[0][2],o[1][2]])
# --------- stiff parts, built once. Head frame: origin at the head's middle, +y the way it looks, +z up, +x its right
def head(L,h=.11):
    V=Vol([(-4,-5,-5.5),(4,6,5)],.6,h); B=V.ball; bone=V.bone
    B((0,-.45,1.0),(2.95,3.75,3.45),.6); B((0,.9,-1.7),(2.25,2.5,2.6),1.1); B((0,2.35,-3.3),(1.15,.95,.85),.9); bone((-1.9,.0,-2.6),(-.7,2.2,-3.55),[.75,.6],.7); bone((1.9,.0,-2.6),(.7,2.2,-3.55),[.75,.6],.7)
    bone((-1.5,2.75,.95),(1.5,2.75,.95),[.42,.5,.42],.7); bone((0,3.15,.55),(0,3.85,-.95),[.3,.42],.45); B((0,3.35,-1.05),(.62,.5,.4),.3)
    for s in(-1,1): B((s*1.75,2.05,-.75),(.95,.8,.75),.7); B((s*2.95,-.35,-.3),(.32,.75,1.05),.25)
    c=tuple(slice(0,x) for x in V.n); P=V.pts(c)
    for s in(-1,1): e=(np.linalg.norm((P-np.array([s*1.22,3.55,.18]))/np.array([.85,.9,.55]),axis=-1)-1)*.55; k=.45; g=np.clip(.5-.5*(V.D+e)/k,0,1); V.D=V.D*(1-g)-e*g+k*g*(1-g)
    bone((-.75,3.12,-2.05),(.75,3.12,-2.05),[.22,.36,.22],.25); bone((-.6,3.02,-2.45),(.6,3.02,-2.45),[.2,.34,.2],.22)
    v,f,_=V.mesh(); return v,f,v
def dome(L,helmet,h=.13):
    g=.62 if helmet else .30; V=Vol([(-4.4,-5.2,-4),(4.4,8.2,6)],.5,h); c=tuple(slice(0,x) for x in V.n); P=V.pts(c); x,y,z=P[...,0],P[...,1],P[...,2]
    r=np.array([2.95,3.75,3.45])+g+np.array([0,0,.35]); D=(np.linalg.norm((P-np.array([0,-.45,1.0]))/r,axis=-1)-1)*r.min(); inn=(np.linalg.norm((P-np.array([0,-.45,1.0]))/(r-.22),axis=-1)-1)*r.min(); rim=1.25-(.10*(-y-.4))*(y<0); sh=np.maximum(np.maximum(D,-inn),rim-z)
    if helmet:                                 # the flap covers the ear that faces the pitcher: the left, which is -x
        fl=np.maximum(np.maximum(D-.05,-inn),np.hypot((y+.1)/1.75,(z+.5)/2.35)*1.9-1.9); fl=np.where(x<0,fl,9); sh=np.minimum(sh,fl); back=np.maximum(np.maximum(D,-inn),np.maximum(-.6-z,y+1.0)); sh=np.minimum(sh,back)
    zb=1.55-.055*x*x-.10*np.clip(y-3,0,9)*(1.3 if not helmet else .9); R=3.35; ye=3.0+2.95*np.sqrt(np.clip(1-(x/R)**2,0,1)); br=np.maximum(np.maximum(np.abs(z-zb)-.10,y-ye),np.maximum(np.abs(x)-R+.05,2.3-y)); br=np.maximum(br,-inn)
    V.D=np.minimum(sh,br).astype('f4'); v,f,_=V.mesh(); return v,f,np.stack([(v[:,1]>3.35)&(v[:,2]<2.2)]*3,1).astype(float)
def hairmesh(L,h=.13):
    V=Vol([(-4,-5,-4),(4,4,5)],.6,h); c=tuple(slice(0,x) for x in V.n); P=V.pts(c); g=.10+.5*L['hairlen']*np.clip((1.3-P[...,2])/1.6,0,1)[...,None]; r=np.array([2.95,3.75,3.45])+g; D=(np.linalg.norm((P-np.array([0,-.45,1.0]))/r,axis=-1)-1)*3.; y,z=P[...,1],P[...,2]; V.D=np.maximum(D,np.maximum(y-1.2-.5*np.clip(z,0,3)*.6,-1.6-1.6*L['hairlen']-z-.25*np.clip(y,-9,1))).astype('f4'); v,f,_=V.mesh(); return v,f,v
def beard(L,h=.11):
    V=Vol([(-4,-3,-6),(4,5,1)],.6,h); g=.08+.35*L['beard']; c=tuple(slice(0,x) for x in V.n); P=V.pts(c)
    V.ball((0,.9,-1.7),np.array([2.25,2.5,2.6])+g,1.1); V.ball((0,2.35,-3.3),np.array([1.15,.95,.85])+g,.9); V.bone((-1.9,0,-2.6),(-.7,2.2,-3.55),[.75+g,.6+g],.7); V.bone((1.9,0,-2.6),(.7,2.2,-3.55),[.75+g,.6+g],.7); y,z,x=P[...,1],P[...,2],P[...,0]; m=np.hypot(x/1.0,(z+2.2)/.62)*.6-.6; V.D=np.maximum(np.maximum(V.D,z+1.1+.35*np.clip(y,0,3)-(np.abs(x)>1.9)*1.0),np.where(y>1.5,-m,-9)); v,f,_=V.mesh(); return v,f,v
def bat(n=40,m=20):                           # knob at 0, pointing +z, 33.5 inches
    z=np.array([0,.05,.35,.6,.9,2,7,12,17,21,25,29,32,33,33.4,33.5]); r=np.array([.0,.75,.98,.85,.56,.49,.48,.55,.78,1.02,1.22,1.30,1.29,1.15,.75,.0]); a=np.linspace(0,2*np.pi,m,endpoint=False); v=np.stack([np.outer(r,np.cos(a)),np.outer(r,np.sin(a)),np.repeat(z[:,None],m,1)],-1).reshape(-1,3); f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(len(z)-1) for j in range(m)]; return v,f,v
def fist(h=.12):                              # wrapped round a handle that runs along z; the wrist is at -y
    V=Vol([(-2.2,-4,-2.6),(2.2,2,2.6)],.5,h)
    for i,z in enumerate((-1.35,-.47,.42,1.25)):
        r=(.43,.47,.47,.42)[i]; p=[(1.05*math.cos(a*math.pi/180),1.05*math.sin(a*math.pi/180),z) for a in(215,140,60,-15,-60)]
        for a,b in zip(p[:-1],p[1:]): V.bone(a,b,[r,r],.12)
        V.bone((-.35,-3.2,z*.45),(-.75,-.6,z),[.85,.72,.6],.5)
    V.bone((.35,-2.6,.7),(1.05,-.9,1.35),[.62,.55],.4); V.bone((1.05,-.9,1.35),(.45,.75,1.75),[.52,.42],.2); v,f,_=V.mesh(); return v,f,v
def throwhand(h=.12):                         # the ball sits at +y 2.2 from the palm's middle; the wrist is at -y, the palm faces +x
    V=Vol([(-2,-4,-2.6),(3.2,5,2.6)],.5,h)
    for z,l in((-1.3,0),(-.45,1),(.45,1),(1.25,0)):
        V.bone((-.1,-3.1,z*.5),(-.3,.5,z),[.75,.62,.5],.4)
        if l: V.bone((-.3,.5,z),(-.05,2.4,z*.8),[.46,.42],.15); V.bone((-.05,2.4,z*.8),(.95,3.75,z*.75),[.40,.36],.12)
        else: V.bone((-.3,.5,z),(.55,1.8,z*1.1),[.44,.40],.15); V.bone((.55,1.8,z*1.1),(1.5,1.6,z*1.05),[.38,.36],.12)
    V.bone((.2,-2.2,1.0),(1.3,-.3,1.5),[.62,.5],.4); V.bone((1.3,-.3,1.5),(2.2,1.0,.9),[.46,.38],.2); v,f,_=V.mesh(); return v,f,v
def mitt(h=.18):                              # the wrist at -y, the pocket faces +x: four fat stalls side by side, a thumb, a laced web between
    V=Vol([(-3.5,-3.5,-7),(6,11,7)],.6,h); V.ball((.1,1.6,-.2),(1.7,3.6,4.0),.8)
    for z,z2,l in((-3.4,-4.3,6.3),(-1.9,-2.2,8.2),(-.35,-.2,8.8),(1.1,1.7,8.6)): V.bone((-.1,1.6,z),(.6,l-2.6,z2),[1.25,1.12],1.0); V.bone((.6,l-2.6,z2),(2.3,l,z2*.94),[1.1,.85],.6)
    V.bone((.1,.2,2.6),(1.2,2.8,4.9),[1.45,1.25],.8); V.bone((1.2,2.8,4.9),(2.4,5.8,5.0),[1.2,.9],.5); V.bone((-.2,-2.8,0),(0,.4,0),[2.0,2.4],.8)
    for q in(4.2,5.4,6.6,7.6): V.bone((1.2+.15*q,q,1.9),(1.4+.15*q,q-.5,4.6),[.42,.42],.22)
    for z in(2.7,3.7): V.bone((1.8,4.0,z),(2.5,7.7,z-.2),[.34,.34],.2)
    c=tuple(slice(0,x) for x in V.n); P=V.pts(c); e=(np.linalg.norm((P-np.array([4.1,3.6,.2]))/np.array([3.6,4.2,4.4]),axis=-1)-1)*3.6; k=.6; g=np.clip(.5-.5*(V.D+e)/k,0,1); D=V.D*(1-g)-e*g+k*g*(1-g); web=(P[...,1]>3.6)&(P[...,2]>1.9)&(P[...,2]<4.7); V.D=np.where(web,V.D,D); v,f,_=V.mesh(); return v,f,v
