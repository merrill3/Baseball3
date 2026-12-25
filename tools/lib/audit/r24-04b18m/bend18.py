# What MLB's data shows of the bend (state.md 507): how strongly the place a ball comes down follows the bat's own direction, for balls that fly short and far. A ball that bends away from a point 10 degrees to the pull side spreads: landing = launch + c x (launch - 10), so the slope grows with the flight.   SCR=.. python3 bend18.py
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *
m=mlb([2024,2025,2026]); m=m[m.bd.notna()&m.depth.notna()]; print('bd: the bat\'s direction, + pull; q: pull = a + b x bd, only |bd| < 12 so few balls are cut off at the lines (error)')
for la0,la1 in ((-20,0),(0,10),(10,18),(18,25),(25,35),(35,50)):
    for e0,e1 in ((60,75),(75,85),(85,92),(92,97),(97,102),(102,120)):
        q=m[(m.la>=la0)&(m.la<la1)&(m.ev>=e0)&(m.ev<e1)&(m.bd.abs()<12)]
        if len(q)<800: continue
        x=q.bd.values.astype(float); y=q.pull.values.astype(float); C=np.cov(x,y); b=C[0,1]/C[0,0]; a=y.mean()-b*x.mean(); s=(y-a-b*x).std(); print('la %3d to %-3d ev %3d to %-3d  slope %.2f (%.02f)  at 0 %+5.1f (%.1f)  left %.1f  flew %3.0f ft  n %d'%(la0,la1,e0,e1,b,s/x.std()/len(q)**.5,a,s/len(q)**.5,s,q.dist.median(),len(q)))
