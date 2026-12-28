# 7b2g1k job 1: are q12.py's leads the three cells' own, or every cell's?  All four pairs, each kind: direction and place less MLB at 10 50 90 by strikes, by speed thirds and by height thirds.   python3 -W ignore q12b.py m8
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Q=[.1,.5,.9]; q=setup(json.load(open('out/door-%s.json'%sys.argv[1]))); PN=['RvR','RvL','LvL','LvR']; rng=np.random.default_rng(12)
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[d.bat_speed>=50].reset_index(drop=True); d['same']=d.same.astype(bool); write(d); ES=[told(d,run({**q,'seed':s},'qy'+os.path.basename(W))) for s in range(1,5)]; T_=d.c.values>0; pr=((~d.R)*2+(~d.same)*1).values; OA=[np.where(e.c>0,e.ad,np.nan) for e in ES]; OF=[np.where(e.c>0,e.front,np.nan) for e in ES]; MA=np.where(T_,d.ad,np.nan); MF=np.where(T_,d.front,np.nan)
    f=lambda j,A,O:np.mean([np.nanquantile(o[j],Q) for o in O],0)-np.nanquantile(A[j],Q)
    def er(j,n=40):
        V=0
        for key in ('pitcher','batter'): c=pd.factorize(d[key].values[j])[0]; G=np.split(j[np.argsort(c,kind='stable')],np.cumsum(np.bincount(c))[:-1]); V=V+np.var([f(np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))]),MA,OA) for _ in range(n)],0)
        return np.sqrt(V)
    print('##',Y,'direction less MLB 10 50 90 (error by people) / place less MLB 10 50 90')
    for k in range(6):
        for p in range(4):
            J=np.flatnonzero((d.k==k).values&(pr==p)); v=pd.qcut(d.v.values[J],3,labels=False); z=pd.qcut(d.z.values[J],3,labels=False)
            for lab,m in [('%d strikes'%s,d.strikes.values[J]==s) for s in range(3)]+[('speed %s'%n,v==i) for i,n in enumerate(('slow','mid','fast'))]+[('height %s'%n,z==i) for i,n in enumerate(('low','mid','high'))]:
                j=J[m]
                if T_[j].sum()<300: continue
                print('  %-9s %s %-11s n %5d  %s (%s) / %s'%(KD[k],PN[p],lab,T_[j].sum(),T(f(j,MA,OA),'%+5.1f'),T(er(j),'%.1f'),T(f(j,MF,OF),'%+5.1f')))
