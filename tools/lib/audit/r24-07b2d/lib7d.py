# 7b2d's shared parts: the game's flight in numba (air only, to the ground or over the fence), MLB's fair balls, ours with all their flight needs (rec.js).   from lib7d import *
import numpy as np,pandas as pd,json,os,sys,glob; from numba import njit,prange
W=24; FC='ev la sp pull L aa spinZ cutZ dragZ airZ park hit foul p hr hrh r pd t wall wallh fair half _'.split(); PK=json.load(open('/root/w/parks.json')); FE=np.array(PK['fence']); WA=np.array(PK['wall']); EL=np.array(PK['elev'],float); MTL=PK['id'].index('MTL'); FE=np.vstack([FE,FE[:1]]); WA=np.vstack([WA,WA[:1]])   # park 30: neutral air, for distances only
B=PK['ball']; AIR=np.exp(-B['air']['k']*(EL-B['air']['ref'])/B['air']['height']); AIR=np.r_[AIR,1.]
# the flight's numbers: today's. slice, hook: extra drag and lost lift a unit of side spin toward the other field and the pull side (0: none)
Q0=dict(drag=B['drag'],lift=B['lift'],**{k:PK['bend'][k] for k in('W','u0','at','k','a','sat','m')},bdrag=PK['bend']['drag'],sd=PK['bend']['sd'],dragSd=B['dragSd'],airSd=B['airSd'],h0=3.,pw=.125,sl=0.,hk=0.,df=0.,ap=0.,cv=0.,ls=0.,dl=0.); QK=list(Q0)
vec=lambda q:np.array([float(q[k]) for k in QK])
@njit(parallel=True,cache=True,fastmath=False)
def _fly(ev,la,ps,aa,Z,air,fe,wa,far,Q):
    n=len(ev); O=np.full((n,8),np.nan); drag0,lift0,WW,u0,at,k,a,sat,m,bdrag,sd,dsd,asd,h0,pw,sl,hk,df,ap,cv,ls,dl=Q; dt=.02
    for i in prange(n):
        v=ev[i]*5280/3600; l=la[i]*np.pi/180; psi=ps[i]*np.pi/180; A=air[i]*(1+asd*Z[i,3]); z_=min(1.,max(-1.,ps[i]/20)); back=la[i]-u0-(a+ap*z_)*(aa[i]-9)+cv*z_+sd*Z[i,0]; cut=k*(ps[i]-at+sd*Z[i,1])
        S2=back*back+cut*cut; g=np.sqrt(S2+WW*WW); lev=1/np.sqrt(1+sat*sat*back*back/900) if back>0 else 1.; rough=np.sqrt(back*back+m*m*cut*cut); s_=max(0.,-cut)/g; h_=max(0.,cut)/g
        L=(lift0*A*lev*back/g*(1-sl*s_-hk*h_)*max(0.,1+ls*Z[i,0])*(1+dl*dsd*Z[i,2])) if la[i]>0 else 0.; C=lift0*A*cut/g; D=drag0*A*(1+bdrag*rough/g+df*s_)*(1+dsd*Z[i,2])
        vr=v*np.cos(l); vh=v*np.sin(l); x=0.;y=0.;h=h0;t=0.;pr=0.;ph=0.;first=True;hr=False;wall=False; h5=h0; r5=0.
        while t<12:
            s=np.sqrt(vr*vr+vh*vh); slow=(140/max(s,20.))**pw; up=L*slow; pull=D*slow; ar=-pull*s*vr-up*s*vh; ah=-pull*s*vh+up*s*vr-32.174; vr0=vr;vh0=vh
            if first: pr=ar;ph=ah;first=False
            vr+=(1.5*ar-.5*pr)*dt; vh+=(1.5*ah-.5*ph)*dt; pr=ar;ph=ah; psi+=C*slow*s*dt; mr=(vr0+vr)/2; mh=(vh0+vh)/2; x+=mr*np.sin(psi)*dt; y+=mr*np.cos(psi)*dt; h1=h+mh*dt; t+=dt; r=np.sqrt(x*x+y*y)
            if mh<0 and h>5. and h1<=5.: O[i,3]=r; O[i,4]=t; O[i,7]=np.arctan2(x,y)*180/np.pi
            h=h1
            if not far and not hr and not wall and r>290 and y>0 and abs(x)<=y+.17:
                dg=np.arctan2(x,y)*180/np.pi; j=min(360.,max(0.,(dg*1.+45)*4)); j0=int(j); j1=min(360,j0+1); f=fe[i,j0]*(1-j+j0)+fe[i,j1]*(j-j0)
                if r>=f:
                    w=wa[i,j0]*(1-j+j0)+wa[i,j1]*(j-j0); O[i,5]=h; O[i,6]=dg
                    if h>w: hr=True
                    else: wall=True
            if h<=0: O[i,0]=r; O[i,1]=np.arctan2(x,y)*180/np.pi; O[i,2]=t; break
        O[i,3]=O[i,3] if O[i,3]==O[i,3] else O[i,0]; O[i,5]=O[i,5] if hr else (-1. if wall else -2.)
    return O
