# Like places a second way: MLB's rate learned by boosted trees from the exact place, the count and the type group (no cells), and tested on MLB's own unseen games first. Swings 2024-25, calls 2025 (off the edges by place alone, 2025-26).
#   OMP_NUM_THREADS=2 python3 -I like.py LIBDIR SITE_PACKAGES MLB.npz SEASONS_DIR SEEDS WHAT(sw|cs|ed)
import sys; sys.path.insert(0, sys.argv[1]); sys.path.append(sys.argv[2]); from lib import *; from sklearn.ensemble import HistGradientBoostingClassifier as H
seeds = [int(x) for x in sys.argv[5].split(',')]; W = sys.argv[6]; E = {a: eng(sys.argv[4], a, seeds) for a in ('today', 'point')}; M = mlb(sys.argv[3], {'sw': [2024, 2025], 'cs': [2025], 'ed': [2025, 2026]}[W]); y = 'sw' if W == 'sw' else 'cs'
if W != 'sw': M = sub(M, M['tk']); E = {a: sub(d, d['tk']) for a, d in E.items()}
def X(d): return np.column_stack([d['u'], d['a'], d['v'], d['e'], d['h']] + ([] if W == 'ed' else [d['c'], d['g']]))
def fit(d): return H(max_iter=250, learning_rate=.08, max_leaf_nodes=63, min_samples_leaf=150, l2_regularization=1, early_stopping=False, categorical_features=None if W == 'ed' else [5, 6]).fit(X(d), d[y])
def table(d, p, t):
    r = lambda q: 100 * (d[y][q].mean() - p[q].mean()); print(t + ': off two %.2f, off one %.2f, in a corner %.2f; off the zone %.2f, in it %.2f' % tuple(r(d[k]) for k in ('off2', 'off1', 'inc', 'off', 'zone')))
    if W == 'ed': return
    rows = {k: [r(d[k] & (d['c'] == i)) for i in range(12)] for k in (('zone', 'off') if W == 'sw' else ('any',))}; [print('   ', k, ' '.join(f'{c} {v:.2f}' for c, v in zip(CNT, x))) for k, x in rows.items()]; return rows
for d in [M] + list(E.values()): d['any'] = np.ones(len(d['c']), bool)
h = M['gm'] % 2 == 0; m = fit(sub(M, h)); u = sub(M, ~h); table(u, m.predict_proba(X(u))[:, 1], 'MLB against itself, unseen games')
m = fit(M); o = {a: table(d, m.predict_proba(X(d))[:, 1], a) for a, d in E.items()}
if W != 'ed':
    ks = list(o['today']); wt = {k: np.bincount(M['c'][M[k]], minlength=12) for k in ks}; f = lambda a: sum((abs(np.array(o[a][k])) * wt[k]).sum() for k in ks) / sum(wt[k].sum() for k in ks); print('average miss by count: today %.2f, point %.2f (%.0f %%)' % (f('today'), f('point'), 100 * f('point') / f('today')))
    if W == 'sw':
        for a, d in E.items(): p = m.predict_proba(X(d))[:, 1]; q = d['off']; print(a, 'off the zone by type, ours less MLB (type group places):', ' '.join('%s %.1f' % (T[t], 100 * (d[y][q & (d['t'] == t)].mean() - p[q & (d['t'] == t)].mean())) for t in range(8)))
