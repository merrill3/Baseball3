# MLB's swings at like places, counts and types, the model that judges step 4b8 (boosted trees; r24-04b5/reader/like.py's idea with three changes: the pitch type itself; no zone height, which leaks: MLB's printed zone is
# measured on the pitch and hitters "swing" 7 to 12 points less where it is very tall or short; and it is stored as a table, so the judge needs no raw pitches).
#   python3 -I like8.py test  AUDIT_DIR SITE_PACKAGES MLB.npz PIT_DIR SEEDS     both models on MLB's unseen games, plain and thinned to our places; steadiness 2021-25
#   python3 -I like8.py table AUDIT_DIR SITE_PACKAGES MLB.npz                   -> surface8.npz: the chance of a swing by count, type, feet toward the batter from the plate's middle, feet from the zone's middle (scaled: v feet past its edge)
import sys, os; A = sys.argv[2]; sys.path[:0] = [A + '/r24-04b5/reader', A + '/r24-04b8']; sys.path.append(sys.argv[3]); import lib as L5; from lib import *; from sklearn.ensemble import HistGradientBoostingClassifier as H
OUT = A + '/r24-04b8/'; X = lambda d: np.column_stack([d['u'], d['v'], d['h'] > .5, d['c'], d['t']])
def trees(d, seed=0): return H(max_iter=130, learning_rate=.15, max_leaf_nodes=63, min_samples_leaf=120, l2_regularization=1, early_stopping=False, random_state=seed, categorical_features=[3, 4]).fit(X(d), d['sw'])
R = lambda d: (('off', d['off']), ('in', d['zone'])); S = lambda d: (('all counts', d['s'] < 9), ('two strikes', d['s'] == 2))
if sys.argv[1] == 'test':
    [sys.modules.pop(k) for k in ('lib',)]; sys.path[:0] = [A + '/r24-04b3', A + '/r24-04b4']; import lib3
    def cells(d): d['bb_'] = d['v']; d['up'] = d['h'] > .5; return lib3.keys(d)
    M = mlb(sys.argv[4], [2024, 2025]); h = M['gm'] % 2 == 0; a, b = sub(M, h), sub(M, ~h); m = trees(a); p = {'trees': m.predict_proba(X(b))[:, 1]}; K, N = cells(a); g = lib3.fit(K['S'][0], K['S'][1], a['sw'].astype('f8'), N['S']); K, _ = cells(b); p['grid'] = lib3.sg(g[0][K['S'][0]] + g[1][K['S'][1]])
    E = eng(sys.argv[5], 'today', [int(x) for x in sys.argv[6].split(',')]); k = np.random.default_rng(0); n = 400000; i, j = k.choice(len(E['c']), n, False), k.choice(len(b['c']), n, False); w = H(max_iter=120, min_samples_leaf=300, early_stopping=False, random_state=0, categorical_features=[3, 4]).fit(np.r_[X(sub(E, i)), X(sub(b, j))], np.r_[np.ones(n), np.zeros(n)]).predict_proba(X(b))[:, 1]; w = np.clip(w / (1 - w), 0, 8)
    for nm, ww in (('unseen games of 2024-25', np.ones(len(w))), ('the same, weighted to our places', w)):
        print('\n' + nm + ': MLB less the model, points')
        for r, rm in R(b):
            for s2, sm in S(b):
                for q_ in p: print(f'  {r:4s}{s2:12s}{q_:6s}', ' '.join('%s %+5.2f' % (T[t], 100 * ((b['sw'][q] - p[q_][q]) * ww[q]).sum() / ww[q].sum()) for t in range(8) for q in [rm & sm & (b['t'] == t)]))
    print('log loss on unseen games', {n_: round(float(-np.log(np.clip(np.where(b['sw'], q, 1 - q), 1e-6, 1)).mean()), 5) for n_, q in p.items()}); m = trees(M); print('\nsteady? each year less the model of 2024-25 at like places, points')
    for y in range(2021, 2027):
        d = mlb(sys.argv[4], [y]); q = m.predict_proba(X(d))[:, 1]
        for r, rm in R(d): print(f'  {y} {r:4s}', ' '.join('%s %+5.1f' % (T[t], 100 * (d['sw'] - q)[rm & (d['t'] == t)].mean()) for t in range(8)), '  all %+.1f' % (100 * (d['sw'] - q)[rm].mean()))
else:
    M = mlb(sys.argv[4], [2024, 2025]); m = trees(M); u = np.round(np.arange(-3.5, 3.501, .05), 3); z = np.round(np.arange(-3, 3.001, .05), 3); U, Z, C, Y = [x.ravel() for x in np.meshgrid(u, z, np.arange(12), np.arange(8), indexing='ij')]; q = m.predict_proba(np.column_stack([U, abs(Z) - .95, Z > 0, C, Y]))[:, 1].reshape(len(u), len(z), 12, 8); q = np.transpose(q, (2, 3, 0, 1)); np.savez_compressed(OUT + 'surface8.npz', p=np.round(q * 1000).astype('u2')); d = M
    zz = np.where(d['h'] > .5, 1, -1) * (d['v'] + .95); i, j = np.clip(np.round((d['u'] + 3.5) / .05), 0, len(u) - 1).astype(int), np.clip(np.round((zz + 3) / .05), 0, len(z) - 1).astype(int); t_ = q[d['c'], d['t'], i, j]; e = m.predict_proba(X(d))[:, 1]; o = {}
    print(os.path.getsize(OUT + 'surface8.npz'), 'bytes; the table less the trees, and MLB less the table, points, by type')
    for r, rm in R(d):
        for s2, sm in S(d): print(f'  {r:4s}{s2:12s}', ' '.join('%s %+.2f %+.2f' % (T[t], 100 * (t_ - e)[k].mean(), 100 * (d['sw'] - t_)[k].mean()) for t in range(8) for k in [rm & sm & (d['t'] == t)]))
