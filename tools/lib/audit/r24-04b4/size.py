# From MLB alone: how round the called zone and the swung-at zone are (feet), and the umpire's edge and blur that go with it.   python3 -I size.py MLB.npz
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *; from concurrent.futures import ThreadPoolExecutor
def fit(x, y, g, sl, ng):                                             # logistic: a level a group, a slope for two strikes or not; mean log-likelihood, edge (first group), blur
    A, B = np.zeros(ng), np.full(2, -5.); f = lambda: 1 / (1 + np.exp(-np.clip(A[g] + B[sl] * x, -30, 30)))
    for _ in range(25): p = f(); w = p * (1 - p); A += np.bincount(g, y - p, ng) / (np.bincount(g, w, ng) + 1e-6); p = f(); w = p * (1 - p); B += np.bincount(sl, (y - p) * x, 2) / (np.bincount(sl, w * x * x, 2) + 1e-6)
    e = A[g] + B[sl] * x; return float((y * e - np.logaddexp(0, e)).mean()), -A[0] / B[0], -1 / B[0]
D = mlb(sys.argv[1], range(2021, 2027)); rng = np.random.default_rng(4); e0 = np.maximum(D['a'], D['bb_']); RS = [0, .2, .3, .4, .45, .5, .55, .6, .7, .8, .9, 1.]
J = [(n, k, f, lab, yr) for n, k, f in (('umpire', 'cs', D['take'] & (abs(e0) < .7)), ('hitters', 'sw', abs(e0) < 1)) for lab, yr in [('2024-25', (2024, 2025)), ('2021-23', (2021, 2022, 2023))] + [(str(y), (y,)) for y in range(2021, 2027)]]
def go(j):
    n, k, f, lab, yr = j; i = np.where(f & np.isin(D['y'], yr))[0]; i = rng.choice(i, min(len(i), 200000), replace=False); d = {q: D[q][i] for q in ('a', 'bb_')}; y = D[k][i] * 1.; hit = k == 'sw'; g = D['c'][i] * 3 + D['g'][i] if hit else np.zeros(len(i), int); sl = (D['s'][i] == 2).astype(int) if hit else np.zeros(len(i), int)
    Q = [fit(rnd(d, r), y, g, sl, 36 if hit else 1) for r in RS]; L = np.array([q[0] for q in Q]); b = int(L.argmax()); c = np.polyfit(RS[max(0, b - 2):b + 3], L[max(0, b - 2):b + 3], 2); best = -c[1] / 2 / c[0]
    o = f'{n:8s}{lab:8s} best radius {best:.2f} ft; fit over the box, x1000: ' + ' '.join(f'{r}:{1000 * (l - L[0]):.1f}' for r, l in zip(RS, L)); return o + ('' if hit else f"\n                 edge and blur at the box {Q[0][1]:+.3f} {Q[0][2]:.3f}; at 0.4 {Q[3][1]:+.3f} {Q[3][2]:.3f}; at 0.5 {Q[5][1]:+.3f} {Q[5][2]:.3f}")
with ThreadPoolExecutor(4) as P: print('\n'.join(P.map(go, J)))
