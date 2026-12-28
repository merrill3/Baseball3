# 7b2f6j (615): today's legs and P0 with MLB's starts and a bat matched on Savant's writing, tossed exactly; and what of the starts is the spread, what the batter.   python3 -W ignore gap615f.py
from gap615e import *
E=ball(D['g8']); Sv=ball(DS['g8']); n=len(E)
for y in ((2024,2025),(2026,)):
    A=mlb('v0-O',y).drop_duplicates('i'); w=wt(Sv,A,X4); print(y,'matched bat, tossed exactly:',' | '.join('%s %.1f (unmatched %.1f)'%(nm,pr(w,*T2(f,n)),pr(np.ones(n),*T2(f,n))) for nm,f in (('today\'s legs, our starts','v0-g8O'),('today\'s legs, MLB\'s starts','v0-g8F'),('P0, MLB\'s starts','P0-g8F'))))
    print('   MLB\'s balls, today\'s legs: our starts %.1f, MLB\'s spreads without the batter %.1f, with the batter %.1f'%tuple(av(mlb('v0-'+z,y)) for z in 'OSF'))
