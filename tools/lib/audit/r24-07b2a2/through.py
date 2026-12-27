# 7b2a2: low balls that reach the outfield, by direction: how many of 1,000 low balls get through in each step of 6 degrees, and of 100 going there.   python3 through.py "SEEDS" ARM ..
# A ball that gets through is where it is written; one that doesn't is on the 15 ft grid. Both sides the same way.
from lib72 import *
m,m6=mlb(),mlb((2026,)); L=[('MLB',m),('MLB 26',m6)]+[(a,ours(*['/root/w/r2/%s-%s'%(a,s) for s in sys.argv[1].split()])) for a in sys.argv[2:]]
for R in (True,False):
    print('%s-handed, left field line to right: steps from %s'%('right' if R else 'left',T(D6[:-1]))); b=None
    for n,d in L:
        d=S(d,R); o=d[d.pos>=7]; t=1000*H(o.q)/len(d); z=100*H(o.q)/H(d.q); b=(t,z) if n=='MLB' else b
        print('  %-7s through, of 1,000 %s | all %3.0f | wrong place among them %.1f\n          of 100 going there   %s'%(n,T(t),t.sum(),tv(t,b[0]),T(z)))
