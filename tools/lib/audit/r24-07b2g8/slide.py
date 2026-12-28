# 7b2g8 part 4: a what-if on hit3's own geometry, nothing fitted: our replay at Savant's hang (627's W1), and thin contact (place past a depth) with no grip in the plane of the path, with all the pitch's speed along the bat kept, or both. How many pass the ceiling, at what speeds, and whose speed they keep.   python -W ignore slide.py
import os,sys; H8=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H8+'/../r24-07b2g7'); from fit7 import *; ME7=os.path.realpath(H8+'/../r24-07b2g7')
W=json.load(open(ME7+'/out/p3-shared.json'))['W1']; x,D=our7(); _,xx,_,_,_=turn7(x,D,W); r=np.random.default_rng(8); print('our places x at 90 95 99 of 100:',T(np.quantile(xx,[.9,.95,.99]),'%.2f'))
def hitS(xx,vb,va,down,up,ad,ti,vz,fric,grip,bk):   # hit3 with grip and slide given ball by ball
    t,c,a,dn=ti*RAD,up*RAD,ad*RAD,down*RAD; n3=np.cos(t); n1=-np.tan(c)*n3; n2=-np.sqrt(np.maximum(1e-6,1-n3**2-n1**2)); nn=np.sqrt(n1**2+n2**2+n3**2); n1,n2,n3=n1/nn,n2/nn,n3/nn; v1,v3=np.cos(c),np.sin(c); a1,a2,a3=-v3*n2,v3*n1-v1*n3,v1*n2
    p1,p2,p3=-vb*np.cos(dn)*np.cos(a),vb*np.cos(dn)*np.sin(a),-vb*np.sin(dn); bv,bn,ba=p1*v1+p3*v3,p1*n1+p2*n2+p3*n3,bk*(p1*a1+p2*a2+p3*a3); spin=1.25*vz*n3; th=np.arcsin(xx)+np.arctan2(-bn,-bv+va); co,si=np.cos(th),np.sin(th); Bn,Bt,An,At=bv*co+bn*si,-bv*si+bn*co,va*co,-va*si; w=np.maximum(0,An-Bn); out=(1+.2242+.00091*(160-np.hypot(va-bv,bn)))*w; g=grip*(At-Bt-spin); sl=np.clip(g,-fric*out,fric*out); Vn,Vt=Bn+out,Bt+sl; ov,on=Vn*co-Vt*si,Vn*si+Vt*co; o1,o2,o3=ov*v1+on*n1+ba*a1,on*n2+ba*a2,ov*v3+on*n3+ba*a3; sp=np.sqrt(o1**2+o2**2+o3**2); return np.arcsin(np.clip(o3/sp,-1,1))/RAD,sp
vb=.915*x.v.values; A=(vb,x.bat0.values,x.down.values,x.climb.values,x.ad0.values,x.h.values,x.vz.values); one=np.ones(len(x)); L0,_=hitS(xx,*A,.3*one,.2857*one,.714*one); print('same as hit3: %.4f'%np.abs(L0-hit3(xx,*A[:5],A[5],None,A[6])[0]).max())
def say(n,xx,f,g,b,tilt=None):
    L,S=hitS(xx,*(A if tilt is None else (*A[:5],tilt,A[6])),f,g,b); true=L-x.climb.values-(90-x.h.values); seen=np.round(L)-x.aa.values-(90-x.h.values); k=true>1; o=seen>5; z=lambda c:('%.2f'%(100*c.mean()))
    s=''
    if o.sum()>300: X_=np.column_stack([np.ones(o.sum()),vb[o],x.bat0.values[o]]); q=np.linalg.lstsq(X_,S[o],rcond=None)[0]; s=' | speed 10 50 90 %s, on pitch %+.2f bat %+.2f'%(T(np.quantile(S[o],[.1,.5,.9]),'%.0f'),q[1],q[2])
    print('%-46s truly over by 1 %s; read over by 0 5 10 (camera on) %s %s %s%s | by pointing (over 5)'%(n,z(k),z(seen>0),z(o),z(seen>10),s),T([100*o[np.digitize(x.ad,AB)==i].mean() for i in range(7)]))
say('as it is',xx,.3*one,.2857*one,.714*one)
for d in (.9,.75,.6):
    t=abs(xx)>d; print(' thin = place past %.2f (%.1f in): %.1f of 100 touched undercut that thin'%(d,d*2.7,100*(xx>d).mean()))
    say('  no grip in the path\'s plane',xx,np.where(t,0,.3),np.where(t,0,.2857),.714*one); say('  no grip along the bat',xx,.3*one,.2857*one,np.where(t,1,.714)); say('  no grip at all',xx,np.where(t,0,.3),np.where(t,0,.2857),np.where(t,1,.714))
say('grips as hard as it can (friction 1)',xx,one,.2857*one,.714*one); say('stops dead along the bat',xx,.3*one,.2857*one,0*one)
for c in (.85,.66): say('the barrel hangs %.2f of the path'%c,xx,.3*one,.2857*one,.714*one,np.clip(c*x.h.values,3,75))
y=np.where(xx>.6,np.minimum(.9995,.6+(xx-.6)*1.0),xx); u=r.random(len(xx)); y=np.where((xx>.6)&(u<.5),r.uniform(.9,.9995,len(xx)),xx); say('half the thin ones moved to the very edge',y,.3*one,.2857*one,.714*one)
