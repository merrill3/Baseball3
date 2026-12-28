# 7b2r5n: (1) how much of the halfway wait MLB's runner on first keeps on a single in the air; (2) two out: sooner, and asks more. MLB's reading beside our own plays' (hb10).   python3 -W ignore size.py > out/size.txt
import sys; sys.argv=['x','hb10:/root/w/r88']
from first import *
def nowait(x):   # seconds to spare had he gone as on a ball that clearly drops
    y=x.copy(); y['airm']=-9.; return margin(y)
if __name__=='__main__':
    X=frames(); O=pd.read_pickle('/root/w9/all-hb10.pkl').set_index('id'); LS=(0.,.15,.3,.5,.75,1.); N=10
    for d in X.values(): d['m1']=nowait(d)
    U=X['hb10']; U['sk']=O.sk.reindex(U.id).values; J=[];K=[]; A=lambda d:d[(d.la>=10)&(d.outs<2)]
    P={'MLB 24-25':A(X['MLB 24-25']),'MLB 2026':A(X['MLB 2026']),'ours, all':A(U),'ours, he went at once':A(U)[A(U).sk==2]}
    for w,d in P.items():
        for sel,dd in (('all',d),('may be caught',d[d.ph>.5])):
            for l in LS: x=D2(dd.assign(m=dd.m1+l*(dd.m-dd.m1))); K+=[(w,sel,l,s) for s in [None]+(list(range(N)) if l in(0.,1.) else [])]; J+=[(x,dict(F_,d=0.),.2,s,S0) for s in [None]+(list(range(N)) if l in (0.,1.) else [])]
    T2={k:d[d.outs==2] for k,d in X.items()}
    for w,d in T2.items():
        x=D2(d)
        for h,hold in (('both',F_),('ask',dict(F_,d=0.)),('d.1',dict(F_,d=.1)),('d.2',dict(F_,d=.2)),('d.3',dict(F_,d=.3))): K+=[(w,'2',h,s) for s in [None]+list(range(N))]; J+=[(x,hold,.2,s,S0) for s in [None]+list(range(N))]
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,3)))
    n={k[:2]:j[0] for k,j in zip(K,J)}; e=lambda *k:np.std([R[(*k,s)][0]['a'] for s in range(N)],ddof=1)
    print('IN THE AIR, under two out: the share of the halfway wait he keeps (0: goes as on a ball that clearly drops; 1: the game\'s rule). Points under the best; asks more at 0 and at 1')
    for (w,sel) in dict.fromkeys(k[:2] for k in K if k[1]!='2'):
        L=[R[(w,sel,l,None)][1] for l in LS]; x=n[(w,sel)]; print('  %-24s %-14s [%4d] tries %.1f | '%(w,sel,x.n,100*x.t.mean())+' '.join('%.2f: %.1f'%(l,max(L)-v) for l,v in zip(LS,L))+' | asks %+.2f (%.2f), %+.2f (%.2f)'%(R[(w,sel,0.,None)][0]['a'],e(w,sel,0.),R[(w,sel,1.,None)][0]['a'],e(w,sel,1.)))
    print('\nTWO OUT: clock (+ sooner) and asks, both free; asks and points with the clock held')
    for w in T2: v=R[(w,'2','both',None)]; print('  %-10s [%d] clock %+.2f (%.2f) asks %+.2f (%.2f) | '%(w,n[(w,'2')].n,v[0]['d'],np.std([R[(w,'2','both',s)][0]['d'] for s in range(N)],ddof=1),v[0]['a'],e(w,'2','both'))+' | '.join('%s: asks %+.2f (%.2f) %+.1f'%(h,R[(w,'2',h,None)][0]['a'],e(w,'2',h),R[(w,'2',h,None)][1]-v[1]) for h in ('ask','d.1','d.2','d.3')))
