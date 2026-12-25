# Which parts of direction each MLB hitter carries as an own habit: every hitter's own size of each part on two halves of the balls (odd and even days), the true spread and how far the halves agree.   SCR=.. python3 own15.py [YEARS]
from lib15 import *
D=parts(mlb([int(y) for y in (sys.argv[1] if len(sys.argv)>1 else '2024,2025,2026').split(',')])); print(list(D.columns)); D=D[D.pull.abs()<=45]
who=[c for c in ('batter','bid','b') if c in D][0]; day=[c for c in ('game_date','day','game_pk','g') if c in D]; D['half']=(D[day[0]].rank(method='dense').astype(int)%2 if day else np.arange(len(D))%2)
def run(name,P):
    Q=D.dropna(subset=P); x=np.c_[np.ones(len(Q)),(Q[P]-Q[P].mean()).values]; b=np.linalg.lstsq(x,Q.pull.values,rcond=None)[0]; r=Q.pull.values-x@b; ids,w=np.unique(Q[who].values,return_inverse=True); n=len(ids); h=Q.half.values
    est=np.full((2,n,x.shape[1]),np.nan); L=np.diag([0]+[1e-6]*len(P))
    for k in (0,1):
        for i in range(n):
            m=IX[k][i] if False else None
    o=np.lexsort((h,w)); xs,rs,ks=x[o],r[o],w[o]*2+h[o]; cut=np.searchsorted(ks,np.arange(2*n+1)); cnt=np.diff(cut).reshape(n,2)
    for i in np.where(cnt.min(1)>=150)[0]:
        for k in (0,1): s=slice(cut[2*i+k],cut[2*i+k+1]); est[k,i]=np.linalg.lstsq(xs[s],rs[s],rcond=None)[0]
    ok=~np.isnan(est[:,:,0]).any(0); wt=cnt[ok].sum(1); print(f'{name}: {ok.sum()} hitters of 300 balls or more; the league\'s size, hitters\' true spread (one SD), halves agree (r), the spread in degrees of direction one SD of that part makes')
    for j,p in enumerate(['centre']+P):
        a,c=est[0,ok,j],est[1,ok,j]; cv=np.cov(a,c,aweights=wt); t=max(0,cv[0,1])**.5; print('  %-14s %+7.2f   %6.2f   r %+.2f   %5.2f'%(p,b[j],t,cv[0,1]/(cv[0,0]*cv[1,1])**.5,t*(Q[p].std() if j else 1)))
D['ev10']=(D.ev-88)/10
run('launch, exit speed, place, pitch speed',['la','ev10','inn','v']); run('with depth',['depth','la','ev10','inn'])
