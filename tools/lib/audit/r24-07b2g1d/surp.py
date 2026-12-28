# 7b2g1d part 1, hardest check: the architect's thirds (seldom/mid/often by the pitcher's share) for each kind, first as 547f has them, then with the rise held, then inside one pitcher (his own kinds in counts where he throws them more or less).   python3 -W ignore surp.py [2026]
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): src=open('rise.py').read().split("T0,M0=")[0]; exec(src)
T0=D[D.c>0]
def lo(d,more):
    d=d[d.groupby('id').v.transform('size')>=20].copy(); g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda X:X-np.column_stack([np.bincount(g,X[:,j])/n for j in range(X.shape[1])])[g]
    X=np.column_stack([base(d)]+([S(d.rise.values,10)] if more else [])); Y1=dm(d.ad.values.astype(float)[:,None])[:,0]; Xd=dm(X); d['e']=Y1-Xd@np.linalg.lstsq(Xd,Y1,rcond=None)[0]; return d
print('##',Y)
for lab,m in (('place, side, height held',False),('... and the rise',True)):
    t=lo(T0,m); print(lab)
    for k in range(6):
        x=t[t.k==k].copy(); x['q']=pd.qcut(x.shc,3,labels=False); a=x.groupby('q').e.mean(); r=x.groupby('q').rise.mean(); z=x.groupby('q').v.mean()
        w=x[x.groupby('pitcher').v.transform('size')>=40]; u=w.sur.astype(float)-w.groupby('pitcher').sur.transform('mean'); y=w.e-w.groupby('pitcher').e.transform('mean'); b=(u*y).sum()/(u*u).sum(); s=(y.var()/(u*u).sum())**.5
        two=x[x.strikes==2].e.mean()-x[x.strikes<2].e.mean()
        print('   %-10s seldom %+.2f mid %+.2f often %+.2f (rise %s in, %s mph) | inside one pitcher, a unit of surprise %+.2f (%.2f) | two strikes less fewer %+.2f'%(KD[k],*a,T(r.values,'%.1f'),T(z.values,'%.1f'),b,s,two))
