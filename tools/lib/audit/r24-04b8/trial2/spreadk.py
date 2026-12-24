# MLB, each season: the spread of K % and BB % between pitchers of 100 batters or more, chance taken out as rule/arsenal.js and count.js do, with a standard error from redrawn pitchers.   python3 -I spreadk.py AUDIT_DIR MLB.npz
import sys; sys.path[:0] = [sys.argv[1] + '/r24-04b5/reader']; from lib import *
z=np.load(sys.argv[2])
for y in range(2021,2027):
    k=z['gm'].astype('i8')*1000+z['ab']; e=(z['y']==y)&(z['evt']>0)&~z['trunc']&~z['ibb']
    print(y,end=' ')
    for nm,ev in (('K',3),('BB',1)):
        n=np.bincount(z['pid'][e]); w=np.bincount(z['pid'][e],z['evt'][e]==ev,len(n)); m=n>=100; p=w[m]/n[m]; N=n[m]
        s=lambda p,N: 100*max(0,p.var(ddof=1)-(p*(1-p)/N).mean())**.5
        r=np.random.default_rng(1); b=[s(p[i],N[i]) for i in r.integers(0,len(p),(600,len(p)))]
        print(nm,m.sum(),'%.3f se %.3f'%(s(p,N),np.std(b)),end='  ')
    print()
