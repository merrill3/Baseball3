# Point 2: sinkers off the zone with two strikes; which way of asking MLB is right.   SCR=SCRATCH python3 p2.py SEEDS(305-316)      (fits.py's sw-*-half and sw-*-all first)
from com import *; import joblib; from scipy.spatial import cKDTree; a, z = map(int, sys.argv[1].split('-')); SD = list(range(a, z + 1)); M = mlb([2024, 2025]); even = M['gm'] % 2 == 0; E = {k: eng(k, SD) for k in ('head', 'point')}
pick = lambda d, two=1: d['off'] & (d['t'] == 1) & ((d['s'] == 2) if two else True); U = sub(M, ~even); A = sub(M, even); u = sub(U, pick(U)); e = {k: sub(d, pick(d)) for k, d in E.items()}
print('sinkers off the zone, two strikes: pitches', len(u['t']), '(half of MLB)', {k: len(d['t']) for k, d in e.items()}, '; same-hand share MLB %.1f %%, today %.1f, point %.1f' % tuple(100 * d['same'].mean() for d in (sub(M, pick(M)), e['head'], e['point'])))
def knn(tr, q, K, scaled=1):
    p = np.full(len(q['t']), np.nan); y = lambda d: d['hz'] if scaled else np.where(d['up'], 1, -1) * (d['v'] + .95)
    for c in range(12):
        for s in (False, True):
            b = (tr['c'] == c) & (tr['t'] == 1) & (tr['same'] == s); f = (q['c'] == c) & (q['same'] == s)
            if f.any(): n = min(K, b.sum()); j = cKDTree(np.c_[tr['u'][b], y(tr)[b]]).query(np.c_[q['u'][f], y(q)[f]], n)[1]; p[f] = tr['sw'][b][j].mean(1)
    return p
TR = {(h, s): joblib.load(f'{S}/m-sw-{h}-{s}-half.joblib') for h in (0, 1) for s in (0, 1)}
way = {f'trees, {"hands" if h else "blind to hands"}, {"scaled height" if s else "feet"}': (lambda d, h=h, s=s: TR[h, s].predict_proba(X(d, h, s))[:, 1]) for h in (0, 1) for s in (0, 1)}
way.update({f'{K} neighbours, hands, {"scaled" if s else "feet"}': (lambda d, K=K, s=s: knn(A, d, K, s)) for K, s in ((10, 1), (20, 1), (40, 1), (80, 1), (20, 0))})
from sklearn.ensemble import HistGradientBoostingClassifier as G                # weights that make MLB's unseen sinkers look like ours: place, count, hands
F = lambda d: np.column_stack([d['u'], d['hz'], d['c'], d['same']]); W = {}
for k, d in e.items(): n = len(u['t']); j = np.random.default_rng(1).choice(len(d['t']), min(3 * n, len(d['t'])), False); g = G(max_iter=80, min_samples_leaf=200, early_stopping=False, random_state=0).fit(np.r_[F(u), F(d)[j]], np.r_[np.zeros(n), np.ones(len(j))]); q = g.predict_proba(F(u))[:, 1]; w = np.clip(q / (1 - q), 0, 20); W[k] = w; print(f'  weights to {k}: as good as {w.sum() ** 2 / (w ** 2).sum():.0f} pitches; se of a test %.1f points' % (50 / (w.sum() ** 2 / (w ** 2).sum()) ** .5 * .95))
print('\nthe test on MLB\'s unseen games (they less the method, points; 0 is right): plain | weighted to the point\'s sinkers | then ours less the method: today, the point | the point after taking the weighted error off'); out = {}
for n, f in way.items(): r = u['sw'] - f(u); t = [100 * r.mean(), 100 * np.average(r, weights=W['point'])]; o = [100 * (d['sw'] - f(d)).mean() for d in (e['head'], e['point'])]; print(f'  {n:38s}{t[0]:+6.1f} {t[1]:+6.1f} | {o[0]:+6.1f} {o[1]:+6.1f} | {o[1] - t[1]:+6.1f}')
print('\nno model at all: MLB\'s sinkers weighted to the point\'s places, counts and hands, swings %'); w = W['point']; print('  MLB %.1f, the point %.1f' % (100 * np.average(u['sw'], weights=w), 100 * e['point']['sw'].mean()))
f = way['trees, hands, scaled height']; print('\nsame hand and opposite; and by feet past the edge (trees with hands): swings % ours today / point / MLB there')
for n, q in [('same hand', lambda d: d['same']), ('opposite', lambda d: ~d['same'])] + [(f'{lo} to {hi} ft', (lambda d, lo=lo, hi=hi: (d['e'] > lo) & (d['e'] <= hi))) for lo, hi in ((0, .15), (.15, .3), (.3, .6), (.6, 9))] + [('inside', lambda d: (d['u'] > 0) & (d['a'] >= d['v'])), ('outside', lambda d: (d['u'] < 0) & (d['a'] >= d['v'])), ('low', lambda d: ~d['up'] & (d['v'] > d['a'])), ('high', lambda d: d['up'] & (d['v'] > d['a']))]:
    p, h, m = e['point'], e['head'], u; a_, b_, c_ = q(p), q(h), q(m); print(f'  {n:12s}share ours {100 * a_.mean():4.0f} MLB {100 * c_.mean():4.0f} | {100 * h["sw"][b_].mean():5.1f} (MLB there {100 * f(sub(h, b_)).mean():5.1f}) | {100 * p["sw"][a_].mean():5.1f} (MLB there {100 * f(sub(p, a_)).mean():5.1f}) | MLB\'s own games less the model {100 * (m["sw"][c_] - f(sub(m, c_))).mean():+.1f}')
