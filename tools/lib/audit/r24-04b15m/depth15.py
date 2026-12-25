# Where the ball is met, by kind of ball: all balls that were met fair (MLB: in play), MLB and ours.   SCR=.. python3 depth15.py ARM-SEED ..
from lib15 import *; from ours15 import ours
M=parts(mlb([2024,2025,2026])); O=ours(sys.argv[1:])
for d in (M,O): d['z0']=d.z-2.55
for k,a,b in KB:
    print(k)
    for n,d in (('MLB',M),('ours',O)):
        w=d[(d.la>=a)&(d.la<b)]; show(n+' depth',w,['v9','inn','z0','e'],'depth')
        print('     depth by exit speed '+' '.join('%5.1f'%w.depth[(w.ev>=x)&(w.ev<y)].mean() for x,y in EB+[(105,125)])+' | by pitch speed '+' '.join('%5.1f'%w.depth[(w.v>=x)&(w.v<y)].mean() for x,y in VB)+' | fastballs, by speed under 92, 92-95, 95-97, 97+: '+' '.join('%5.1f'%w.depth[w.t.isin(['FF','SI'])&(w.v>=x)&(w.v<y)].mean() for x,y in ((80,92),(92,95),(95,97),(97,104))))
