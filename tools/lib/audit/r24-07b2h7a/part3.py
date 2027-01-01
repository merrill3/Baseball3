# part 3: one refit on even games of 2024 and 2026, feet and seconds by side and by launch; read on odd games and by year.   python -W ignore part3.py NAME [pow] [hold=m,at..] [free=m,bdrag..]  -> out/fit-NAME.json
from lib7a import *
P1,W=pd.read_pickle(TMP+'/p1.pkl'); nm=sys.argv[1]; POW='pow' in sys.argv; opt=dict(a.split('=') for a in sys.argv if '=' in a)
T0=dict(m=1.472,bdrag=.571,at=10.51,k=.6417,by=0.,c=0.,drag=1.,lift=1.,powD=.125); LIM=dict(m=(.3,2.2),bdrag=(.2,1.2),at=(-15,25),k=(.2,1.2),by=(-.6,.6),c=(-12,12),drag=(.88,1.12),lift=(.75,1.25),powD=(.125,.45)); ST=dict(m=.1,bdrag=.05,at=2.,k=.05,by=.05,c=1.,drag=.01,lift=.04,powD=.05)
NOT=opt.get('hold','').split(','); free=opt['free'].split(',') if 'free' in opt else [n for n in T0 if (n!='powD' or POW) and n!='tw' and n not in NOT]
kn=lambda q:dict(m=q['m'],bdrag=q['bdrag'],at=q['at'],k=q['k'],by=q['by'],u0=10.89-q['c'],drag=q['drag'],lift=q['lift'],powD=q['powD'],tw=q.get('tw',1.))
eD=((D.y!=2025)&(D.game_pk%2==0)).values; eS=((S.y!=2025)&(S.game_pk%2==0)).values
L5=cut(D.la0,(15,25,30,35,40,61)); E6=cut(D.ev0,(64,76,84,90,95,100,114)); dS3=cut(S.la0,(25,30,35,50)); dD3=cut(D.la0,(25,30,35,50))
CT=np.array([[np.mean([np.average(w.z[q].fillna(0),weights=w.pk[q]+1e-9) for w in W]) for j in range(6)] for i in range(3) for q0 in [dD3==i] for q in [None]] if False else [[np.mean([np.average(w.z[(dD3==i)&(D.d==j)].fillna(0),weights=w.pk[(dD3==i)&(D.d==j)]+1e-9) for w in W]) for j in range(6)] for i in range(3)])
def cells(u,v,kD,kS,lo=60):   # by side and launch, feet and seconds (less the made world's); by launch and speed
    e=pd.Series(np.clip(u.r.values-D.dist.values,-90,90)); z=like(v.t,v.r).clip(-1,1); f=lambda x,q:x[q].mean() if q.sum()>=lo else np.nan
    return np.array([[f(e,kD&(L5==i)&(D.d==j)) for j in range(6)] for i in range(5)]),np.array([[f(z,kS&S.has&(dS3==i)&(S.d==j))-CT[i,j] for j in range(6)] for i in range(3)]),np.array([[f(e,kD&(L5==i)&(E6==j)) for j in range(6)] for i in range(5)])
def rows(u,v):
    a,b,c=cells(u,v,eD,eS); return np.nan_to_num(np.r_[feet(u,eD)/3,secs(v,eS)/.05,five(u,eD)/1.5,hang(v,eS)/.05,a.ravel()/3,b.ravel()/.1,c.ravel()/3])
DF,SF=wD[eD],wS[eS]
def run(q):   # only the fitted half is flown
    k=kn(q); u=f7(DF,**k).reindex(D.index); v=f7(SF,**k).reindex(S.index); return rows(u,v)
T0['tw']=float(opt.get('tw',1)); x=dict(T0); r=run(x); R0=r; rng=np.array([LIM[n][1]-LIM[n][0] for n in free]); cost=lambda r,x:(r**2).sum()+sum((.5*(x[n]-T0[n])/g)**2 for n,g in zip(free,rng)); AU=f7(DF,**kn(dict(T0,k=1.2))); print('aim off at k 1.2, largest, degrees %.3f'%np.nanmax(abs(AU.dir-DF.p))); print('rows',len(r),'today: rms %.2f'%np.sqrt((r**2).mean()),flush=True); lam=1.
for it in range(6):
    J=np.column_stack([(run(dict(x,**{n:x[n]+ST[n]}))-r)/ST[n] for n in free]); ok=False
    for tr in range(4):
        st=np.linalg.lstsq(np.r_[J,np.diag(.5/rng),np.diag(lam*1./rng)],np.r_[-r,-np.array([.5*(x[n]-T0[n])/g for n,g in zip(free,rng)]),np.zeros(len(free))],rcond=None)[0]; st=np.clip(st,-.25*rng,.25*rng); y=dict(x,**{n:float(np.clip(x[n]+s,*LIM[n])) for n,s in zip(free,st)}); q=run(y)
        if cost(q,y)<cost(r,x)-.02: gain=cost(r,x)-cost(q,y); x,r,ok=y,q,True; lam/=3; break
        lam*=5
    print(it,{n:round(x[n],3) for n in free},'rms %.3f'%np.sqrt((r**2).mean()),flush=True)
    if not ok or gain<.3: break
C=np.linalg.inv(J.T@J+np.diag((.5/rng)**2)); s=np.sqrt(np.diag(C)); R=C/np.outer(s,s); pr=sorted([(abs(R[i,j]),free[i],free[j],R[i,j]) for i in range(len(free)) for j in range(i)],reverse=True)
print('at an edge:',[n for n in free if min(x[n]-LIM[n][0],LIM[n][1]-x[n])<.02*(LIM[n][1]-LIM[n][0])],'| pairs that trade:',[(a,b,round(float(v),2)) for _,a,b,v in pr[:6]],'| center of the fall',round(x['c']/x['by'],1) if abs(x['by'])>.01 else '-'); json.dump(dict(x=x,rms=float(np.sqrt((r**2).mean()))),open(OUT7+'fit-%s.json'%nm,'w'))
