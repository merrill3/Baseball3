# 7b2g1d parts 2 and 3: how far apart hitters' own directions are, by side (place, side, height, rise and kind held); what is left between the 24 cells of MLB with the rise in steps; and the survivors: the between-cell test on every swing (missed too) against touched only.   python3 -W ignore left.py [2026]
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): src=open('rise.py').read().split("T0,M0=")[0]; exec(src)
print('##',Y)
def cells(d,rise):
    d=d[d.groupby('id').v.transform('size')>=20]; g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda A:A-np.column_stack([np.bincount(g,A[:,j])/n for j in range(A.shape[1])])[g]; cl=(d.k*4+d.pr).values.astype(int); K=np.column_stack([(cl==j)*1. for j in range(1,24)]); X=dm(np.column_stack([base(d)]+([S(d.rise.values,10)] if rise else [])+[K])); y=dm(d.ad.values.astype(float)[:,None])[:,0]; b=np.linalg.lstsq(X,y,rcond=None)[0]; c=np.r_[0,b[-23:]]; w=np.bincount(cl,minlength=24); s=(np.arange(24)%4)//2
    for h in (0,1): m=s==h; c[m]-=(c[m]*w[m]).sum()/w[m].sum()
    return c.reshape(6,4),np.sqrt((c**2*w).sum()/w.sum())
for l,d in (('touched',D[D.c>0]),('every swing',D)):
    for r in (False,True): c,s=cells(d,r); print('  %-12s %-9s cells apart %.2f | '%(l,'rise held' if r else 'no rise',s),' | '.join('%s %s'%(KD[k][:6],T(c[k],'%+.1f')) for k in range(6)))
d=D[D.c>0].copy(); d['side']=np.where(d.R,'right','left')
for s in ('right','left'):
    x=d[(d.side==s)&(d.groupby('id').v.transform('size')>=80)].copy(); X=np.column_stack([np.ones(len(x)),base(x),S(x.rise.values,10),*[(x.k==j)*1. for j in range(1,6)],(x.pr%2)]); y=x.ad.values.astype(float); x['e']=y-X@np.linalg.lstsq(X,y,rcond=None)[0]; x['h']=np.random.default_rng(1).integers(0,2,len(x)); t=x.pivot_table(index='id',columns='h',values='e',aggfunc='mean').dropna(); print('  hitters bat %-5s: %d, own direction apart %.2f degrees (halves crossed), own middle 10 25 50 75 90: %s'%(s,len(t),np.sqrt(np.cov(t[0],t[1])[0,1]),T(q5(t.mean(axis=1).values),'%+.1f')))
