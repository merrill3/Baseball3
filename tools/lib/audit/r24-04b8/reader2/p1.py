# Point 1: misses with two strikes, the ladder's sum against the gate's.   SCR=SCRATCH python3 p1.py SEEDS(305-316)
from com import *; a, z = map(int, sys.argv[1].split('-')); SD = list(range(a, z + 1)); q300 = lambda d: np.isin(d['bid'], np.flatnonzero(np.bincount(np.unique(d['bid'], return_inverse=True)[1]) >= 333)) if 0 else (lambda u, i, c: c[i] >= 333)(*np.unique(d['bid'], return_inverse=True, return_counts=True))
sw = lambda d: (lambda x: sub(x, q300(x)))(sub(d, d['sw'])); M = {y: sw(mlb([y])) for y in range(2021, 2027)}; E = {k: sw(eng(k, SD)) for k in ('head', 'point')}
c0 = lambda d: d['az'] * 3 + d['cl']; c1 = lambda d: d['az'] * 8 + d['t']; g = lambda d, st: (np.clip(np.floor(d['u'] / st), -12, 12) + 12) * 40 + np.clip(np.floor((d['hz'] - 2.55) / st), -14, 14) + 14
L = lambda d, y, c, w=None: ladder(d['bid'], c.astype('i8'), d['s'] == 2, y, w); print("1. the ladder's own sum, my code (ladder prints: today -5.65, point -6.70, MLB 2025 -5.92)"); print('  MLB', ' '.join('%d %.2f' % (y, L(d, d['wh'] * 1., c0(d))) for y, d in M.items()))
for k, d in E.items(): v = [L(x, x['wh'] * 1., c0(x)) for s in SD for x in [sub(d, d['seed'] == s)]]; print(f'  {k:6s}%.2f  (season to season se %.2f)' % (L(d, d['wh'] * 1., c0(d)), np.std(v, ddof=1) / len(v) ** .5))
B = {k: np.concatenate([M[y][k] for y in (2024, 2025)]) for k in M[2025]}; m = {h: trees(B, B['wh'], hand=h) for h in (0, 1)}
print("2. the swap: our swings, MLB's chance of a miss at each one's place, type and count, in the ladder's sum. MLB's own swings the same way first (should equal its own number)")
for h in (0, 1):
    P = lambda d: m[h].predict_proba(X(d, h))[:, 1]; print(f'  hands {"known" if h else "unknown"}: MLB 24-25 played %.2f, its chances %.2f |' % (L(B, B['wh'] * 1., c0(B)), L(B, P(B), c0(B))), ' | '.join(f'{k}: played %.2f, MLB hitters at our swings %.2f' % (L(d, d['wh'] * 1., c0(d)), L(d, P(d), c0(d))) for k, d in E.items()))
    for k, d in E.items(): r = d['wh'] - P(d); print(f'    {k}: ours less MLB, points, by strikes', ' '.join('%+.2f' % (100 * r[d['s'] == s].mean()) for s in range(3)), ' two less fewer %+.2f' % (100 * (r[d['s'] == 2].mean() - r[d['s'] < 2].mean())))
print("3. finer cells in the ladder's sum: MLB 24-25, today, the point, point less MLB")
for n, c in (('5 zones x 3 classes (the ladder)', c0), ('5 zones x 8 types', c1), ('places 0.5 ft x 3 classes', lambda d: g(d, .5) * 3 + d['cl']), ('places 0.5 ft x 8 types', lambda d: g(d, .5) * 8 + d['t']), ('places 0.25 ft x 8 types', lambda d: g(d, .25) * 8 + d['t'])): v = [L(d, d['wh'] * 1., c(d)) for d in (B, E['head'], E['point'])]; w = [L(dict(d, bid=d['bid'] * 0), d['wh'] * 1., c(d)) for d in (B, E['head'], E['point'])]; print(f'  {n:34s}', ' '.join('%.2f' % x for x in v), ' %+.2f' % (v[2] - v[0]), '| hitters pooled', ' '.join('%.2f' % x for x in w), ' %+.2f' % (w[2] - w[0]))
print("   the same cells for both, weighted alike (MLB's weight for each cell of place and type), hitters pooled")
def common(d, st, W=None):
    c = (g(d, st) * 8 + d['t']).astype(int); N = 40 * 40 * 8; t = d['s'] == 2; n1, n0 = np.bincount(c[t], minlength=N), np.bincount(c[~t], minlength=N); return np.bincount(c[t], d['wh'][t], N) / np.maximum(n1, 1), np.bincount(c[~t], d['wh'][~t], N) / np.maximum(n0, 1), n1, n0
for st in (.5, .25):
    R = {k: common(d, st) for k, d in (('MLB', B), ('head', E['head']), ('point', E['point']))}
    for nm in ('MLB', 'point'): ok = np.all([(r[2] >= 15) & (r[3] >= 15) for r in R.values()], 0); h = R[nm][2] * R[nm][3] / np.maximum(R[nm][2] + R[nm][3], 1) * ok; print(f'   {st} ft, weights {nm}:', ' '.join('%s %.2f' % (k, 100 * (h * (r[0] - r[1])).sum() / h.sum()) for k, r in R.items()))
