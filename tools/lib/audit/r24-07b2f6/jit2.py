# 7b2f6c (574): jit.py's gate reading (without the pitcher's balls), and beside it, only to show what turns on it, the same with each ball through charged to whoever came nearest.   python3 -W ignore jit2.py ARM .. [YEARS=2026]
import sys; from lib66 import *; import lib43, multiprocessing as mp
W0=np.random.default_rng
def one(j):
    np.random.default_rng=lambda s=None:W0((s or 0)+1000*j); lib43._c=None; A=sav(YR); RA_={(p,e[0]):reach(A,p,e) for p in (5,6,4) for e in MPH}; r=[]
    for n in ARM:
        T=toss(n,YR); z=[]; g=[]
        for own in (False,True):
            O=asked(T,own=own); O=O[O.who>=2]; x=[(reach(O,p,e),RA_[(p,e[0])]) for p in (5,6,4) for e in MPH]; x=[(c-a).where((k>=50)&(l>=50)).values for (c,l),(a,k) in x]; z.append(sum(int((np.abs(v)>8).sum()) for v in x)); g.append(x)
        r.append((z,g))
    return r
if __name__=='__main__':
    with mp.Pool(4) as p: R=p.map(one,range(1,11),chunksize=1)
    for i,n in enumerate(ARM):
        Z=np.array([r[i][0] for r in R]); print('%s %-7s past 8 of 66: the gate %.1f (%s) | charged to the nearest %.1f (%s)'%(YR,n,Z[:,0].mean(),' '.join(map(str,Z[:,0])),Z[:,1].mean(),' '.join(map(str,Z[:,1]))))
        for w,t in enumerate(('gate','nearest')):
            V=np.nanmean(np.array([r[i][1][w] for r in R]),0)
            if '-v' in sys.argv: [print('   %-8s %s %d up %s'%(t,PN[p],e[0],s4(V[k],'%+4.0f'))) for k,(p,e) in enumerate((p,e) for p in (5,6,4) for e in MPH)]
