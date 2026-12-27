# 7b2a2: hitters' spread in pulled low balls (true spread, hitter-seasons of 100 up) season by season, at other lines than 15 degrees, and as the spread of each hitter's mean direction.   python3 spreadwhy.py "SEEDS" ARM .. 
from lib72 import *
def true(d,c,line):
    g0=['y','batter']; 
    if line is None: g=d.groupby(g0)[c].agg(['mean','var','size']); g=g[g['size']>=100]; return np.sqrt(max(0,g['mean'].var()-(g['var']/g['size']).mean()))
    g=d.assign(k=(d[c]>line)*1.).groupby(g0).k.agg(['mean','size']); g=g[g['size']>=100]; v=g['mean']; return 100*np.sqrt(max(0,v.var()-(v*(1-v)/g['size']).mean()))
LN=[0,10,15,20,30,None]; print('pulled past',LN,'(None: the spread of mean directions, degrees)')
def boot(d,c): r=np.random.default_rng(1); u=d.batter.unique(); g=dict(list(d.groupby('batter'))); return
m,m6=mlb(),mlb((2026,)); print('%-16s %s'%('MLB 24, 25',' | '.join(T([true(m[m.y==y],'Q',l) for y in (2024,2025)],'%4.1f') for l in LN))); print('%-16s %s'%('MLB 26',' | '.join(T([true(m6,'Q',l)],'%4.1f') for l in LN))); print('%-16s %s'%('MLB as written',' | '.join(T([true(m[m.y==y],'P',l) for y in (2024,2025)],'%4.1f') for l in LN)))
for a in sys.argv[2:]:
    o=[ours('/root/w/r2/%s-%s'%(a,s)).assign(y=0) for s in sys.argv[1].split()]; z=[[true(d,'Q',l) for d in o] for l in LN]; print('%-16s %s'%(a,' | '.join(T(v,'%4.1f') for v in z))); print('%-16s %s'%('  mean (error)',' | '.join('%.1f (%.1f)'%(np.mean(v),np.std(v,ddof=1)/len(v)**.5) for v in z)))
