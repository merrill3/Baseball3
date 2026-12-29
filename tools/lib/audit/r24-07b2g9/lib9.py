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
    al,dn=(ad-haa)*RAD,down*RAD; p=(-vb*np.cos(dn)*np.cos(al),vb*np.cos(dn)*np.sin(al),-vb*np.sin(dn)); bv,bn=dot(p,s),dot(p,n); ba=bk*dot(p,a)+(1-bk)*va*va_a*(bk>0); spin=1.25*vz*n[2]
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
