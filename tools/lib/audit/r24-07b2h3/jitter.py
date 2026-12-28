# 7b2h3 (563): the reach gate's count (6 of 66 may be past 8) with Savant's 15 ft cells spread by ten other random draws, MLB and ours alike: how much of a pass or a miss is that luck.   python3 -W ignore jitter.py NAME .. [YEARS=2026]
from judge import *
import lib43
W0=np.random.default_rng
def one(j):
    np.random.default_rng=lambda s=None:W0((s or 0)+1000*j); lib43._c=None; A=sav(Y); r=[]   # charge() keeps a table made with the first jitter it saw: made new for each (565)
    for n in N: O=asked(ours(n)); r.append(sum(int(((c-a)[(k>=50)&(l>=50)].abs()>8).sum()) for p in (5,6,4) for e in MPH for (a,k),(c,l) in ((reach(A,p,e),reach(O,p,e)),)))
    return r
if __name__=='__main__':
    with mp.Pool(4) as p: R=np.array(p.map(one,range(1,11),chunksize=1))
    print(Y); [print('%-7s mean %.1f; by jitter %s; passes %d of 10'%(n,R[:,i].mean(),' '.join(map(str,R[:,i])),(R[:,i]<=6).sum())) for i,n in enumerate(N)]
