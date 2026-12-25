# Where hard flies come down, ours less MLB's in feet, by speed and launch; and by side; the fit's step checked.   SCR=.. python3 hard.py LAWS.json NAME
from law15 import *
q=dict(Q0,**json.load(open(sys.argv[1]))[sys.argv[2]]); d=D[0]; d=d[(d.ev>=92)&d.la.between(16,45)]; d=d.assign(x=noisy(d,q)[0]-d.dist)
g=lambda a,b:d.groupby([a,b],observed=True).x; A=pd.cut(d.la,[16,19,22,25,28,31,34,38,45]); E=pd.cut(d.ev,[92,96,100,104,108,114]); print(g(A,E).mean().unstack().round(1).to_string()); h=d[(d.ev>=98)&d.la.between(22,36)]; print('98 mph and up, 22 to 36, by direction:',h.groupby(pd.cut(h.p,[-45,-30,-15,0,15,30,45])).x.agg(['mean','size']).round(1).T.to_string())
v=V(h.head(3000)); s=start(*v,q); a,b=[fly(v[0],v[1],s,v[3],q,dt=k) for k in(.05,.01)]; print('step .05 less .01: %.2f ft %.4f s'%((a[1,0]-b[1,0]).mean(),(a[1,2]-b[1,2]).mean()))
