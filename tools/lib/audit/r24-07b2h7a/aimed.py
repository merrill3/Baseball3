# the mended aim against the old one on today's flight, and at a large turn.   python -W ignore aimed.py
from lib7a import *
a=f7(wD); b=fly(wD,'am',parks=1); print('today: new aim less fly.js, feet max %.3f mean %.4f; off target, max, new %.3f old %.3f'%(np.nanmax(abs(a.r-b.r)),(a.r-b.r).mean(),np.nanmax(abs(a.dir-wD.p)),np.nanmax(abs(b.dir-wD.p)))); c=fly(wD,'am',parks=1,levers={'BALL.bend.k':1.2}); z=f7(wD,k=1.2); print('k 1.2: off target, 9 in 10 inside: old %.2f, new %.3f degrees'%(abs(c.dir-wD.p).quantile(.9),abs(z.dir-wD.p).quantile(.9)))