OC_='r dir t r5 t5 clear fdir dir5'.split()
def fly(d,q=Q0,park=None,Z=None,far=False,fence=None):   # directions toward the pull side; the park's table is mirrored for left-handers. clear: height over the ground at the fence for a homer, -1 the wall, -2 short of it. The ball flies on past the fence to its landing
    n=len(d); pk=(np.full(n,30) if far and park is None else d.park.values if park is None else park).astype(int); L=d.L.values>0; fe=(FE if fence is None else fence)[pk].copy(); wa=WA[pk].copy(); r=~L; fe[r]=fe[r][:,::-1]; wa[r]=wa[r][:,::-1]
    Z=(d[['spinZ','cutZ','dragZ','airZ']].values.astype(float) if 'spinZ' in d else np.zeros((n,4))) if Z is None else Z; f=lambda k:d[k].values.astype(float)
    return pd.DataFrame(_fly(f('ev'),f('la'),f('s0'),f('aa'),Z,AIR[pk],fe,wa,far,vec(q)),columns=OC_)
def aim(d,q=Q0,where='dir5',**k):   # the direction off the bat that brings each ball to where it was fielded, p
    d=d.copy(); d['s0']=d.p-0.; 
    for _ in range(5): o=fly(d,q,far=True,**k); e=(d.p.values-o[where].fillna(o['dir']).values); d['s0']=d.s0+.8*np.nan_to_num(e)
    return d
def ours(*F): d=pd.concat([pd.DataFrame(np.fromfile(f,'f4').reshape(-1,W).astype('f8'),columns=FC).assign(seed=f) for f in F],ignore_index=True); d['s0']=d.pull; return d
def mlb(y=(2024,2025),seed=9,la=(12,62),ev=80):   # MLB's fair balls, launch spread over its degree; aa where missing: the mean of like balls'
    d=pd.read_pickle('/root/w/m.pkl'); d=d[d.fair&d.la.notna()&d.ev.notna()&d.p.notna()&d.y.isin(y)]; N=d.groupby('y').size(); r=np.random.default_rng(seed); d=d[d.la.between(*la)&(d.ev>=ev)].copy(); d['la0']=d.la; d['la']=d.la+r.uniform(-.5,.5,len(d)); d['ev']=d.ev+r.uniform(-.05,.05,len(d)); d['L']=(~d.R)*1.; d['hr']=(d.events=='home_run')*1.
    b=d.groupby([d.la0//3,d.p//10]).aa.transform('mean'); d['aa']=d.aa.fillna(b).fillna(9.).clip(-30,50); d['dist']=d.hit_distance_sc; d['out']=(~d.events.isin(['single','double','triple','home_run','field_error']))*1.; d.attrs['N']=len; return d.reset_index(drop=True),int(N.sum())
def draws(n,seed=3): return np.random.default_rng(seed).normal(0,1,(n,4))
PARKS=[i for i in range(30) if i!=MTL]
def parks(n,seed=4): return np.random.default_rng(seed).choice(PARKS,n)
D6=[-60,-30,-15,0,15,30,60]; LA6=[15,20,25,30,35,40,50]
