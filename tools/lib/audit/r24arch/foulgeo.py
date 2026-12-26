# Can the collision alone, in three dimensions, say which mishits go foul? MLB's own swings that touched the ball, one bell of inches off center; fitted on half, read on the other (state.md 520l).   python3 -I foulgeo.py CACHE.pkl (lt.py's)
import pandas as pd,numpy as np,sys,time; from scipy.optimize import minimize
t0=time.time(); d=pd.read_pickle(sys.argv[1]); d=d[((d.foul==1)|(d.inplay==1))&d.y.isin([2025,2026])]; q=d[d.attack_angle.between(-30,45)&d.attack_direction.between(-50,50)&d.swing_path_tilt.between(10,60)&d.bat_speed.between(45,95)&d.release_speed.notna()&d.vaa.notna()&d.plate_z.notna()].sample(160000,random_state=3).reset_index(drop=True)
rg=np.random.default_rng(5); R=np.pi/180; n=len(q); half=np.arange(n)%2; fair=(q.inplay==1).values; la=q.launch_angle.values; ev=q.launch_speed.values; E=np.array([-91,-60,-50,-40,-30,-20,-10,0,10,20,30,40,50,60,70,80,91])-.5
th=-q.attack_direction.values*R; aa=q.attack_angle.values*R; tl=q.swing_path_tilt.values*R; vb=.915*q.release_speed.values; va=q.bat_speed.values; dn=-q.vaa.values*R; h=q.plate_z.values-2.45; br=(~q.pitch_type.isin(['FF','SI','FC'])).values
z1,z2,z3,z4=rg.normal(size=(4,n)); U=rg.uniform(size=n)
def hit(x,keep=False):
    m,mh,s,sb,rmax,fr,gr,lose=x[:8]; g=th+z2*4*R # the bat's direction, a little unsure
    # x: to the pull side, y: to center, z: up. The bat's axis lies across, barrel under the hands.
    A=np.c_[-np.cos(tl)*np.cos(g),np.cos(tl)*np.sin(g),-np.sin(tl)]; B=np.c_[np.sin(g)*np.cos(aa),np.cos(g)*np.cos(aa),np.sin(aa)]*va[:,None]*(1-lose*np.abs(z3))[:,None]; P=np.c_[0*vb,-np.cos(dn),-np.sin(dn)]*vb[:,None]
    W=B-P; c=W-(W*A).sum(1)[:,None]*A; c/=np.linalg.norm(c,axis=1)[:,None]; u=np.cross(A,c); u*=np.sign(u[:,2])[:,None]
    D=m+mh*h+z1*s*np.where(br,sb,1); D=np.where(np.abs(D)>rmax,np.nan,D); sn=D/2.75; N=np.sqrt(1-sn**2)[:,None]*c-(-sn)[:,None]*u if False else np.sqrt(1-sn**2)[:,None]*c+sn[:,None]*u
    w=(W*N).sum(1); slip=W-w[:,None]*N; sp=np.linalg.norm(slip,axis=1); J=(1.2242+.00091*(160-w))*w; f=np.minimum(gr*sp,fr*J); V=P+J[:,None]*N+(f/np.maximum(sp,1e-6))[:,None]*slip; e=np.linalg.norm(V,axis=1); l=np.degrees(np.arcsin(np.clip(V[:,2]/e,-1,1))); y=np.degrees(np.arctan2(V[:,0],V[:,1])); ok=np.abs(y)<=45
    if keep: gone=U>1/(1+np.abs((D+.03)/1.4315)**3.908); ok&=~gone
    return D,l,e,y,ok
H=lambda v:np.histogram(v[np.isfinite(v)],E)[0]
def rows(x,k,keep=False): D,l,e,y,ok=hit(x,keep); i=(half==k)&np.isfinite(D); T=i.sum()/100; return H(l[i&ok])/T,H(l[i&~ok])/T
def mlb(k): i=half==k; T=i.sum()/100; return H(la[i&fair])/T,H(la[i&~fair])/T,(i&~fair&np.isnan(la)).sum()/T
def cost(x,k,keep=False):
    if x[2]<.3 or x[4]>2.74 or x[4]<1.5 or min(x[5:7])<0 or x[7]<0: return 99
    a,b=rows(x,k,keep); A,B,none=mlb(k); extra=np.maximum(b-B,0)[[0,1,2,14,15]].sum(); miss=max(0,extra-none) # what we have too much of at the ends may be MLB's fouls with no angle
    o=b.copy(); return np.abs(a-A).sum()+np.abs(b-B)[3:14].sum()+np.maximum(B-b,0)[[0,1,2,14,15]].sum()+miss+3*abs(a.sum()-A.sum())*.3
f=lambda v:' '.join('%5.2f'%i for i in v)
A,B,none=mlb(1); print('MLB  fair',f(A),'%.1f'%A.sum()); print('MLB  foul',f(B),'%.1f + %.1f with no angle'%(B.sum(),none)); i=~fair
for name,keep,x0 in (('geometry alone',False,[0,.45,1.3,1.1,2.6,.3,.2857,.1]),('with our cut at 1.43 in',True,[0,.45,1.3,1.1,2.6,.3,.2857,.1])):
    r=minimize(cost,x0,args=(0,keep),method='Nelder-Mead',options=dict(maxfev=230,initial_simplex=np.array([x0]+[[v+(k==j)*[.3,.3,.25,.15,-.2,.1,.08,.08][j] for k,v in enumerate(x0)] for j in range(8)]))); x=r.x; a,b=rows(x,1,keep); D,l,e,y,ok=hit(x,keep); print(name,'mean, a foot higher, sd, x slow types, most, friction, grip, loss:',np.round(x,3).tolist(),'| cost first half %.1f, second %.1f'%(cost(x,0,keep),cost(x,1,keep)),'%.0fs'%(time.time()-t0)); print('     fair',f(a),'%.1f'%a.sum()); print('     foul',f(b),'%.1f'%b.sum()); g=np.isfinite(D)
    print('     median mph of fouls: from -60 by 10 | MLB',[round(float(np.nanmedian(ev[i&(la>=p)&(la<p+10)]))) for p in range(-60,70,10)],'ours',[round(float(np.median(e[g&~ok&(l>=p)&(l<p+10)]))) for p in range(-60,70,10)],'| fouls that leave backward %.2f; inches at which half go backward: over %.2f, under %.2f'%((np.abs(y[g&~ok])>90).mean(),*[np.interp(.5,[ (np.abs(y[g&(D*s>v)&(D*s<v+.15)])>90).mean() if (g&(D*s>v)&(D*s<v+.15)).sum()>30 else 1 for v in np.arange(1,2.7,.15)],np.arange(1,2.7,.15)+.075) for s in (-1,1)]))
