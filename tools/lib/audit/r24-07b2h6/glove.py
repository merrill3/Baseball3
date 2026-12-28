# 7b2h6 (602), 1b: is a caught ball's distance read at the glove or at the ground? Liners and low flies, no flight in it: outfielders stand at three spots, while carry changes smoothly with direction. So the chance of a catch by direction (from the cell's other balls) says what a catch does to the number.
# Control: the same balls flown through our flight, caught where MLB's were as often, read at the ground, at 5 ft up, at 2.5 ft. Drops that fall in front or behind are picked by carry; the cell's chance is not.   python3 -W ignore glove.py
from lib6 import *
from sklearn.ensemble import HistGradientBoostingRegressor as G
d=mlb(80,(10,40),col=False); d=d[(d.hr==0)&~d.offwall].reset_index(drop=True); o=fly(draws(d,12),'glove',parks=1); ok=o.r.notna(); d,o=d[ok].reset_index(drop=True),o[ok].reset_index(drop=True)
def run(d,y,c,parts=5):
    X=np.c_[d.ev,d.la0,d.aa]; q=d.p/45; S=np.c_[np.ones(len(d)),q,q**2,q**3,d.L,d.L*q,d.L*q**2,d.L*q**3]; g=np.random.default_rng(7).integers(0,parts,len(d)); e=np.zeros(len(d))   # expected distance: the ball, then direction by a smooth cubic for each hand
    for k in range(parts): a=g!=k; m=G(max_iter=200,learning_rate=.07,min_samples_leaf=60).fit(X[a],y[a]); r=y[a]-m.predict(X[a]); b=np.linalg.lstsq(S[a],r,rcond=None)[0]; e[~a]=m.predict(X[~a])+S[~a]@b
    r=np.clip(y-e,-70,70); cell=pd.Series((d.f//4).astype(int).astype(str)+'_'+pd.Series((e//12).astype(int)).astype(str)+d.R.astype(str)); s=pd.Series(c*1.).groupby(cell.values); n=s.transform('size'); z=np.full(len(d),np.nan)
    for k in range(parts): a=g!=k; mm=pd.Series(c[a]*1.).groupby(cell[a].values).agg(['mean','size']); w=cell[~a].map(mm['mean'].where(mm['size']>=15)); z[~a]=w.values
    R={}
    for l,u in ((10,13),(14,17),(18,21),(22,25),(26,30),(31,36)):
        m=d.la0.between(l,u).values&np.isfinite(z)&(e>220)&(e<350); W=np.c_[pd.get_dummies((pd.Series(e[m])//8).astype(int),dtype=float).values,np.c_[S[m][:,1:]],S[m][:,1:4]*((e[m]-290)/50)[:,None],S[m][:,5:]*((e[m]-290)/50)[:,None]]; P=lambda v:v-W@np.linalg.lstsq(W,v,rcond=None)[0]; Y,E,Z=P(r[m]),P(c[m]*1.),P(z[m]); b=(Z@Y)/(Z@E); R[l]=(b,np.sqrt(((Z*(Y-b*E))**2).sum())/abs(Z@E),m.sum(),c[m].mean())
    return R
rng=np.random.default_rng(3); cell=pd.Series((d.f//4).astype(int).astype(str)+'_'+(o.r//12).astype(int).astype(str)); mc=(d.f//4).astype(int).astype(str)+'_'+(d.dist//12).astype(int).astype(str); pc=cell.map(d.out.groupby(mc).mean()).fillna(.5).values; c=rng.random(len(d))<pc; mid=(o.r+o.r5)/2
print('feet a catch takes off the distance (error), launch 10-13, 14-17, 18-21, 22-25, 26-30, 31-36'); print('  put in at 5 ft  ',T([(o.r5-o.r)[c&d.la0.between(l,u)&o.r.between(220,350)].mean() for l,u in ((10,13),(14,17),(18,21),(22,25),(26,30),(31,36))]))
for n,y,k in (('own, at the ground',o.r.values,c),('own, caught at 2.5 ft',np.where(c,mid,o.r),c),('own, caught at 5 ft',np.where(c,o.r5,o.r),c),('MLB',d.dist.values,d.out.values)):
    R=run(d,y,k); print('  %-22s'%n,' '.join('%+6.1f (%.1f)'%v[:2] for v in R.values()))
for y in ((2024,2025),(2026,)): m=d.y.isin(y); q=d[m].reset_index(drop=True); print('  MLB %-18s'%(y,),' '.join('%+6.1f (%.1f)'%v[:2] for v in run(q,q.dist.values,q.out.values).values()))
