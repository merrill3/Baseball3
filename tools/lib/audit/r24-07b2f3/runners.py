# 7b2f3 (559): the runners behind a low single, and the batter, on Savant's plays: of 100 that go, MLB > ours, with the level on the throw or without.   python3 -W ignore runners.py
import sys,os; sys.argv=['x']; HD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HD+'/../r24-07b2f2-turn'); from lib48 import *
for k in ('b2','s13','s2h'):
    for n,L in (('g2',0.),('fin',0.),('fin',.24)):
        d=side('sx-'+n,k,lambda d:d); o='%-4s %-4s level %.2f '%(k,n,L)
        for t,lo in (('low',1),('14 up',0)):
            q=d[(d.low==lo)&(d.y.isin([2024,2025]))]; m=clock(q,k,(30.,120.,L,.5+L)); g=np.isfinite(m); z=late(q[g],k,m[g],q.tr.values[g]); o+=' | %s: %2.0f > %2.0f, ours too soon by %+.2f (%.2f) s, %d'%(t,z[3],z[2],z[0],z[1],z[4])
        print(o)
