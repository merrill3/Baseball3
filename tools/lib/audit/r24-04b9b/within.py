# Within one type: does a pitch that rises more get missed more up and less down? Thirds by rise, by speed, by approach angle against the usual at that height (dv: vaa less a line in height, and the same with speed held), over the plate; then slopes inside one pitcher (points of misses a unit, standard errors over games).
#   within.py mlb | ARM:SEEDS
from lib9b import *
q = sys.argv[1]; d = mlb() if q == 'mlb' else ours(q.split(':')[0], eval(f"range({q.split(':')[1].replace('-', ',')}+1)"))
if q != 'mlb': d['grp'] = d['grp'] * 10000 + d['gm']
d['pk'] = d['pid'].astype(np.int64) * 10 + (d['y'] - 2020 if 'y' in d else d['gm'] * 0)
G = [('top half off', [0, 1]), ('top in', [2]), ('mid up', [3]), ('mid low', [4]), ('bottom in', [5]), ('low half off', [6, 7])]
for t in (0, 1, 2, 3, 5, 6):
    x = sub(d, (d['t'] == t) & np.isfinite(d['ivb'] + d['vaa'] + d['spd'])); A = np.column_stack([np.ones(len(x['t'])), x['z'], x['z'] ** 2, x['px'], abs(x['px'])]); x['dv'] = x['vaa'] - A @ np.linalg.lstsq(A, x['vaa'], rcond=None)[0]; o = x['over']
    print('\n%s: rise %.1f (sd %.1f) in, speed %.1f (%.1f), flatter than usual sd %.2f deg; rise with speed r %.2f, rise with flatness %.2f' % (T[t], x['ivb'].mean(), x['ivb'].std(), x['spd'].mean(), x['spd'].std(), x['dv'].std(), np.corrcoef(x['ivb'], x['spd'])[0, 1], np.corrcoef(x['ivb'], x['dv'])[0, 1])); print('%-34s' % '' + ' '.join('%14s' % n for n, _ in G))
    for n in ('ivb', 'spd', 'dv'):
        e = np.quantile(x[n], [1 / 3, 2 / 3]); c = np.digitize(x[n], e)
        for w, l in (('wh', 'misses'), ('foul', 'fouls of contact')):
            for j in (0, 1, 2): print('%-9s%-17s%-8s' % (n, l, ('least', 'middle', 'most')[j]) + ' '.join('%7.1f (%4.1f)' % rate(100 * x[w], x['grp'], o & (c == j) & np.isin(x['k'], k) & (~x['wh'] if w == 'foul' else True)) for _, k in G))
    # inside a pitcher: rise, speed and flatness each less his own mean at that type, together in one line a band; height, place across and strikes held
    _, i = np.unique(x['pk'], return_inverse=True); n = np.bincount(i); D = lambda v: v - (np.bincount(i, v) / n)[i]; R = np.column_stack([D(x['ivb']), D(x['spd'])]); R2 = np.column_stack([R, D(x['dv'])])
    for w, l in (('wh', 'misses'), ('foul', 'fouls of contact')):
        for M, lab in ((np.column_stack([x['ivb'] - x['ivb'].mean(), x['spd'] - x['spd'].mean()]), ('all: per in', 'all: per mph')), (R, ('own: per in', 'own: per mph'))):
            out = [[], []]
            for _, k in G:
                m = o & np.isin(x['k'], k) & (~x['wh'] if w == 'foul' else True); s = np.eye(3)[x['s'][m]]; X = np.column_stack([M[m], s, x['h'][m], x['h'][m] ** 2, x['u'][m], x['u'][m] ** 2]); y = 100. * x[w][m]
                if m.sum() < 400: [z.append((np.nan, np.nan)) for z in out]; continue
                V = np.linalg.pinv(X.T @ X); b = V @ X.T @ y; _, g = np.unique(x['grp'][m], return_inverse=True); E = X * (y - X @ b)[:, None]; C = np.zeros((g.max() + 1, X.shape[1])); np.add.at(C, g, E); se = np.sqrt(np.diag(V @ (C.T @ C) @ V)); [z.append((b[a], se[a])) for a, z in enumerate(out)]
            for a, z in zip(lab, out): print('%-17s%-17s' % (l, a) + ' '.join('%+7.2f (%.2f)' % r for r in z))
