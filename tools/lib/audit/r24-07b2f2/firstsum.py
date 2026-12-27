# 7b2f2: of 100 low hits an outfielder has with a runner on first only: he scored on a double or triple (error).   python3 -W ignore firstsum.py NAME ..
from lib import *; W=[(-47,-42),(-42,-38),(-24,-10),(10,24),(38,42),(42,47)]; L=mlb(); f=lambda d:d[(d.b==1)&d.h.between(1,3)&(d.pos>=7)&(d.la<28)]
def row(t,d): print('%-5s'%t,'  '.join('%4.1f (%.1f) n%d'%(100*x.mean(),100*np.sqrt(x.mean()*(1-x.mean())/len(x)),len(x)) for x in [q.sc for q in [d[(d.w>=a)&(d.w<b)] for a,b in W]]))
L['w']=L.p; L['sc']=(L.post_bat_score>L.bat_score)&(L.h>1); row('MLB',f(L))
for n in sys.argv[1:]: O=ours(n,L); O['w']=O.sp; O['sc']=(O.r1==4)&(O.h>1); row(n,f(O))
