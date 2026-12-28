# 7b2f6 (567): does Savant charge every hit past the infield to an infielder? Hits past the infield it lists against those of the search file, by exit speed.   python3 -W ignore thru.py [YEARS=2026]
from lib66 import *
A=sav(YR); A=A[(A.hit==1)]; b=pd.read_pickle('/root/w/b.pkl'); b=b[b.y.isin(YR)&(b.h>0)&(b.la<10)]
for lo,hi in ((60,80),(80,90),(90,98),(98,130)): x=b[(b.ev.round()>=lo)&(b.ev.round()<hi)]; k=A[(A.ev>=lo)&(A.ev<hi)]; print('%d to %d mph: low hits in the search file %d (an infielder has %d), Savant\'s infield plays that were hits %d (all launches)'%(lo,hi,len(x),x.pos.between(3,6).sum(),len(k)))
