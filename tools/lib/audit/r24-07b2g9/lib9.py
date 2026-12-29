# 7b2g9's shared parts: the true ceiling; the hung collision for any axis (`hit`); the bend in flight by the game's own rule; MLB's swings with each pitch's own fall, lift and speed at the plate.   from lib9 import *   (run with /root/w/py/v/bin/python -I -W ignore)
import os,sys,json,numpy as np,pandas as pd; H9=os.path.dirname(os.path.abspath(__file__)); RAD=np.pi/180; Y=(2024,2025,2026); Q=[.05,.1,.25,.5,.75,.9,.95]
T=lambda v,f='%.1f':' '.join('-' if x!=x else f%x for x in np.asarray(v,float).ravel())
def ceil_(c,t): return np.degrees(np.arcsin(np.sqrt(np.clip(np.sin(np.abs(c)*RAD)**2+np.cos(t*RAD)**2,0,1))))   # highest launch with nothing kept along a bat square to its travel; 90 when the climb is steeper than the tilt
def axes(up,ti):   # the travel v, the plane's normal n, the line along the bat a (toward the tip: the other way, down), as hit3 has them
    t,c=ti*RAD,up*RAD; n3=np.cos(t); n1=-np.tan(c)*n3; n2=-np.sqrt(np.maximum(1e-6,1-n3**2-n1**2)); nn=np.sqrt(n1**2+n2**2+n3**2); n1,n2,n3=n1/nn,n2/nn,n3/nn; v1,v3=np.cos(c),np.sin(c); return (v1,0*v1,v3),(n1,n2,n3),(-v3*n2,v3*n1-v1*n3,v1*n2)
dot=lambda a,b:a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; cross=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def hit(xx,vb,va,down,up,ad,ti,vz,bk=.714,lead=0.,how='plane',haa=0.,flat=0.):
    """hit3 with the bat's axis free: `lead` turns the tip forward (the face to the pull side) beyond square, in the swing's plane or round the vertical ('up'); `flat` hangs the barrel that many degrees less than its plane; `haa` the pitch's own way sideways at the plate (toward the pull side +). bk: share of the pitch's speed along the bat that is kept (the bat gives the rest of its own); 0 = nothing at all along the bat. Launch, direction (pull +), speed."""
    v,n,a=axes(up,ti); L=lead*RAD
    if how=='plane': a=tuple(a[i]*np.cos(L)+v[i]*np.sin(L) for i in range(3))
    else: a=(a[0]*np.cos(L)-a[1]*np.sin(L),a[1]*np.cos(L)+a[0]*np.sin(L),a[2])
    if np.any(np.asarray(flat)!=0): e=np.arcsin(np.clip(a[2],-1,1))+flat*RAD; h=np.hypot(a[0],a[1]); a=(a[0]/h*np.cos(e),a[1]/h*np.cos(e),np.sin(e))
    va_a=dot(v,a); s=tuple(v[i]-va_a*a[i] for i in range(3)); m=np.sqrt(dot(s,s)); s=tuple(q/m for q in s); n=cross(a,s); vs=va*m
    al,dn=(ad+haa)*RAD,down*RAD; p=(-vb*np.cos(dn)*np.cos(al),vb*np.cos(dn)*np.sin(al),-vb*np.sin(dn)); bv,bn=dot(p,s),dot(p,n); ba=bk*dot(p,a)+(1-bk)*va*va_a*(bk>0); spin=1.25*vz*n[2]
    th=np.arcsin(xx)+np.arctan2(-bn,-bv+vs); co,si=np.cos(th),np.sin(th); Bn,Bt,An,At=bv*co+bn*si,-bv*si+bn*co,vs*co,-vs*si; w=np.maximum(0,An-Bn); out=(1+.2242+.00091*(160-np.hypot(vs-bv,bn)))*w; g=.2857*(At-Bt-spin); sl=np.clip(g,-.3*out,.3*out); Vn,Vt=Bn+out,Bt+sl; ov,on=Vn*co-Vt*si,Vn*si+Vt*co
    o=tuple(ov*s[i]+on*n[i]+ba*a[i] for i in range(3)); sp=np.sqrt(dot(o,o)); return np.arcsin(np.clip(o[2]/sp,-1,1))/RAD,(np.arctan2(o[1],o[0])+ad*RAD)/RAD,sp
TU=dict(at=10.55,W=41.8,la=[-30,-10,-4,0,4,8,12,16,24,40,60],by=[.66,1.95,3.5,5.75,7.9,10.2,14.7,18.6,23.6,21.4,16.4])   # g8's SWING.steer.turn (r24-07b2r5i/arms/g8.json): degrees sideways in flight
def land_(p,la): u=(p-TU['at'])/TU['W']; return p+np.interp(la,TU['la'],TU['by'])*u/np.sqrt(1+u*u)
def off_(l,la):   # the direction off the bat that lands there
    lo,hi=np.full(np.shape(l),-120.),np.full(np.shape(l),120.)
    for _ in range(40): m=(lo+hi)/2; k=land_(m,la)<l; lo=np.where(k,m,lo); hi=np.where(k,hi,m)
    return (lo+hi)/2
