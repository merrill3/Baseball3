# Is deep (late) contact weak? Exit speed by depth and launch angle, the hitter held; MLB and ours. The bat's attack angle by depth, and efficiency by the ball's launch angle less the bat's.   late.py [ARM:SEED]
from lib12 import *
E = [-20, 18, 22, 26, 30, 34, 38, 42, 90]; L = [('ground (under 0)', -90, 0), ('0 to 10', 0, 10), ('10 to 25', 10, 25), ('25 to 50', 25, 50), ('over 50', 50, 91)]
def tell(A, name):
    A = sub(A, A['ip'] & A['comp'] & np.isfinite(A['ev'] + A['dep'] + A['la'])); _, i = np.unique(A['hs'], return_inverse=True); n = np.bincount(i); v = A['ev'] - (np.bincount(i, A['ev']) / n)[i] + A['ev'].mean(); print(f'\n{name}: exit speed by depth and launch angle (thousands of balls)\n%-18s' % '' + ' '.join('%11s' % f'{a} to {b}' for a, b in zip(E[:-1], E[1:])))
    for n_, a, b in L: print('%-18s' % n_ + ' '.join('%5.1f (%3.0f)' % (v[q].mean(), q.sum() / 1000) + ' ' if q.sum() > 60 else '     .      ' for c, e in zip(E[:-1], E[1:]) for q in [(A['la'] >= a) & (A['la'] < b) & (A['dep'] >= c) & (A['dep'] < e)]))
    print('%-18s' % 'launch angle' + ' '.join('%5.1f       ' % A['la'][(A['dep'] >= c) & (A['dep'] < e)].mean() for c, e in zip(E[:-1], E[1:]))); print('%-18s' % 'best-hit fifth\'s' + ' '.join('%5.1f       ' % A['la'][q][A['ef'][q] > np.quantile(A['ef'][q], .8)].mean() for c, e in zip(E[:-1], E[1:]) for q in [(A['dep'] >= c) & (A['dep'] < e)]))
    return A
A = tell(mlb(), 'MLB'); A = sub(A, np.isfinite(A['aa'])); print('%-18s' % 'attack angle' + ' '.join('%5.1f       ' % A['aa'][(A['dep'] >= c) & (A['dep'] < e)].mean() for c, e in zip(E[:-1], E[1:])))
D = [-90, -45, -30, -20, -10, -5, 0, 5, 10, 20, 30, 45, 90]; r = A['la'] - A['aa']; print('\nMLB: efficiency x 100 by launch angle less attack angle (share)\n%-14s' % '' + ' '.join('%10s' % f'{a}:{b}' for a, b in zip(D[:-1], D[1:])))
for t in range(8): m = A['t'] == t; print('%-14s' % NAME[t] + ' '.join('%5.1f(%3.0f)' % (100 * A['ef'][q].mean(), 100 * q.sum() / m.sum()) for a, b in zip(D[:-1], D[1:]) for q in [m & (r >= a) & (r < b)]) + '  mean %.1f, mean size %.1f, sd %.1f' % (r[m].mean(), abs(r[m]).mean(), r[m].std()))
for q in sys.argv[1:]: a, s = q.split(':'); tell(ours(a, [int(x) for x in s.split(',')]), 'ours, ' + a)
