# 7b2g1b: does the recorder agree with 546's own rows?   python3 -W ignore ourscheck.py
from lib import *
d=ours('r2',(104,105)); print(len(d),'swings; misses by kind',T([100*(d[d.k==k].c==0).mean() for k in range(6)]),'| fouls of touched %.1f'%(100*(d[d.c>0].c==1).mean()),'past a line of touched %.1f glanced %.1f'%(100*(d[d.c>0].r==2).mean(),100*(d[d.c>0].r==1).mean()))
print('when error by kind: mean, sd; spread kind'); 
for k in range(6): e=d[d.k==k]; print(KD[k],'n %d gap %.1f | tm %.1f %.1f | missed tm %.1f sd %.1f | front all %s | contact %s | missed %s'%(len(e),e.gap.median(),e.tm.mean(),e.tm.std(),e[e.c==0].tm.mean(),e[e.c==0].tm.std(),T(q5(e.front)),T(q5(e[e.c>0].front)),T(q5(e[e.c==0].front))))
