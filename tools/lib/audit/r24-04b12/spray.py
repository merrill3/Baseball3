# Exit speed by direction and by launch angle, MLB (hit place turned into an angle) and ours (.s12 has the timing; the ball's own spray isn't kept, so ours is by depth only).
from lib12 import *
A = mlb(); A = sub(A, A['ip'] & A['comp'] & np.isfinite(A['ev'] + A['dep'] + A['la'] + A['hcx'])); sp = np.degrees(np.arctan2(A['hcx'] - 125.42, 198.27 - A['hcy'])); A['pull'] = np.where(A['L'], sp, -sp)
P = [(-60, -25), (-25, -10), (-10, 10), (10, 25), (25, 60)]; print('MLB exit speed (depth) by direction, opposite field to pull'); 
for n, m in (('ground balls', A['la'] < 10), ('10 to 25 degrees', (A['la'] >= 10) & (A['la'] < 25)), ('25 to 50', (A['la'] >= 25) & (A['la'] < 50))):
    for t in (0, 6): print('%-18s%-13s' % (n, NAME[t]) + ' '.join('%5.1f (%4.1f)' % (A['ev'][q].mean(), A['dep'][q].mean()) for a, b in P for q in [m & (A['t'] == t) & (A['pull'] >= a) & (A['pull'] < b)]))
