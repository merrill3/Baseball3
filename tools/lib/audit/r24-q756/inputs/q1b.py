# Q1 sensitivity: drop joined plays whose tracked direction is far from the written one (likely wrong joins); and the errors by game clusters.
import numpy as np,pandas as pd
t=pd.read_pickle('/root/w/v756in/t_mine.pkl'); m=t[t.pos.isin((4,6))&(t.occ>=4)&(t.outs<2)].copy()
ST={4:'third alone',6:'second and third',5:'first and third',7:'loaded'}
print('plays',len(m),'| direction gap over 25 deg',(m.dd.abs()>25).sum(),'| over 15',(m.dd.abs()>15).sum(),'| no written place',m.dd.isna().sum())
rng=np.random.default_rng(3); g=m.game_pk.values; ug=np.unique(g)
for o in ST:
    for u in (0,1):
        x=m[(m.occ==o)&(m.outs==u)]; k=x[~(x.dd.abs()>15)]
        # bootstrap by game
        gi=x.game_pk.values; U=np.unique(gi); idx={q:np.where(gi==q)[0] for q in U}; v=(x.atp=='in').values*1.; bs=[]
        for _ in range(400):
            s=np.concatenate([idx[q] for q in rng.choice(U,len(U))]); bs.append(v[s].mean())
        print('  %-16s %d out %4d | in %5.1f | with the doubtful joins out (%d left) %5.1f | error by games drawn again %.1f | plays a game with one %.2f'%(ST[o],u,len(x),100*v.mean(),len(k),100*(k.atp=='in').mean(),100*np.std(bs),len(x)/len(U)))
