# 7b2h's shared parts: the game's flight in numba with the base's numbers (arm i) and the new terms, MLB's flies, ours as played, and MLB's balls flown again with the balls' own scatter.   from lib7h import *
import numpy as np,pandas as pd,json,os,sys; from numba import njit,prange
PK=json.load(open('/root/w/parks.json')); B=PK['ball']; ARM=json.load(open('/home/user/Baseball3/tools/lib/audit/r24-07b2a2/arms/i.json')); EL=np.array(PK['elev'],float); AIR=np.exp(-B['air']['k']*(EL-B['air']['ref'])/B['air']['height']); OUT_=[i for i,k in enumerate(PK['id']) if k in('MTL','NM','SLC')]   # Montreal, and our two parks in air as thin as Denver's
# by: degrees of backspin a ball loses for each degree it starts toward the pull side of `at` (new; 0: the base). byq: the same, bent (its square, for 100). kop: sidespin's size on the opposite side, times k. ad: backspin a degree the bat points to the pull side. fr: an inch in front.
Q0=dict(drag=ARM['BALL.drag'],lift=B['lift'],**{k:PK['bend'][k] for k in('W','u0','at','k','a','sat','m')},bdrag=PK['bend']['drag'],sd=ARM['BALL.bend.sd'],dragSd=ARM['BALL.dragSd'],airSd=B['airSd'],by=0.,byq=0.,kop=1.,cl=60.,pw=.125); QK=list(Q0)
vec=lambda q:np.array([float(q[k]) for k in QK])
@njit(parallel=True,cache=True)
def _fly(ev,la,ps,aa,Z,air,ex,ab,Q,pk=np.zeros(0,np.int64),FT=np.zeros((1,361)),WT=np.zeros((1,361))):   # -> landing r, direction, time; r at 5 ft; direction read `ex` ft on along its heading (where a single is picked up); turn in ft off the starting line. ab: extra degrees of backspin
    n=len(ev); O=np.full((n,8),np.nan); drag0,lift0,WW,u0,at,k,a,sat,m,bdrag,sd,dsd,asd,by,byq,kop,cl,pw=Q; dt=.02
    for i in prange(n):
        v=ev[i]*5280/3600; l=la[i]*np.pi/180; psi=ps[i]*np.pi/180; A=air[i]*(1+asd*Z[i,3]); o=min(cl,max(-cl,ps[i]-at)); back=la[i]-u0-a*(aa[i]-9)-by*o-byq*o*abs(o)/100+ab[i]+sd*Z[i,0]; cut=k*(ps[i]-at+sd*Z[i,1])
        if cut<0: cut*=kop
        S2=back*back+cut*cut; g=np.sqrt(S2+WW*WW); lev=1/np.sqrt(1+sat*sat*back*back/900) if back>0 else 1.; rough=np.sqrt(back*back+m*m*cut*cut)
        L=lift0*A*lev*back/g*(1+dsd*Z[i,2]); C=lift0*A*cut/g; D=drag0*A*(1+bdrag*rough/g)*(1+dsd*Z[i,2])
        vr=v*np.cos(l); vh=v*np.sin(l); x=0.;y=0.;h=2.4+.6*min(1.,max(0.,(la[i]-10)/10));t=0.;pr=0.;ph=0.;first=True
        while t<12:
            s=np.sqrt(vr*vr+vh*vh); slow=(140/max(s,20.))**pw; up=L*slow; pull=D*slow; ar=-pull*s*vr-up*s*vh; ah=-pull*s*vh+up*s*vr-32.174; vr0=vr;vh0=vh
            if first: pr=ar;ph=ah;first=False
            vr+=(1.5*ar-.5*pr)*dt; vh+=(1.5*ah-.5*ph)*dt; pr=ar;ph=ah; psi+=C*slow*s*dt; mr=(vr0+vr)/2; mh=(vh0+vh)/2; x+=mr*np.sin(psi)*dt; y+=mr*np.cos(psi)*dt; h1=h+mh*dt; t+=dt; r=np.sqrt(x*x+y*y)
            if mh<0 and h>5. and h1<=5.: O[i,3]=r; O[i,6]=np.arctan2(x,y)*180/np.pi
            h=h1
            if len(pk) and O[i,7]!=O[i,7] and r>290 and y>0 and abs(x)<=y+.17:
                j=min(360.,max(0.,(np.arctan2(x,y)*180/np.pi+45)*4)); j0=int(j); j1=min(360,j0+1); F=FT[pk[i]]
                if r>=F[j0]*(1-j+j0)+F[j1]*(j-j0): O[i,7]=h-(WT[pk[i],j0]*(1-j+j0)+WT[pk[i],j1]*(j-j0))
            if h<=0:
                O[i,0]=r; O[i,1]=np.arctan2(x,y)*180/np.pi; O[i,2]=t; sp=np.sin(ps[i]*np.pi/180); cp=np.cos(ps[i]*np.pi/180); O[i,5]=x*cp-y*sp; x+=ex[i]*np.sin(psi); y+=ex[i]*np.cos(psi); O[i,4]=np.arctan2(x,y)*180/np.pi; break
        if O[i,3]!=O[i,3]: O[i,3]=O[i,0]; O[i,6]=O[i,1]
    return O
