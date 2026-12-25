# MLB's directions, from the raw table: whole spreads by launch, exit speed, place, pitch speed and type; the parts by season; the hitters' own habits; fouls by launch and speed.   SCR=.. python3 mlb15.py
from lib15 import *
A={y:parts(mlb([y])) for y in range(2021,2027)}; M=pd.concat([A[y] for y in (2024,2025,2026)],ignore_index=True)
print('1. STEADY? mean pull direction by season, and % pulled 15+'); H='%-22s'%''+''.join('%14d'%y for y in A); print(H)
for n,a,b in [('launch',*q) for q in LB]: print('%-22s'%f'{n} {a} to {b}'+''.join('%7.1f (%4.1f)'%(q.pull.mean(),100*(q.pull>15).mean()) for q in (d[(d.la>=a)&(d.la<b)] for d in A.values())))
print('\n2. WHOLE SPREADS, 2024-26: mean, spread | 10th 50th 90th | % pulled 15+, pushed 15+')
def tab(n,d,col,B): print(n); [print('  %6s to %-6s '%(a,b)+spread(q.pull)+'  %6d'%len(q)) for a,b in B for q in [d[(d[col]>=a)&(d[col]<b)]] if len(q)>200]
tab('launch',M,'la',LB)
for k,a,b in KB:
    d=M[(M.la>=a)&(M.la<b)]; [tab(f'{k}, {n}',d,c,B) for n,c,B in (('exit speed','ev',EB),('place, feet toward the batter','inn',IB),('pitch speed','v',VB))]; print(f'{k}, type'); [print('  %-17s'%t+spread(d.pull[d.t==t])+'  %6d'%(d.t==t).sum()) for t in ('FF','SI','FC','SL','ST','CU','CH','FS')]
print('\n3. THE PARTS (degrees; lm launch held to -40..60, e 10 mph of exit speed over 88, el e x launch/30, v9 a mph over 90, inn a foot in, depth an inch, bd a degree of the bat)')
for y in (2024,2025,2026):
    d=A[y]; print(y); show('bat alone',d,['bd']); show('launch alone',d,['lm']); show('bat, launch',d,['bd','lm','bl']); show('all but depth',d,['bd','lm','bl','e','el','v9','inn']); show('no bat, no depth',d,['lm','e','el','v9','inn']); show('depth for the bat',d,['depth','lm','e','el','v9','inn']); show('both',d,['depth','bd','lm','bl','e','el','v9','inn'])
print('no bat needed, all six seasons'); [show(str(y),A[y],['lm','e','el','v9','inn']) for y in A]
print('\n4. WHERE THE BAT POINTS and how far out front: the bat on depth and place; depth on the pitch'); show('bat on depth, place',M,['depth','inn'],'bd'); show('depth on pitch',M,['v9','inn','z'],'depth')
q=M.copy()
for c in ('depth','bd'): q[c]=q[c]-q.groupby(['yr','batter'])[c].transform('mean')
print('same hitter:'); show('bat on depth, place',q,['depth','inn'],'bd'); show('depth on pitch',q,['v9','inn','z'],'depth')
