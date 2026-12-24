# Shared by the second reader's scripts. Ours: a season's .rec (r24-04b5/reader/rec.js), zone 1.6 to 3.5 ft. MLB: mine.npz (../reader/mine.py). Both get u (feet toward the batter), a, v, e (feet past the side, the top or bottom, the nearer), hz (height scaled to our zone), az (Savant's five attack zones), cl (fastball, breaking, off-speed).
import sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); S = os.environ['SCR']; sys.path.append(S + '/site'); T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']; RB = 1.45 / 12; HW = .83; CL = np.array([0, 0, 0, 1, 1, 1, 2, 2])
RT = np.dtype([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('sd','<f4'),('jl','<f4'),('pid','<u4'),('bid','<u4'),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('cs','u1'),('evt','u1'),('inn','u1')])
def place(d, bot, top):
    d['u'] = np.where(d['sl'], d['px'], -d['px']); d['a'] = abs(d['px']) - HW; d['v'] = np.maximum(bot - d['z'], d['z'] - top); d['e'] = np.maximum(d['a'], d['v']); d['off'] = d['e'] > 0; d['hz'] = 1.6 + 1.9 * (d['z'] - bot) / (top - bot); d['up'] = d['hz'] > 2.55
    r = np.maximum(abs(d['px']) / (17 / 24 + RB), abs(d['z'] - (bot + top) / 2) / ((top - bot) / 2)); d['az'] = np.digitize(r, [.67, 1, 1.33, 2], right=True); d['cl'] = CL[d['t']]; d['same'] = d['sl'] == d['tl']; d['s'] = d['c'] % 3; d['b'] = d['c'] // 3; return d
def mlb(years):
    z = np.load(S + '/mine.npz'); m = np.isin(z['y'], years) & z['ok'] & (z['t'] < 8) & np.isfinite(z['px'] + z['z'] + z['top'] + z['bot']); d = {k: z[k][m] for k in z.files}; d['c'] = d['c'].astype(int); d['t'] = d['t'].astype(int); d['bid'] = d['bid'].astype('i8') * 10 + d['y'] - 2020; d['grp'] = d['gm']
    x = np.load(S + '/mlbx.npz'); d['evt'], d['sp'], d['hb'], d['ev'] = x['evt'][m], x['sp'][m], x['hbp'][m], x['ev'][m]; return place(d, d['bot'] - RB, d['top'] + RB)
def eng(arm, seeds):
    X = [np.fromfile(f'{S}/pit/{arm}-{s}.rec', RT) for s in seeds]; x = np.concatenate(X); d = {k: x[k] for k in RT.names}; f = d['f']; d['seed'] = np.repeat(seeds, [len(v) for v in X]); d['c'] = 3 * d['b'].astype(int) + d['s']; d['t'] = d['t'].astype(int)
    for k in ('sl', 'tl', 'cs'): d[k] = d[k] == 1
    for k, i in (('sw', 1), ('wh', 2), ('ip', 4), ('pa', 8), ('hb', 64)): d[k] = (f & i) > 0
    for k in ('bid', 'pid'): d[k] = d[k].astype('i8') + 10000 * (d['seed'] - 300)
    d['grp'] = d['seed']; return place(d, 1.6, 3.5)
def sub(d, m): return {k: v[m] for k, v in d.items() if isinstance(v, np.ndarray) and len(v) == len(m)}
def X(d, hand=0, scaled=0, count=1): return np.column_stack([d['u'], d['hz'] if scaled else np.where(d['up'], 1, -1) * (d['v'] + .95), d['t']] + ([d['c']] if count else []) + ([d['same']] if hand else []))
def trees(d, y, hand=0, scaled=0, count=1, n=130, w=None):
    from sklearn.ensemble import HistGradientBoostingClassifier as G
    return G(max_iter=n, learning_rate=.15, max_leaf_nodes=63, min_samples_leaf=120, l2_regularization=1, early_stopping=False, random_state=0, categorical_features=[2] + ([3] if count else [])).fit(X(d, hand, scaled, count), y, w)
def ladder(b, cell, two, y, w=None):                                        # the ladder's sum: within hitter x cell, two strikes less fewer (B3.js within, pooled)
    w = np.ones(len(y)) if w is None else w; k = b.astype('i8') * 100000 + cell; _, i = np.unique(k, return_inverse=True); n1 = np.bincount(i, w * two); n0 = np.bincount(i, w * ~two); s1 = np.bincount(i, w * two * y); s0 = np.bincount(i, w * ~two * y); g = (n1 > 0) & (n0 > 0); h = n1[g] * n0[g] / (n1[g] + n0[g]); return 100 * (h * (s1[g] / n1[g] - s0[g] / n0[g])).sum() / h.sum()