def swings():   # touched balls, bat 50 mph up, everything about the bat read; launch and speed may be missing. One row a ball
    d=pd.read_pickle('/root/w/s9.pkl'); return d
def se3(v): v=np.asarray(v,float); return np.std(v,ddof=1)/np.sqrt(len(v))
KG=dict(FF='1 four',FA='1 four',SI='2 sink',FC='3 cut',SL='4 slide',ST='4 slide',SV='4 slide',CU='5 curve',KC='5 curve',CS='5 curve',CH='6 change',FS='6 change',FO='6 change',SC='6 change'); KN=['1 four','2 sink','3 cut','4 slide','5 curve','6 change']

# ---- the collision run backwards and forwards on MLB's swings
XG=np.concatenate([np.linspace(-.985,.6,52),np.linspace(.62,.97,36)])
def args(q,**k): a=dict(vb=q.vbp.values,va=q.bat.values,down=q.down.values,up=q.aa.values,ad=q.ad.values,ti=q.h.values,vz=q.vz.values); a.update(k); return a
def run9(q,x,**k): return hit(x,**args(q,**k))
def solve9(q,la,chunk=6000,**k):   # the place, on the forward side of the peak, that gives a launch; the direction there; the highest launch any place gives, and its place. A launch past the peak is left at the peak
    a=args(q,**k); n=len(q); O=np.zeros((5,n)); g=lambda v,i:v[i,None] if np.ndim(v) else v
    for z in range(0,n,chunk):
        i=np.arange(z,min(n,z+chunk)); L,Di,Sp=hit(XG[None,:],**{c:(g(v,i) if c not in('how','bk') else v) for c,v in a.items()}); r=np.arange(len(i)); pk=L.argmax(1); lo=np.where(np.arange(len(XG))[None,:]<=pk[:,None],L,np.inf).argmin(1); y=la[i][:,None]; ok=(np.arange(len(XG))[None,:]>=lo[:,None])&(np.arange(len(XG))[None,:]<pk[:,None]); up=ok&(L<=y); j=np.where(up.any(1),len(XG)-1-up[:,::-1].argmax(1),lo); j=np.minimum(j,np.maximum(pk-1,lo)); j=np.minimum(j,len(XG)-2); w=np.clip((y[:,0]-L[r,j])/np.where(abs(L[r,j+1]-L[r,j])<1e-9,1e-9,L[r,j+1]-L[r,j]),0,1); O[0,i]=Di[r,j]+w*(Di[r,j+1]-Di[r,j]); O[1,i]=XG[j]+w*(XG[j+1]-XG[j]); O[2,i]=L[r,pk]; O[3,i]=XG[pk]; O[4,i]=np.maximum(L[r,lo]-y[:,0],0)
    return O   # direction, place, peak, its place, how far under the lowest launch
# ---- a fair ball's direction: normal round middle + what is given, cut at the lines; spread s0 + s1 * speed lost past .08 (627's)
from scipy.optimize import minimize; from scipy.special import ndtr,ndtri
def fair9(D,seed=1):
    q=D[(D.r==3)&D.land.notna()&(D.land.abs()<=45)&D.la.between(-30,50)&D.ev.notna()].reset_index(drop=True).copy(); r=np.random.default_rng(seed); q['laj']=q.la+r.uniform(-.5,.5,len(q)); q['off0']=off_(q.land.values,q.laj.values); q['lo']=off_(np.full(len(q),-45.),q.laj.values); q['hi']=off_(np.full(len(q),45.),q.laj.values); q['lost']=np.clip(1-q.ev/(1.23*q.bat+.2116*q.v),0,.7); return q
def nll9(q,m,s0,s1): s=s0+s1*np.maximum(q.lost.values-.08,0); d=ndtr((q.hi.values-m)/s)-ndtr((q.lo.values-m)/s); return .5*((q.off0.values-m)/s)**2+np.log(s)+np.log(np.maximum(d,1e-9))
def tmean9(q,m,s0,s1): s=s0+s1*np.maximum(q.lost.values-.08,0); A,Z=(q.lo.values-m)/s,(q.hi.values-m)/s; f=lambda v:np.exp(-v*v/2)/np.sqrt(2*np.pi); return m+s*(f(A)-f(Z))/np.maximum(ndtr(Z)-ndtr(A),1e-9)
def fit9(q,mean,p0):   # mean(p) -> the given direction; the last two of the words are log s0, log s1
    f=lambda p:nll9(q,mean(p[:-2]),np.exp(p[-2]),np.exp(p[-1])).mean(); b=minimize(f,np.r_[p0,2.1,3.7],method='L-BFGS-B'); return b.x,b.fun
