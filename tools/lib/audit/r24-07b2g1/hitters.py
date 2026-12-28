# 7b2g1 part 1.4: what one hitter's bats have in common: true covariance across hitters (split halves) of the bat's direction, climb, tilt, place in front, their pulled low balls, with the pitch taken out.   python3 -W ignore hitters.py "ARM" "SEEDS"
from lib46 import *
F={'MLB 2024-25':real(),'MLB 2026':real((2026,))}
for a in sys.argv[1].split(): F[a]=ours(a,sys.argv[2]); F[a]=F[a][F[a].fair].copy(); F[a]['ad_path']=F[a].ad+1.938*F[a].path/1.3961
for n,d in F.items():
    low=d.la<10; d['pulled']=np.where(low&d.p.notna(),(d.p>15)*100.,np.nan); d['z5']=(d.z//.5).clip(1,8); d['x4']=(d.ins//.4).clip(-4,4)
    V=[c for c in ('ad','ad_path','aa','front','tl','pulled') if c in d]; e=d[['batter','y','R']].copy(); g=d.groupby(['k','z5','x4','R'])
    for c in V: e[c]=d[c]-g[c].transform('mean')
    e['rest']=e.ad-1.3*e.front; V+=['rest']; e['h']=np.random.default_rng(3).integers(0,2,len(e)); q=e.groupby(['batter','y','R','h'])[V].mean().unstack(); N=e.groupby(['batter','y','R']).size(); q=q[(N>=150).reindex(q.index)].dropna(); A=q.xs(0,axis=1,level=1).values; B=q.xs(1,axis=1,level=1).values; K=(A-A.mean(0)).T@(B-B.mean(0))/(len(A)-1); K=(K+K.T)/2; s=np.sqrt(np.maximum(np.diag(K),1e-9)); print(n,len(A),'hitter-seasons | true spread',' '.join('%s %.2f'%z for z in zip(V,s))); print(pd.DataFrame(K/np.outer(s,s),V,V).round(2).to_string())
