# 7b2h3 (563): every candidate's numbers, set on the two clocks alone.   python3 -W ignore fit.py
from lib63 import *
S=lambda **k:k
one=[('loss %.2f'%c,S(loss=c)) for c in (.05,.1,.15,.2,.25,.3)]+[('rim, loss %.3f'%c,S(rim=1,loss=c)) for c in (.05,.075,.1,.125,.15,.2,.25)]+[('rim(b), loss %.2f'%c,S(rim=2,loss=c)) for c in (.1,.15,.2)]
sq=[('rim, sq %.3f cap %.2f'%(c,m),S(rim=1,loss=c,by=[95,m])) for c in (.08,.1,.125,.15,.175,.2,.25,.3) for m in (.2,.3,.45,9)]
no=[('sq %.3f, rim as built'%c,S(loss=c,by=[95,9])) for c in (.125,.15,.2,.25)]
pw=[('rim, power %d, %.3f'%(p,c),S(rim=1,loss=c,by=[95,9,p])) for p in (1,3,4) for c in (.1,.15,.2,.25)]
ci=[('rim, loss %.2f circle +%.2f'%(c,z),S(rim=1,loss=c,circle=[13,z])) for c in (.05,.1,.15) for z in (.05,.1,.2,.3)]
cs=[('rim, sq %.3f circle +%.2f'%(c,z),S(rim=1,loss=c,by=[95,9],circle=[13,z])) for c in (.1,.15,.2) for z in (.05,.1,.2)]
A=one+sq+no+pw+ci+cs; r=secs([a[1] for a in A]); print('balls',len(X)); print(HEAD)
for (n,_),v in zip(A,r): print(show(n,v))
