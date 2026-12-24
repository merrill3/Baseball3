# How round are the corners of the zone MLB's umpires call, and of the one MLB's hitters swing at? One number each: the corner's radius, feet (0 = square).   python3 -I radius.py MLB.pkl
# Best fit of a logistic in the distance from a box with round corners. The call: all counts together; the swing: a level by count x type group, a slope by two strikes or not. Also by season.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
P = sys.argv[1]; D = mlb(P, range(2021, 2027)); H = .95 # v is feet off the edge outside; inside, the engine's own half height
def dist(d, r):
    a = abs(d['px']) - W; b = np.where(abs(d['v']) > 1, abs(d['v']) - 1, (abs(d['v']) - 1) * H); return np.where((a > -r) & (b > -r), np.hypot(np.maximum(a + r, 0), np.maximum(b + r, 0)) - r, np.maximum(a, b))
def ll(x, y, g, sl, ng):
    A = np.zeros(ng); B = np.full(2, -5.)
    for _ in range(12):
        e = np.clip(A[g] + B[sl] * x, -30, 30); p = 1 / (1 + np.exp(-e)); w = p * (1 - p); rA = np.bincount(g, y - p, ng); hA = np.bincount(g, w, ng) + 1e-6; A += rA / hA; e = np.clip(A[g] + B[sl] * x, -30, 30); p = 1 / (1 + np.exp(-e)); w = p * (1 - p); B += np.bincount(sl, (y - p) * x, 2) / (np.bincount(sl, w * x * x, 2) + 1e-6)
    e = A[g] + B[sl] * x; return float((y * e - np.logaddexp(0, e)).mean())
rng = np.random.default_rng(1)
for nm, base, key in (('the umpire, taken pitches', ~D['sw'] & ~D['hb'] & (abs(D['edge']) < .7), 'cs'), ('the hitters, all pitches', (abs(D['edge']) < 1), 'sw')):
    for lab, yr in (('2024-25', (2024, 2025)), ('2021-23', (2021, 2022, 2023)), ('2026', (2026,))):
        i = np.where(base & np.isin(D['y'], yr))[0]; i = rng.choice(i, min(len(i), 250000), replace=False); d = {k: D[k][i] for k in ('px', 'v')}; y = D[key][i] * 1.; g = D['c'][i] * 3 + D['g'][i] if key == 'sw' else np.zeros(len(i), int); sl = (D['s'][i] == 2).astype(int) if key == 'sw' else np.zeros(len(i), int)
        L = {r: ll(dist(d, r), y, g, sl, 36) for r in (0, .2, .4, .5, .6, .7, .8)}; b = max(L, key=L.get); print(f"{nm}, {lab}: best radius {b} ft; fit less the square box's, x1000:", {r: round(1000 * (L[r] - L[0]), 2) for r in L})
