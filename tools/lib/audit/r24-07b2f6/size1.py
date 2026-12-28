# 7b2f6g (588): size.py's main fit alone, on another half, other years or another ceiling (most).   python3 -W ignore size1.py [HALF=1|YEARS=2026] [MOST=.3]
from size import *
cv=curves(tab('n4-Ez')[1])
for a,t in (('n4-Ez','P0'),('n4-Hz','P5')): r,d=fit(a,cv); say('%s %s %s most %.2f'%(t,YR,hf if not yy else '',MOST),r)
