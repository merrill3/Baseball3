# The outside answer's mends to the collision, each alone: where is contact hardest, by attack angle? (state.md 521c)   python3 -I hard3d.py
import numpy as np,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import hardtest as H
R=np.pi/180; dot=lambda a,b:(a*b).sum(-1,keepdims=True); U=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
def hit(al,psi,va=72.,vp=83.,fall=6.5,spin=15.,tilt=32.,f=.2857,fa=.2857,cap=.3,qmode='normal'):
    al,psi,va,vp,fall,spin=[np.asarray(z,float) for z in np.broadcast_arrays(al,psi,va,vp,fall,spin)]; g=max(tilt,.01)*R; o=np.zeros_like(al)
    if tilt<1: v=np.stack([np.cos(al*R),o,np.sin(al*R)],-1); N=np.stack([-np.sin(al*R),o,np.cos(al*R)],-1)
    else:
        b=np.arcsin(np.clip(np.sin(al*R)/np.sin(g),-.95,.95)); v=np.stack([np.cos(b),-np.sin(b)*np.cos(g),np.sin(b)*np.sin(g)],-1); N=np.broadcast_to(np.array([0,np.sin(g),np.cos(g)]),v.shape)
        b8=np.arcsin(np.sin(8*R)/np.sin(g)); h=np.arctan2(np.sin(b8)*np.cos(g),np.cos(b8)); c,s=np.cos(h),np.sin(h); rot=lambda z:np.stack([z[...,0]*c-z[...,1]*s,z[...,0]*s+z[...,1]*c,z[...,2]],-1); v,N=rot(v),rot(N) # the plane turned so that a usual swing heads for center
    ax=np.cross(N,v); ball=np.stack([-np.cos(fall*R),o,-np.sin(fall*R)],-1)*vp[...,None]; bat=v*va[...,None]; rel=ball-bat   # the ball, seen from the bat
    m=U(-(rel-dot(rel,ax)*ax)); n=m*np.cos(psi)[...,None]+np.cross(ax,m)*-np.sin(psi)[...,None]; t=np.cross(n,ax); t=np.where(t[...,2:]<0,-t,t)
    w=-dot(rel,n); W=np.linalg.norm(rel,axis=-1,keepdims=True) if qmode=='total' else w; out=(1+.2242+.00091*(160-W))*w
    sp=spin[...,None]*np.abs(t[...,2:]); st=dot(rel,t)+sp; sa=dot(rel,ax)   # backspin moves the surface up at the contact (rule 3's sign)
    J=-f*st*t-fa*sa*ax; L=np.linalg.norm(J,axis=-1,keepdims=True); J=J*np.minimum(1,cap*out/np.maximum(L,1e-9)); u=ball+out*n+J; return np.arctan2(u[...,2],np.hypot(u[...,0],u[...,1]))/R,np.linalg.norm(u,axis=-1)
def top(a,**k): p=np.arange(-60,60,.1)*R; l,e=hit(np.full(p.shape,a),p,**k); i=e.argmax(); return l[i],e[i],[np.interp(x,l[np.argsort(l)],e[np.argsort(l)]) for x in (a-20,a+20)]
if __name__=='__main__':
    P=[('as the game (2D)',dict(tilt=0)),('2D, q by the whole closing speed',dict(tilt=0,qmode='total')),('2D, grip .35, no cap',dict(tilt=0,f=.35,cap=9)),('2D, both',dict(tilt=0,f=.35,cap=9,qmode='total')),('3D tilt 32',dict()),('3D, both (its pick)',dict(f=.33,fa=.38,cap=9,qmode='total')),('3D tilt 24, both',dict(tilt=24.,f=.33,fa=.38,cap=9,qmode='total')),('3D tilt 40, both',dict(tilt=40.,f=.33,fa=.38,cap=9,qmode='total'))]
    print('MLB: a degree of attack 1.13; top at attack 8: 9.4 (four-seamers 8.6)'); A=[-2,2.5,7.5,12.5,17.5,22]; r=np.random.default_rng(3); n=40000
    al=r.normal(8.8,7.2,n); off=np.arcsin(np.clip(r.normal(0,1.28,n)/2.75,-.95,.95)); va=r.normal(72,3.5,n); vp=r.normal(82,4,n); fl=r.normal(6.4,1.6,n); sp=r.normal(9,9,n)
    for name,k in P:
        t=[top(a,**k) for a in A]; s=np.polyfit(A,[x[0] for x in t],1); print('%-34s top at'%name,' '.join('%5.1f'%x[0] for x in t),'| slope %.2f, at 8: %.1f | at 7.5: lost 20 below %.1f, 20 above %.1f mph'%(s[0],np.polyval(s,8),t[2][1]-t[2][2][0],t[2][1]-t[2][2][1]))
        la,ev=hit(al,off,va=va,vp=vp,fall=fl,spin=sp,**k)
        for e in (0,2.5):
            a=al+r.normal(0,e,n); q=(ev*np.exp(r.normal(0,.04,n)))/(1.2242*va+.2242*vp); w=abs(la-a)<25; f=H.fit(la[w],a[w]-8,q[w]); print('      40,000 swings, attack read %.1f degrees off: top at 8 %5.1f, a degree %4.2f, bend %.2f'%(e,*f))
