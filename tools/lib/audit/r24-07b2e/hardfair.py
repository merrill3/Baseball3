# 7b2e: too many hard fair balls: more hard touched ones, or more of them fair? By launch; MLB (24-25, 26) and ours.   python3 hardfair.py "SEEDS" ARM ..
from lib7e import *; SE=sys.argv[1].split(); F={'MLB':big(),'MLB26':big((2026,))}
for a in sys.argv[2:]: F[a]=our(*['/root/w/r2/%s-%s.f32'%(a,s) for s in SE])
L=[-91,0,10,20,30,40,50,91]; print('98 mph up. all, then by launch',L)
for n,d in F.items():
    N=len(d); h=d[d.ev>=98]; b=[slice(None)]+[h.la.between(u,v,inclusive='left') for u,v in zip(L,L[1:])]; g=[h[k] for k in b]
    print('%-6s of 1,000 touched, hard: %s | fair of 100 of them: %s | hard fair of 1,000 touched: %s'%(n,T([1000*len(x)/N for x in g]),T([100*x.fair.mean() for x in g]),T([1000*x.fair.sum()/N for x in g])))
for lo,hi in ((10,20),(20,40)):
    for n,d in F.items():
        k=d[(d.ev>=98)&d.la.between(lo,hi)]; k=k[k.ad.notna()]; print('%-6s hard %d to %d: the bat\'s direction, all touched, 5 20 50 80 95 %s sd %.1f; inside %.2f sd %.2f; fair of 100 by it (-60 -20 -10 0 10 20 60) %s; share %s'%(n,lo,hi,T(k.ad.quantile([.05,.2,.5,.8,.95])),k.ad.std(),k.ins.mean(),k.ins.std(),T([100*k.fair[k.ad.between(u,v)].mean() for u,v in zip([-60,-20,-10,0,10,20],[-20,-10,0,10,20,60])]),T([100*k.ad.between(u,v).mean() for u,v in zip([-60,-20,-10,0,10,20],[-20,-10,0,10,20,60])])))
