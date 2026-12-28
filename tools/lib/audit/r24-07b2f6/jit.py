# 7b2f6 (567): the reach gate on ten jitters, twice: as 563 reads it, and without the pitcher's and catcher's balls (whose.py).   python3 -W ignore jit.py NAME .. [YEARS=2026]
import sys; from lib66 import *; import lib43, multiprocessing as mp
W0=np.random.default_rng
def one(j):
    np.random.default_rng=lambda s=None:W0((s or 0)+1000*j); lib43._c=None; A=sav(YR); RA_={(p,e[0]):reach(A,p,e) for p in (5,6,4) for e in MPH}; r=[]
    for n in ARM:
        O=asked(toss(n,YR)); z=[]
        for d in (O,O[O.who>=2]): x=[(c-a).where((k>=50)&(l>=50)) for p in (5,6,4) for e in MPH for (a,k),(c,l) in ((RA_[(p,e[0])],reach(d,p,e)),)]; z+=[sum(int((v.abs()>8).sum()) for v in x),np.nanmean(np.concatenate([np.r_[v.values[1:4],v.values[7:10]] for v in x]))]
        r.append(z)
    return r
if __name__=='__main__':
    with mp.Pool(4) as p: R=np.array(p.map(one,range(1,11),chunksize=1))
    print(YR,'cells past 8 of 66: as 563 reads it; without the pitcher\'s balls (mean, by jitter) | outs too many 10 to 25 ft aside, mean, of 100')
    for i,n in enumerate(ARM): print('%-8s %4.1f; %4.1f (%s) | %+.1f; %+.1f'%(n,R[:,i,0].mean(),R[:,i,2].mean(),' '.join('%d'%v for v in R[:,i,2]),R[:,i,1].mean(),R[:,i,3].mean()))
