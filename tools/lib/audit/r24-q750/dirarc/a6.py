import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); o=o[~o.high].reset_index(drop=True); o['lar']=np.round(o.la)
E_=np.arange(-20,31,5)
def steps(ad,f): s=np.digitize(ad,E_); return np.array([100*f[s==i].mean() if (s==i).any() else np.nan for i in range(12)])
for bx,lo,hi,a,b in (('95 up, 25 up',95,999,25,91),('85 to 95, 10 to 25',85,95,10,25)):
    q=m[m.ad.notna()&(m.ev>=lo)&(m.ev<hi)&(m.la>=a)&(m.la<b)]; mf=steps(q.ad.values,(~q.fair).values); mw=np.bincount(np.digitize(q.ad,E_),minlength=12)/len(q)
    g=o[(o.ev>=lo)&(o.ev<hi)&(o.lar>=a)&(o.lar<b)&(o.route>=3)]; fo=g.route.isin([3,4,5]).values; r=np.random.default_rng(5); print('\n===',bx,'| MLB',T(mf)); best=None
    for sh in (0,-1,-2,-3,-4,-5):
        for sd in (0,2,3,4):
            D=np.array([steps(g.ad.values+sh+r.normal(0,sd,len(g)),fo) for _ in range(10 if sd else 1)]).mean(0); w=(np.abs(D-mf)*mw).sum()
            if sd in (0,3) : print(' relabel our bat direction %+d, noise %d:'%(sh,sd),T(D),'| wtd |gap| %.2f, whole %.1f'%(w,(D*mw).sum()))
            if best is None or w<best[0]: best=(w,sh,sd)
    print(' least weighted gap %.2f at relabel %+d, noise SD %d'%best)
