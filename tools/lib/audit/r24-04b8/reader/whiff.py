# Whiffs a swing, ours less MLB's at the same places and types: by count and by place; then the count chain says what each mend is worth in strikeouts.
#   python3 whiff.py SITE_PACKAGES MINE.npz PIT_DIR SEEDS ARMS     (arithmetic; no season is played)
# MLB 2024-25, trees on the exact place (feet toward the batter from the middle, height scaled to the batter-season's own zone) and the type, without the count (A) or with it (B). Trained on MLB, read at our swings; tested on MLB's unseen games.
import sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); sys.path.append(sys.argv[1]); from lib8 import rec, T; from sklearn.ensemble import HistGradientBoostingClassifier as G
RB = 1.45 / 12; z = np.load(sys.argv[2]); m = np.isin(z['y'], (2024, 2025)) & z['ok'] & (z['t'] < 9) & np.isfinite(z['px'] + z['z'] + z['top']); M = {k: z[k][m] for k in z.files}; b, t = M['bot'] - RB, M['top'] + RB; M['z'] = 1.6 + 1.9 * (M['z'] - b) / (t - b); M['c'] = M['c'].astype(int)
def place(d): d['u'] = np.where(d['sl'], d['px'], -d['px']); d['a'] = abs(d['px']) - .83; d['v'] = np.maximum(1.6 - d['z'], d['z'] - 3.5); d['e'] = np.maximum(d['a'], d['v']); d['st'] = d['c'] % 3; return d
place(M); X = lambda d, c: np.column_stack([d['u'], d['z'], d['t'], d['sl'] == d['tl']] + ([d['c']] if c else [])); sub = lambda d, q: {k: v[q] for k, v in d.items()}
def fit(d, c): return G(max_iter=150, learning_rate=.12, max_leaf_nodes=48, min_samples_leaf=150, l2_regularization=1, early_stopping=False, random_state=0, categorical_features=[2] + ([4] if c else [])).fit(X(d, c), d['wh'])
S = sub(M, M['sw']); h = S['gm'] % 2 == 0; A, B = fit(S, 0), fit(S, 1); o = fit(sub(S, h), 1); u = sub(S, ~h); r = u['wh'] - o.predict_proba(X(u, 1))[:, 1]; print('test on unseen games, MLB less the model, points: by strikes', ' '.join('%+.2f' % (100 * r[u['st'] == s].mean()) for s in range(3)), ' off / in', ' '.join('%+.2f' % (100 * r[q].mean()) for q in (u['e'] > 0, u['e'] <= 0)))
r = S['wh'] - A.predict_proba(X(S, 0))[:, 1]; print('MLB alone: whiffs with s strikes less its own average at the same places and types', ' '.join('%+.2f' % (100 * r[S['st'] == s].mean()) for s in range(3)))
pl = lambda d: [('heart (0.4 ft in)', d['e'] < -.4), ('in, 0.4 to 0', (d['e'] >= -.4) & (d['e'] <= 0)), ('off, 0 to 0.3', (d['e'] > 0) & (d['e'] <= .3)), ('off, 0.3 to 0.8', (d['e'] > .3) & (d['e'] <= .8)), ('off, over 0.8', d['e'] > .8)]
sd = lambda d: [('inside edge', (d['a'] > -.3) & (d['u'] > 0) & (d['v'] < 0)), ('outside edge', (d['a'] > -.3) & (d['u'] < 0) & (d['v'] < 0)), ('low', d['z'] < 1.9), ('high', d['z'] > 3.2)]
def chain(P):                                                          # P[c]: ball (walk at three), called strike, whiff, foul, in play, hit; strikeouts looking, swinging, walks a batter, %
    n = np.zeros(12); n[0] = 1; kl = ks = bb = 0; w = np.zeros(12)
    for c in [0, 1, 3, 2, 4, 6, 5, 7, 9, 8, 10, 11]:
        b_, s_ = divmod(c, 3); q = P[c]; f = n[c] / (1 - q[3]) if s_ == 2 else n[c]; w[c] = f
        if s_ == 2: kl += f * q[1]; ks += f * q[2]
        else: n[c + 1] += f * (q[1] + q[2] + q[3])
        if b_ == 3: bb += f * q[0]
        else: n[c + 3] += f * q[0]
    return 100 * kl, 100 * ks, 100 * bb
