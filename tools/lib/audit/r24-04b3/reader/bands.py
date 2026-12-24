# Question 2: what 24 swing numbers and 3 umpire numbers can't reach: swings and calls less MLB's at like places, by distance from the edge, points.   python3 bands.py MLB_DIR PIT_DIR ARM ...
import sys; from lib5 import *
M = mlb(sys.argv[1], (2024, 2025)); U = mlb(sys.argv[1], (2025,)); B = [-.6, -.4, -.2, -.1, 0, .1, .2, .4, .7]
print(' ' * 26 + ''.join(f'{x:>7s}' for x in ['deep'] + [f'{b:+.1f}' for b in B]) + '   (feet past the edge, each column from there)')
for a in sys.argv[3:]:
    d = engine(sys.argv[2], a); al = d['c'] < 99; q = like(M, d, lambda x: x['sw'], M['o'] < 9, al); k = np.searchsorted(B, d['e']); tk = d['tk']; u = np.zeros(len(al)); u[tk] = like(U, d, lambda x: x['o'] == 1, U['tk'], tk)
    for n, m in (('0-0', d['c'] == 0), ('one strike or none', (d['s'] < 2) & (d['c'] > 0)), ('two strikes', d['s'] == 2)): f = lambda y, q, m: ''.join(f'{100 * x:+7.1f}' for x in np.bincount(k[m], y[m] - q[m], 10) / np.maximum(1, np.bincount(k[m], minlength=10))); print(f'{a:5s} swings {n:18s}' + f(d['sw'] * 1., q, m))
    for n, m in (('fewer than two strikes', d['s'] < 2), ('two strikes', d['s'] == 2)): m = m & tk; print(f'{a:5s} calls {n:19s}' + ''.join(f'{100 * x:+7.1f}' for x in np.bincount(k[m], (d['o'] == 1)[m] - u[m], 10) / np.maximum(1, np.bincount(k[m], minlength=10))))
    G = {0: 'fastballs', 1: 'breaking', 2: 'off-speed'}; print(f'{a:5s} swings by type, zone / off: ' + '; '.join(f'{G[g]} {100 * (d["sw"] - q)[(d["g"] == g) & (d["e"] <= 0)].mean():+.1f} / {100 * (d["sw"] - q)[(d["g"] == g) & (d["e"] > 0)].mean():+.1f}' for g in G) + '; two strikes: ' + '; '.join(f'{G[g]} {100 * (d["sw"] - q)[(d["s"] == 2) & (d["g"] == g) & (d["e"] <= 0)].mean():+.1f} / {100 * (d["sw"] - q)[(d["s"] == 2) & (d["g"] == g) & (d["e"] > 0)].mean():+.1f}' for g in G))
