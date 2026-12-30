# 7b2u17: e4h less e4 split by the pitcher's hand (nothing of the hand acts on a try off a right-hander), all tries; season by season, its own error.   python3 -W ignore split684.py > out/split.txt
import lib684; from lib684 import *; import lib674 as Q
S=list(range(675,683)); T={a:Q.oursT(a,S) for a in ('e4','e4h')}
for n,f in (('feet to go',lambda z:z.d.mean()),('gain',lambda z:z.gain.mean()),('caught',lambda z:100*z.out.mean())):
    for h,q in (('all',lambda t:t.d>-99),('right',lambda t:t.left!=1),('left',lambda t:t.left==1)):
        v=[np.array([f(g) for _,g in t[q(t)].groupby('y')]) for t in T.values()]; e=[x.std(ddof=1)/8**.5 for x in v]
        print('  %-11s %-6s e4 %.3f (%.3f) e4h %.3f (%.3f) less %+.3f (%.3f)'%(n,h,v[0].mean(),e[0],v[1].mean(),e[1],v[1].mean()-v[0].mean(),(e[0]**2+e[1]**2)**.5))
print('  share of tries off left-handers: %.3f %.3f'%tuple((t.left==1).mean() for t in T.values()))
