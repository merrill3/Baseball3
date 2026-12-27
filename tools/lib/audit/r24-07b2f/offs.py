# 7b2f, 1.3 (B, C): outs of 100 by how far the ball's line passes from where the infielder stood (feet, + toward first base) and its speed; both on Savant's 15 ft grid.   python3 -W ignore offs.py NAME [T: directions put right]
from lib import *; n=sys.argv[1]; L=mlb() if len(sys.argv)<3 else pd.read_pickle('/root/w/lowT.pkl'); L['y']=L.y; o=ours(n,L); o['y']=L.y.values[o.i.astype(int)]; A,O=plays(),plays(o); F=np.arange(-35,36,5.); s=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v)
print(n,'| feet from',F[:-1].astype(int)); g=lambda d:(100*d.out.astype(float)).groupby(pd.cut(d.feet,F,labels=False)).mean().reindex(range(14)); c=lambda d:100*d.groupby(pd.cut(d.feet,F,labels=False)).size().reindex(range(14))/len(d)
for P,t in (((3,4,5,6),'all four'),((5,),'third baseman'),((6,),'shortstop'),((4,),'second baseman'),((3,),'first baseman')):
    for lo,hi in ((60,80),(80,90),(90,98),(98,125)):
        a,b=[d[d.pos.isin(P)&(d.ev>=lo)&(d.ev<hi)] for d in (A,O)]; print('%-14s %3d-%3d outs MLB %s (all %.0f)\n%-22s    ours %s (all %.0f)'%(t,lo,hi,s(g(a)),100*a.out.mean(),'',s(g(b)),100*b.out.mean()))
        if lo==90: print('%-22s share MLB %s\n%-22s      ours %s'%('',s(c(a)),'',s(c(b))))
