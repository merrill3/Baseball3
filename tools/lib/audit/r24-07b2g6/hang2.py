# 7b2g6: what the three-dimension collision says for the same swings hung 24.0 29.1 32.1 35.1 40.1 (MLB's fifths, hang.py), everything else held.   python -W ignore hang2.py
from fit1 import *; x,D=ready1(ours6('g8')); W=dict(W0,**json.load(open(ME6+'/out/w1-Bs.json')))
for l,s in (('undercut',1),('topped',-1)): print(l,'turn at 80 90 95:',' / '.join(T(np.quantile(s*turn1(x,D,dict(W,T3=t,T3n=2.))[0],[.8,.9,.95]),'%.1f') for t in (24.,29.1,32.1,35.1,40.1)))
