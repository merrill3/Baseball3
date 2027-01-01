# 7b2f55: parts 1c and 1d.   python3 -I -W ignore part1cd.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib55 import *
def had(d,mlb):
    d=d[d.man.between(3,6)&~d.caught&d.v.notna()].copy(); d['w']=1.
    if mlb: k=[d.man,d.L,np.where(d.bases==0,0,1),np.digitize(d.ev,[75,95]),d.hit,d.y]; n=d.groupby(k).trk.transform('size'); s=d.groupby(k).trk.transform('sum'); d['w']=n/s.clip(lower=1)
    return d[d.trk]
def fit(m,o,w,d=None,x0=None):   # even point h, width s, top; with d also a cost a 100 ft of throw (about the mean length)
    m=np.asarray(m,float); o=np.asarray(o,float); w=np.asarray(w,float); dd=None if d is None else (np.asarray(d,float)-DM)/100
    def L(p): z=(m-p[0]-(0 if dd is None else p[3]*dd))/np.exp(p[1]); q=np.clip(1/(1+np.exp(-z))/(1+np.exp(-p[2])),1e-6,1-1e-6); return -(w*(o*np.log(q)+(1-o)*np.log(1-q))).sum()/w.sum()
    r=minimize(L,x0 if x0 is not None else [1.1,-1.3,3.]+([0.] if d is not None else []),method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-9,maxiter=3000)); return r.x
DM=115.; RG=np.random.default_rng(55)
def even(d,col,length=False,B=12):   # value, error (larger of resampling and years)
    f=lambda q,x0=None: fit(q[col],~q.hit,q.w,q.d if length else None,x0)
    p=f(d); b=np.array([f(d.iloc[RG.integers(0,len(d),len(d))],p) for _ in range(B)]); y=np.array([f(d[d.y==k],p) for k in np.unique(d.y)]); e=np.maximum(b.std(0,ddof=1),y.std(0,ddof=1)/np.sqrt(len(y))); return p,e
if __name__=='__main__':
    p=Out('part1cd.txt'); M5=had(mlb55(),1); O={a:had(ours55(a),0) for a in ('t16f','k75')}; A=arms(); A=A[A.n>=75]
    for a,o in O.items(): z=o[o.chose==1]; g=z.T0-roll(z.ev,z.la,np.hypot(z.px,z.pz)); p('check, %s: the played seconds to the pick-up less our average ball\'s to the same true place: %s; no such time (it stops short) %.1f of 100; MLB %.1f'%(a,pc(g),100*o.t0.isna().mean(),100*M5.t0.isna().mean()))
    p('1c. seconds to the pick-up by our roll (10 25 50 75 90), all states, on the squares')
    for q in (3,4,5,6):
        for n,a,b in [('all',0,200)]+EB:
            f=lambda d:d[(d.man==q)&(d.ev>=a)&(d.ev<b)]; x=f(M5); p('%-6s %-5s MLB %s | %s'%(NM[q],n,pc(x.t0,x.w),' | '.join('%s %s (played %s)'%(k,pc(f(o).t0),pc(f(o)[f(o).chose==1].T0)) for k,o in O.items())))
    p('1d. nobody on: the seconds left for the hands at which out and safe are even')
    S={'MLB':M5}; S.update(O)
    for k,d in S.items():
        d=d[(d.bases==0)&~d.err&d.man.between(4,6)&d.t0.notna()&d.tb.notna()].copy(); mp={q:np.average(A.mph[A.pos==q],weights=A.n[A.pos==q]) if k=='MLB' else d[(d.man==q)&(d.chose==1)].arm.mean() for q in (4,5,6)}; v=d.man.map(mp); T=d.tb if k=='MLB' else d.tbp; d['m']=T-d.t0-fly(d.d,v); d['m5']=T-d.t0-fly(d.d,v-5)
        if k!='MLB': d['mt']=np.where(d.chose==1,d.tb-d['T0']-d.flt,np.nan); d['sp']=np.where((d.chose==1)&(d.cb==1)&(d.carries==0),d.t1-d['T0']-d.flt,np.nan)
        S[k]=d; p('%s: %d plays, hits %.1f of 100; mph used %s'%(k,len(d),100*np.average(d.hit,weights=d.w),{NM[q]:round(x,1) for q,x in mp.items()}))
    pd.to_pickle(S,W+'s55.pkl')
    cuts=[('all',lambda d:d.ev>0)]+[('ev '+n,(lambda a,b:lambda d:(d.ev>=a)&(d.ev<b))(a,b)) for n,a,b in EB]+[('in front',lambda d:d.front),('to the side',lambda d:~d.front),('sprint<26.5',lambda d:d.v<26.5),('sprint 26.5-28',lambda d:(d.v>=26.5)&(d.v<28)),('sprint 28+',lambda d:d.v>=28),('left',lambda d:d.L==1),('right',lambda d:d.L==0)]
    jobs=[(nm,q,cn) for q,nm in ((0,'three'),(4,'second'),(5,'third'),(6,'short')) for cn,_ in cuts if q==0 or cn[:3] in ('all','ev ','in ','to ')]
    C=dict(cuts)
    def one(j):
        nm,q,cn=j; s='%-6s %-14s'%(nm,cn)
        for k,d in S.items():
            x=d[(d.man==q)&C[cn](d)] if q else d[C[cn](d)]
            if len(x)<150 or x.hit.sum()<25: s+=' | %s few (%d)'%(k,len(x)); continue
            a,e=even(x,'m'); s+=' | %s h %.2f +-%.2f s %.2f top %.2f'%(k,a[0],e[0],np.exp(a[1]),1/(1+np.exp(-a[2])))
            if k=='MLB': s+=' [5 mph less %.2f]'%fit(x.m5,~x.hit,x.w,None,a)[0]
            else: t=x[x.mt.notna()]; s+=' [true clocks %.2f; spent %s]'%(fit(t.mt,~t.hit,t.w)[0],pc(t.sp))
        return s
    def lng(q):
        s='%-6s with a cost a 100 ft of throw (even point at 115 ft):'%('three' if q==0 else NM[q])
        for k,d in S.items(): x=d[d.man==q] if q else d; a,e=even(x,'m',True); s+=' | %s h %.2f +-%.2f, cost %.2f +-%.2f'%(k,a[0],e[0],a[3],e[3])
        return s
    with Pool(4) as P:
        R=P.map(one,jobs,chunksize=1); [p(r,show=('all' in r[:22] or 'three' in r[:6] or 'front' in r[:22] or 'side' in r[:22])) for r in R]; [p(r) for r in P.map(lng,(0,4,5,6),chunksize=1)]
