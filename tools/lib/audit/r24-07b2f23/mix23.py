# 7b2f23 (692), chosen after rows were seen: hits and errors by man with ours weighted to MLB's own mix of exit speed (5 mph), launch (10 degrees) and side; misplay's part too.   python3 -I -W ignore mix23.py
import sys; sys.path.insert(0,'.'); from lib23 import *
m=mlb23(); m=m[m.la<10]; o=us(); c=lambda d,s:np.clip(d.ev//5,6,23)*1000+np.clip((d.la+s)//10,-9,0)*10+d.L
a,b=c(m,0),c(o,.5); w=b.map(a.value_counts(normalize=True)/b.value_counts(normalize=True)).fillna(0).values; W=w.sum(); P=lambda s:1000*(w*s).sum()/W
for p,n in N4:
    t=o.man==p; A=lambda s:1000*(s&(m.man==p)).mean(); x=(o.k==2)&(o.base==1); print('%-7s on MLB\'s mix: had %.1f for %.1f | hits %.1f for %.1f (%+.1f) | errors %.1f for %.1f (%+.1f) | our hits: misplay %.1f, race %.1f'%(n,P(t),A(m.ev>0),P(t&o.hit),A(m.hit),P(t&o.hit)-A(m.hit),P(t&o.err),A(m.err),P(t&o.err)-A(m.err),P(t&o.hit&(o.lost>0)&x),P(t&o.hit&(o.lost==0)&x)))
