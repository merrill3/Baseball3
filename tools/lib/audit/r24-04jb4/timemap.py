# Seconds and feet, ours (with the game's draws) less MLB's at like distance, by launch and speed.   SCR=.. python3 timemap.py LAWS.json NAME
from law15 import *
q=dict(Q0,**json.load(open(sys.argv[1]))[sys.argv[2]]); d,t=D; E=[64,72,80,86,92,98,104,114]; A=[14,18,22,26,30,35,40,45,50,65]
R,Tm=noisy(t,q); t=t.assign(z=Tm-(t.t.values-SL(t.la.values)*(t.dist.values-R))); d=d.assign(x=noisy(d,q)[0]-d.dist)
for n,f,c,k,r in(('seconds',t,'z',40,3),('feet, all balls',d,'x',80,1)): g=f.groupby([pd.cut(f.la,A),pd.cut(f.ev,E)],observed=False)[c]; print(n); print(g.mean().unstack().where(g.size().unstack()>k).round(r).to_string())
