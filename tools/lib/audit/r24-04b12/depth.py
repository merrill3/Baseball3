# MLB: one best depth or one per type? Efficiency (balls in play) and exit speed by contact depth (inches out front), by type; and off-centre by the ball's own launch angle against its type's best.   depth.py
from lib12 import *
A = mlb(); C = A['ip'] & A['comp'] & np.isfinite(A['ev'] + A['dep'] + A['la']); A = sub(A, C); E = [-20, 14, 18, 22, 26, 30, 34, 38, 42, 46, 70]
print('efficiency x 100 by depth, in (share of balls)\n%-14s' % '' + ' '.join('%11s' % f'{a} to {b}' for a, b in zip(E[:-1], E[1:])))
for t in range(8): d = sub(A, A['t'] == t); print('%-14s' % NAME[t] + ' '.join('%5.1f (%3.0f)' % (100 * d['ef'][m].mean(), 100 * m.mean()) + ' ' for m in [(d['dep'] >= a) & (d['dep'] < b) for a, b in zip(E[:-1], E[1:])]))
print('\nbest depth by type (quadratic, hitter-season and place held), and points of efficiency lost 7 in from it')
for t in range(8):
    d = sub(A, (A['t'] == t) & (A['dep'] > 10) & (A['dep'] < 55)); x = (d['dep'] - 30) / 10; b, sb = slope(100 * d['ef'], x, d['hs'], extra=[x * x, d['in_'], d['in_'] ** 2, d['h'], d['h'] ** 2]); a2, sa = slope(100 * d['ef'], x * x, d['hs'], extra=[x, d['in_'], d['in_'] ** 2, d['h'], d['h'] ** 2]); print('%-14s best %.1f in, mean met %.1f, spread %.1f; lost at 7 in off: %.2f points (error of the curve %.2f)' % (NAME[t], 30 - 10 * b / 2 / a2, d['dep'].mean(), d['dep'].std(), -a2 * .49, sa * .49))
print('\nlaunch angle against best: efficiency x 100 by launch angle band'); L = [-90, -30, -15, 0, 8, 16, 24, 32, 45, 90]; print('%-14s' % '' + ' '.join('%11s' % f'{a} to {b}' for a, b in zip(L[:-1], L[1:])))
for t in range(8): d = sub(A, A['t'] == t); print('%-14s' % NAME[t] + ' '.join('%5.1f (%3.0f)' % (100 * d['ef'][m].mean(), 100 * m.mean()) + ' ' for m in [(d['la'] >= a) & (d['la'] < b) for a, b in zip(L[:-1], L[1:])]))
