# 7b2f2b: the meter itself: by where picked up, low and above 14: seconds late (error), ours > MLB doubles up of 100, balls; then by third (triples) and by the runner from first; then the width.   python3 -W ignore meter.py [LOW HIGH]
from lib import *; a=sys.argv[1:] or ['il','ih']; L,H=load(a[0]),load(a[1],'hh')
for t,D in (('launch under 14',L),('14 to 28',H)):
    print('\n'+t+': second base, nobody on | by batter speed: slow, middle, fast (26.8, 28)')
    for n,lo,hi in BANDS:
        d=D[(D.p>=lo)&(D.p<hi)]; z=d[d.b==0]; show(n,[late(z)]+[late(z[(z.v>=u)&(z.v<w)]) for u,w in ((0,26.8),(26.8,28),(28,40))])
print('\nthe most likely seconds and width, ball by ball: low | 14 to 28')
for n,lo,hi in BANDS: print('%-12s'%n,' | '.join('s %5.2f width %.1f'%ml(D[(D.p>=lo)&(D.p<hi)&(D.b==0)])[1:] for D in (L,H)))
