# 7b2g1 part 1.6: what is short on our low balls: the spread, or the ties? Our balls in front with MLB's direction (and climb) given by rank, at the same kind, side and launch.   python3 -W ignore rank46.py Q.json
from sim46 import *
m=pd.read_pickle('/root/w/m.pkl'); m=m[(m.y<2026)&(m.la<10)]; m=m.assign(front=m.intercept_ball_minus_batter_pos_y_inches,k=m.pitch_type.map(KM)); m=m[m.ad.notna()&m.aa.notna()&m.k.notna()&m.bat_speed.notna()&m.ev.notna()&(m.ad.abs()<60)&(m.bat_speed>45)].reset_index(drop=True)
x=replay(prep(ours('r2','104 105')),json.load(open(sys.argv[1]))); x=x[x.kept&(x.la<10)].reset_index(drop=True); lo=pd.read_pickle('/root/w/lowc.pkl'); lo=lo[lo.y.isin((2024,2025))&(lo.la<10)]; D6=np.arange(-48,49,6.); H=lambda v,w=None:np.histogram(np.clip(v,-47.99,47.99),D6,weights=w)[0].astype(float); tv=lambda a,b:50*np.abs(a/a.sum()-b/b.sum()).sum()
def rank(a,b,ka,kb):   # b's values at a's ranks, cell by cell
    o=a.copy()
    for k in np.unique(ka): i,j=ka==k,kb==k; o[i]=np.quantile(b[j],(np.argsort(np.argsort(a[i]))+.5)/i.sum()) if j.sum()>50 else a[i]
    return o
K=lambda d,la=True:(d.R*1000+d.k*100+(np.digitize(d.la,[-45,-30,-20,-10,0]) if la else 0)).astype(int).values
def wrong(n,ad,aa,w=None): 
    p=land(ad,x.ins.values,x.la.values,aa,x.ev.values,x.bat_speed.values,x.release_speed.values,x.R.values,lean=x.lean.values); g=np.abs(p)<=45; W=np.ones(len(x)) if w is None else w; print('  %-52s R %.1f L %.1f | R less MLB %s'%(n,*[tv(H(p[g&(x.R==R)],W[g&(x.R==R)]),H(lo[lo.R==R].Q)) for R in (True,False)],T(1000*(H(p[g&x.R],W[g&x.R])/W[g&x.R].sum()-H(lo[lo.R].Q)/lo.R.sum()),'%+4.0f')))
a,c=x.ad.values,x.aa.values; wrong('told',a,c); fx,fm=x.fair.values,m.fair.values; q=rank(a,m.ad.values,K(x,0),K(m,0)); wrong('MLB\'s direction by rank, kind and side',q,c); q=rank(a,m.ad.values,K(x),K(m)); wrong('... and launch',q,c); z=rank(c,m.aa.values,K(x),K(m)); wrong('MLB\'s climb by rank, with launch',a,z); wrong('both',q,z)
h=lambda d:H_(d.R.values*1,d.la.values); W=np.ones(len(x))
for R in (0,1):
    E=[-91,-60,-45,-30,-20,-10,0,10]; i=x.R.values==R; j=m.R.values==R; A=np.histogram(x.la[i],E)[0]/i.sum(); B=np.histogram(m.la[j],E)[0]/j.sum(); W[i]=(B/A)[np.clip(np.digitize(x.la[i],E)-1,0,6)]
wrong('told, weighed to MLB\'s launches',a,c,W); wrong('both, weighed',q,z,W)
