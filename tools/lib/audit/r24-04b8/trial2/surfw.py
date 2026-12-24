# MLB's misses a swing at like places, types and counts, 2024-25: like8.py's trees (place toward the batter, height past the zone's middle, count, type; no zone height, which leaks), fitted to swings and stored as a table.
#   python3 -I surfw.py test  AUDIT_DIR SITE_PACKAGES MLB.npz      unseen games; steady by year?; does the pitcher's hand matter?
#   python3 -I surfw.py table AUDIT_DIR SITE_PACKAGES MLB.npz      -> surfw.npz and mlbw.json
import sys, os, json; A = sys.argv[2]; sys.path[:0] = [A + '/r24-04b5/reader']; sys.path.append(sys.argv[3]); from lib import *; from sklearn.ensemble import HistGradientBoostingClassifier as G
OUT = A + '/r24-04b8/trial2/'; X = lambda d, h=0: np.column_stack([d['u'], d['v'], d['h'] > .5, d['c'], d['t']] + ([d['sl'] == d['tl']] if h else []))
def trees(d, h=0, seed=0): return G(max_iter=130, learning_rate=.15, max_leaf_nodes=63, min_samples_leaf=120, l2_regularization=1, early_stopping=False, random_state=seed, categorical_features=[3, 4]).fit(X(d, h), d['wh'])
def swings(y): d = mlb(sys.argv[4], y); return sub(d, d['sw'])
st = lambda y, d, f='%+5.2f': ' '.join(f % (100 * y[d['s'] == k].mean()) for k in range(3)); M = swings([2024, 2025])
if sys.argv[1] == 'test':
    h = M['gm'] % 2 == 0; a, b = sub(M, h), sub(M, ~h)
    for n, k in (('no hand', 0), ('with hand', 1)): m = trees(a, k); r = b['wh'] - m.predict_proba(X(b, k))[:, 1]; print(f'unseen games, MLB less the model, points ({n}): by strikes', st(r, b), '| by type', ' '.join('%s %+.1f' % (T[t], 100 * r[b['t'] == t].mean()) for t in range(8)))
    m = trees(M); print('each year less the model of 2024-25 at like places, by strikes, and the same less its own mean (se about %.2f)' % (100 * (.25 * .75 / 110000) ** .5))
    for y in range(2021, 2027): d = swings([y]); r = d['wh'] - m.predict_proba(X(d))[:, 1]; print(' ', y, st(r, d), '|', st(r - r.mean(), d), '| plain whiffs', st(d['wh'] * 1., d, '%5.2f'))
else:
    m = trees(M); u = np.round(np.arange(-3.5, 3.501, .05), 3); z = np.round(np.arange(-3, 3.001, .05), 3); U, Z, C, Y = [x.ravel() for x in np.meshgrid(u, z, np.arange(12), np.arange(8), indexing='ij')]; q = np.concatenate([m.predict_proba(np.column_stack([U[i:i + 400000], abs(Z[i:i + 400000]) - .95, Z[i:i + 400000] > 0, C[i:i + 400000], Y[i:i + 400000]]))[:, 1] for i in range(0, len(U), 400000)]).reshape(len(u), len(z), 12, 8).transpose(2, 3, 0, 1); np.savez_compressed(OUT + 'surfw.npz', p=np.round(q * 1000).astype('u2'))
    zz = np.where(M['h'] > .5, 1, -1) * (M['v'] + .95); i, j = np.clip(np.round((M['u'] + 3.5) / .05), 0, 140).astype(int), np.clip(np.round((zz + 3) / .05), 0, 120).astype(int); r = M['wh'] - q[M['c'], M['t'], i, j]; print(os.path.getsize(OUT + 'surfw.npz'), 'bytes; MLB less the table, by strikes', st(r, M))
    g, n = np.unique(M['gm'], return_inverse=True); n = (n * 3 + M['s']); s = np.bincount(n, r, len(g) * 3).reshape(-1, 3); c = np.bincount(n, minlength=len(g) * 3).reshape(-1, 3); W = np.random.default_rng(1).multinomial(len(g), np.ones(len(g)) / len(g), 400); b = 100 * (W @ s) / (W @ c)
    o = dict(swings=np.bincount(M['s'], minlength=3).tolist(), plain=[round(100 * M['wh'][M['s'] == k].mean(), 3) for k in range(3)], se=b.std(0).round(3).tolist()); json.dump(o, open(OUT + 'mlbw.json', 'w')); print(o)
