# 7b2h3 (563): candidate 2b, a loss that is flat up to v0 ft/s of forward speed and grows with its square above; on the clocks as fit2.py.   python3 -W ignore fit3.py
from lib63 import *
A=[(rim,c,v,p) for rim in (0,1) for c in (.1,.125,.15,.175,.2) for v in (70,80,90,100,110,120,999) for p in (2,)]+[(1,.15,v,p) for v in (90,100,110,120) for p in (1,3,4)]
r=secs([dict(rim=m,loss=c,by=[v,9,p,c]) for m,c,v,p in A],'c'); print(HEAD)
for (m,c,v,p),x in zip(A,r): print(show('%s %.3f to %d ft/s, ^%d'%('rim' if m else 'as built',c,v,p),x))
