# One screen a cell or arm beside MLB (home moved): hits on grounders by exit speed (507a's bands), split into through and infield hits; by degrees from the nearest infielder at 95+; by side; who fields them; pick-ups; doubles by line; triples; kinds.   SCR=.. python3 sum18b.py ARM:901-904,cell:NAME,..
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); import holes as H,numpy as np,pandas as pd
m,G=H.mlb(); m=m[m.pull.abs()<60]; D=[('MLB',m,G)]+[H.load(('+' if not a.startswith('cell') else '')+a) for a in sys.argv[1].split(',')]; E=[20,60,75,85,95,100,105,125]
def row(t,f,k='%6.0f'): print(t); [print('  %-8s'%n+' '.join('  nan ' if v is None else k%v for v in f(d))) for n,d,_ in D]
g=lambda d:d[d.la<10]; bands=lambda d:[(d.ev>=a)&(d.ev<b) for a,b in zip(E,E[1:])]
row('hits in 1,000 grounders by speed 20-60-75-85-95-100-105+, all',lambda d:[1000*g(d).hit[w[d.la<10]].mean() for w in bands(d)]+[1000*g(d).hit.mean()])
row('  infield hits alone',lambda d:[1000*(g(d).hit&~g(d).of)[w[d.la<10]].mean() for w in bands(d)]+[1000*(g(d).hit&~g(d).of).mean()])
for t,a,b in(('60 to 75',60,75),('75 to 95',75,95),('95 to 130',95,130)): row(f'hits by degrees from the nearest spot 0-2-4-6-8-10+, {t} mph',lambda d:[1000*x.hit.mean() for q in [g(d)[(g(d).ev>=a)&(g(d).ev<b)]] for u,v in zip([0,2,4,6,8,10],[2,4,6,8,10,200]) for x in [q[(q.off>=u)&(q.off<v)]]])
row('by side: other 45-30-15-5, middle, 5-15-30-45 pulled',lambda d:[1000*g(d).hit[(g(d).pull>=u)&(g(d).pull<v)].mean() for u,v in zip([-46,-30,-15,-5,5,15,30],[-30,-15,-5,5,15,30,46])])
row('grounders infielders reached, % by SS 2B 3B 1B P C',lambda d:[100*(q.who==i).sum()/len(q) for q in [g(d)[g(d).who<=6]] for i in(6,4,5,3,1,2)],'%6.1f')
B=[-46,-35,-25,-12,0,12,25,35,46]; P=lambda d:d[(d.la<10)&(d.ev>=85)&d.hit&d.of&(d.r>150)] if 'r' in d else None
row('outfield pick-ups of grounders 85+: median feet, other line to pull line',lambda d:[None if P(d) is None else P(d).r[(P(d).pull>=a)&(P(d).pull<b)].median() for a,b in zip(B,B[1:])])
row('   % of them doubles or triples',lambda d:[100*(q.k[(q.pull>=a)&(q.pull<b)]>1).mean() for q in [d[(d.la<10)&(d.ev>=85)&d.hit&d.of]] for a,b in zip(B,B[1:])],'%6.1f')
row('doubles in 1,000 balls: pull line, middle, other line, all; triples; of doubles, grounders, liners, flies; homers',lambda d:[1000*((d.k==2)&w).mean() for w in(d.pull>=30,d.pull.abs()<30,d.pull<=-30,d.pull<99)]+[1000*(d.k==3).mean()]+[1000*((d.k==2)&(d.la>=a)&(d.la<b)).mean() for a,b in((-91,10),(10,25),(25,91))]+[1000*(d.k==4).mean()],'%6.1f')
row('errors in 1,000 grounders; infield hits in 1,000 balls; a team-game',lambda d:[1000*g(d).err.mean(),1000*(d.hit&~d.of).mean()],'%6.1f'); print('  ',[('%s %.3f'%(n,(d.hit&~d.of).sum()/k)) for n,d,k in D if k])
