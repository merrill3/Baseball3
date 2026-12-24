# Swings off the zone by pitch type at like places: MLB's rate by boosted trees from place, count and the type itself; ours less MLB, before and after, and how much of the raw chase gap is places. Then where inside pitches cross.
#   python3 -I bytype.py LIBDIR SITE_PACKAGES MLB.npz SEASONS_DIR SEEDS
import sys; sys.path.insert(0, sys.argv[1]); sys.path.append(sys.argv[2]); from lib import *; from sklearn.ensemble import HistGradientBoostingClassifier as H
seeds = [int(x) for x in sys.argv[5].split(',')]; E = {a: eng(sys.argv[4], a, seeds) for a in ('today', 'point')}; M = mlb(sys.argv[3], [2024, 2025]); far = lambda d: sub(d, (d['e'] > 0) & (d['e'] < 2)); m = far(M); X = lambda d: np.column_stack([d['u'], d['a'], d['v'], d['e'], d['h'], d['c'], d['t']])
def fit(d): return H(max_iter=90, learning_rate=.15, max_leaf_nodes=40, min_samples_leaf=150, early_stopping=False, categorical_features=[5, 6]).fit(X(d), d['sw'])
f = fit(m); print('type   raw chase, today / point / MLB   |  at like places, ours less MLB: today, point (MLB on itself)  |  MLB hitters at the point\'s places'); g = {a: far(d) for a, d in E.items()}; p = {a: f.predict_proba(X(d))[:, 1] for a, d in g.items()}; pm = f.predict_proba(X(m))[:, 1]
for t in range(8):
    r = lambda d: 100 * d['sw'][d['t'] == t].mean(); q = {a: 100 * p[a][g[a]['t'] == t].mean() for a in g}; print(f'{T[t]}    %.1f / %.1f / %.1f    |  %+.1f  %+.1f  (%+.1f)  |  %.1f' % (r(g['today']), r(g['point']), r(m), r(g['today']) - q['today'], r(g['point']) - q['point'], r(m) - 100 * pm[m['t'] == t].mean(), q['point']))
two = lambda d, w: w & (d['s'] == 2)
print('two strikes only, point at like places:', '  '.join('%s %+.1f' % (T[t], 100 * (g['point']['sw'][k].mean() - p['point'][k].mean())) for t in range(8) for k in [two(g['point'], g['point']['t'] == t)]))
S = {**E, 'MLB': mlb(sys.argv[3], range(2021, 2027))}; print('\npitches 1.2 ft or more past the inside edge: how many a 1,000, and the share crossing at 3.0 ft or higher, %')
for w in ('same', 'other'): print(' ', w, '  '.join('%s %.1f, %.0f' % (n, 1000 * k.sum() / b.sum(), 100 * (d['z'][k] >= 3).mean()) for n, d in S.items() for b in [(d['sl'] == d['tl']) == (w == 'same')] for k in [b & (d['u'] - HW >= .77)]))