def probs(d, wh): g = lambda v: np.bincount(d['c'], v, 12) / np.bincount(d['c'], minlength=12); sw = d['sw']; con = sw & ~d['wh']; fo = np.bincount(d['c'], con & ~d['ip'], 12) / np.bincount(d['c'], con, 12); w = g(np.where(sw, wh, 0)); q = g(sw * 1.) - w; cs = g(d['cs'] * 1.); hb = g(d['hb'] * 1.) if 'hb' in d else 0; return np.array([1 - g(sw * 1.) - cs - hb, cs, w, q * fo, q * (1 - fo), hb + 0 * w]).T
M['hb'] = np.zeros(len(M['c']), bool); print('the chain on MLB itself: looking %.2f swinging %.2f walks %.2f' % chain(probs(M, M['wh'] * 1.)))
sds = [int(x) for x in sys.argv[4].split(',')]
for arm in sys.argv[5].split(','):
    E = place(rec(sys.argv[3], arm, [s for s in sds if os.path.exists(f'{sys.argv[3]}/{arm}-{s}.s8.json')])); q = E['sw']; W = sub({k: E[k] for k in ('u', 'z', 't', 'sl', 'tl', 'c', 'wh', 'st', 'e', 'a', 'v', 'pid', 'bid', 'sd', 'ip', 'sp')}, q); pA, pB = A.predict_proba(X(W, 0))[:, 1], B.predict_proba(X(W, 1))[:, 1]; w = W['wh'] * 1.; print(f'\n== {arm}, {len(set(E["seed"]))} seasons. Whiffs a swing, ours / MLB at the same places, types and counts')
    for n_, qs in (('strikes', [(str(s), W['st'] == s) for s in range(3)]), ('place', pl(W)), ('side', sd(W)), ('type', [(T[k], W['t'] == k) for k in range(8)])):
        for k, x in qs: print(f'  {n_:8s}{k:18s} share {100 * x.mean():5.1f} %  {100 * w[x].mean():5.2f} / {100 * pB[x].mean():5.2f} ({100 * (w - pB)[x].mean():+5.2f})   two strikes ({100 * (w - pB)[x & (W["st"] == 2)].mean():+5.2f})')
    print('  two strikes by count', ' '.join('%d-2 %+.2f' % (b, 100 * (w - pB)[W['c'] == 3 * b + 2].mean()) for b in range(4)))
    full = np.zeros(len(q)); base = chain(probs(E, E['wh'] * 1.)); print('  chain: as played     looking %.2f swinging %.2f walks %.2f' % base)
    # what each mend would do: every swing's own chance is not known, so a mend moves the average of its cell: by strikes alone; by place and type with each strike count's level kept; both
    fl = lambda v: (full.__setitem__(slice(None), 0), full.__setitem__(q, v), full.copy())[2]; cell = lambda *k: np.unique(np.stack(k, 1), axis=0, return_inverse=True)[1].ravel(); avg = lambda i, v: (np.bincount(i, v) / np.bincount(i))[i]
    print('  chain: whiffs by strikes at MLB\'s, places as ours        looking %.2f swinging %.2f walks %.2f' % chain(probs(E, fl(w + avg(W['st'].astype(int), pB - w)))))
    uu = np.clip(np.round(W['u'] / .25), -8, 8), np.clip(np.round(W['z'] / .25), 0, 20); i = cell(uu[0], uu[1], W['t']); pl_ = w + avg(i, pA - w); print('  chain: whiffs by place and type at MLB\'s, count-blind      looking %.2f swinging %.2f walks %.2f' % chain(probs(E, fl(pl_))))
    lv = pl_ + (w - pl_).mean(); print('  chain: the same, the total whiff rate held at ours        looking %.2f swinging %.2f walks %.2f' % chain(probs(E, fl(lv))))
    print('  chain: whiffs by place, type and count at MLB\'s           looking %.2f swinging %.2f walks %.2f' % chain(probs(E, fl(pB))))
    PM, PE = probs(M, M['wh'] * 1.), probs(E, E['wh'] * 1.); con = lambda P: P[:, 3] / (P[:, 3] + P[:, 4]); PF = PE.copy(); s = PE[:, 3] + PE[:, 4]; PF[:, 3], PF[:, 4] = s * con(PM), s * (1 - con(PM)); print('  fouls a contact by count, ours / MLB:', ' '.join('%d-%d %.1f/%.1f' % (c // 3, c % 3, 100 * con(PE)[c], 100 * con(PM)[c]) for c in range(12)), '\n  chain: fouls at MLB\'s share    looking %.2f swinging %.2f walks %.2f' % chain(PF))