def fly(ev,la,s0,aa,q=Q0,Z=None,air=None,ex=None,ab=None,park=None,left=None):
    f=lambda v:np.ascontiguousarray(np.broadcast_to(np.asarray(v,float),n)).copy(); n=np.broadcast(ev,la,s0,aa).size; z=np.zeros(n)
    return _fly(f(ev),f(la),f(s0),f(aa),np.zeros((n,4)) if Z is None else Z,np.ones(n) if air is None else air,z if ex is None else f(ex),z if ab is None else f(ab),vec(q),*(() if park is None else (np.asarray(park).astype(np.int64)*2+1-np.asarray(left).astype(np.int64),FT_,WT_)))
R_,DIR,T_,R5,DP,TURN,D5,CLEAR=range(8)   # CLEAR: feet over the wall where it crosses it (over 0: a homer), with parks
FT_=np.array(PK['fence']); WT_=np.array(PK['wall']); FT_=np.stack([FT_,FT_[:,::-1]],1).reshape(-1,361); WT_=np.stack([WT_,WT_[:,::-1]],1).reshape(-1,361)   # row 2 x park for left-handers (pull side is right field, plus), + 1 for right
def read(o,out,sgl): return np.where(out,o[:,R5],o[:,R_]),np.where(out,o[:,D5],np.where(sgl,o[:,DP],o[:,DIR]))   # carry and direction as Savant gives them: a caught ball at the glove, a single where it was picked up
def ref(ev,la): return fly(ev,la,10.51,9.+.12*(np.asarray(la,float)-20))[:,R_]   # a yardstick, the same for every side and flight: the base's ball at its neutral direction
LB=[10,14,18,22,26,30,35,40]; LM=[12,16,20,24,28,32.5,37.5]; EB=[88,95,101,125]; EM=[91.5,98,104]; DB=np.arange(-45,46,10.); DM=DB[:-1]+5
def mlb(y=(2024,2025),lo=10,hi=40,ev=88,den=False):
    d=pd.read_pickle('/root/w/h.pkl'); d=d[d.y.isin(y)&d.la.between(lo,hi)&(d.ev>=ev)&d.dist.notna()&d.p.notna()&(den|(d.home_team!='COL'))].reset_index(drop=True); b=d.groupby([d.la//3,d.p//10,d.R]).aa.transform('mean'); d['has']=d.aa.between(-30,50)&d.ad.abs().lt(60); d['aa']=np.where(d.has,d.aa,b.fillna(9.)); d['sgl']=(d.hit==1); d['ex']=np.where(d.sgl,np.clip(d.far-d.dist,0,200),0.); d['la0']=d.la; d['D']=d.dist-ref(d.ev,d.la0); return d
def aim(d,q=Q0,ab=None,n=6):   # the start that lands at p with no scatter
    s=d.p.values.copy(); 
    for _ in range(n): r,p=read(fly(d.ev,d.la,s,d.aa,q,ex=d.ex,ab=ab),d.out.values,d.sgl.values); s=np.clip(s+.8*np.nan_to_num(d.p.values-p),-75,85)
    return s
CELL=lambda la,ev:np.digitize(la,LB[1:-1])*3+np.digitize(ev,EB[1:-1])
PB=np.r_[-91,np.arange(-45,46,5.),91]
def again(d,q=Q0,M=4,seed=5,ab=None,s=None,own=None,it=8,noise=0.):
    """MLB's own balls flown again with the draws: starts aimed, then weighted so that (by launch, speed and side) as many land in each 5 degrees as in MLB. -> frame with p, D, w"""
    s=aim(d,q,ab) if s is None else s; x=d.loc[d.index.repeat(M)].reset_index(drop=True); g=np.random.default_rng(seed); Z=g.normal(0,1,(len(x),4)); la=x.la0.values+g.uniform(-.5,.5,len(x)); S=np.repeat(s,M)+g.uniform(-2.5,2.5,len(x))
    o=fly(x.ev,la,S,x.aa,q,Z,ex=x.ex,ab=None if ab is None else np.repeat(ab,M)); r,p=read(o,x.out.values,x.sgl.values); p=p+noise*g.normal(0,1,len(p)); yard=np.repeat((d.dist-d.D).values,M); e=pd.DataFrame(dict(p=p,D=r-yard,s=S,R=x.R.values,ev=x.ev.values,la0=x.la0.values,la=la,aa=x.aa.values,turn=o[:,TURN],i=np.repeat(np.arange(len(d)),M)))
    c=CELL(x.la0,x.ev)*2+x.R.values; cd=CELL(d.la0,d.ev)*2+d.R.values; nP=len(PB)-1; T=np.bincount(cd*nP+np.digitize(d.p,PB)-1,minlength=42*nP).reshape(42,nP)+0.; k=c*nP+np.clip(np.digitize(p,PB)-1,0,nP-1); SB=np.digitize(S,PB)-1; ks=c*nP+np.clip(SB,0,nP-1); w=np.full(len(x),1./M)
    for _ in range(it):   # Richardson-Lucy: starts reweighted until landings are MLB's
        H=np.bincount(k,w,minlength=42*nP); f=(T.ravel()/np.maximum(H,1e-9)); up=np.bincount(ks,w*f[k],minlength=42*nP)/np.maximum(np.bincount(ks,w,minlength=42*nP),1e-9); w=w*up[ks]
    H=np.bincount(k,w,minlength=42*nP); e['w']=w*(T.ravel()/np.maximum(H,1e-9)).clip(.2,5)[k]; return e
def wq(v,w,q=(.1,.5,.9)):
    v,w=np.asarray(v,float),np.asarray(w,float); i=np.argsort(v); c=np.cumsum(w[i])-.5*w[i]; return np.interp(np.array(q)*w.sum(),c,v[i])
def table(e,lb=LB,mask=None,q=(.1,.5,.9)):   # [launch band][direction] -> 10th, 50th, 90th, mean, n
    e=e if mask is None else e[mask]; w=e.w.values if 'w' in e else np.ones(len(e)); a=np.digitize(e.la0,lb)-1; a=np.where(e.la0==lb[-1],len(lb)-2,a); b=np.digitize(e.p,DB)-1; O=np.full((len(lb)-1,9,len(q)+2),np.nan)
    for i in range(len(lb)-1):
        for j in range(9):
            k=(a==i)&(b==j); 
            if k.sum()>=25: v=e.D.values[k]; O[i,j]=np.r_[wq(v,w[k],q),np.average(v.clip(-70,70),weights=w[k]),w[k].sum()]
    return O
def ours(*seeds,arm='i',q=None,rng=None):   # our own played balls in fair ground, 10 to 40 degrees, 88 up, flown again past the fence with their own draws. q: another flight, same bats and starts
    W=24; FC='ev la sp pull L aa spinZ cutZ dragZ airZ park hit foul p hr hrh r pd t wall wallh fair half _'.split(); L=[]
    for s in seeds:
        d=pd.DataFrame(np.fromfile('/root/w/rec/%s-%d.fly'%(arm,s),'f4').reshape(-1,W).astype('f8'),columns=FC); w=np.fromfile('/root/w/rec/%s-%d.who'%(arm,s),'f4').reshape(-1,8); n=min(len(d),len(w)); d=d[:n].copy(); d['wx'],d['wy'],d['code']=w[:n,2],w[:n,3],w[:n,4]; d['seed']=s; L.append(d)
    d=pd.concat(L,ignore_index=True); d=d[(d.foul==0)&d.la.between(9.5,40.5)&(d.ev>=88)&~d.park.isin(OUT_)].reset_index(drop=True); d['aa']=d.aa.fillna(9.); d['out']=d.hit==0; d['sgl']=d.hit==1
    o=fly(d.ev,d.la,d.pull,d.aa,Q0 if q is None else q,d[['spinZ','cutZ','dragZ','airZ']].values,AIR[d.park.astype(int)]); d['carry'],d['p']=read(o,d.out.values,np.zeros(len(d),bool)); g=np.hypot(d.wx,d.wy); pick=np.degrees(np.arctan2(d.wx,d.wy))*np.where(d.L>0,1,-1); d['pick']=pick
    d['p']=np.where(d.sgl&np.isfinite(pick)&(q is None),pick,d.p); d['la0']=np.round(d.la); d['R']=d.L==0; d['D']=d.carry-ref(d.ev,d.la0); return d[d.la0.between(10,40)].reset_index(drop=True)
T3=lambda a,k=0,w=5:' '.join('%*s'%(w,'-' if x!=x else '%.*f'%(k,x)) for x in a)
shape=lambda m:m-m[:,4:5]
def off(A,Bm,N,floor=60): k=(N>=floor)&np.isfinite(A)&np.isfinite(Bm); k[:,4]=False; return np.sqrt(((A-Bm)[k]**2).mean()),np.abs((A-Bm)[k]).max()
