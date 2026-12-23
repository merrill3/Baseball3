# The second reader's own readings (state.md 473) of count.js's pitches, written without choice.js, fit.py or target.py's move().   python3 read.py HEAD_PREFIX BUILD_PREFIX SEEDS...
import json, os, sys, numpy as np
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; hp, bp, *seeds = sys.argv[1:]
rat = json.load(open(A + '/r24-02/out/part4.json'))['ratio']; pick = json.load(open(A + '/r24-02/out/front.json'))['choice_ratio']
M = {(i, s, c): np.exp(rat[k][pick[k]['seasons']]['logratio']['est']) for i, t in enumerate(T) for s, sn in enumerate(('same', 'opp')) for c in range(12) for k in [f'{t}|{sn}|{c//3}-{c%3}']}
ZMLB = [54.4, 45.5, 32.4, 55.7, 50.5, 38.2, 59.5, 56.8, 47.1, 63.2, 62.2, 58.9]; OPP = {'R': .5131, 'L': .6925}   # zone %: tune.js's note on CPU.pitch.zone, MLB 2024-25
def load(p):
    x = np.fromfile(p + '.bin', np.uint8).reshape(-1, 10).astype(int); return dict(u=x[:, 0] + 256 * x[:, 1], t=x[:, 2], side=x[:, 3], c=x[:, 4], on=x[:, 5], tto=x[:, 6], z=x[:, 7], sw=x[:, 8] & 1, wh=x[:, 8] >> 1, bb=x[:, 9]), json.load(open(p + '.json'))['pit']
for arm, pre in (('head', hp), ('build', bp)):
    D = [load(f'{pre}-{s}') for s in seeds]; off = {k: [] for k in ('all', 'R', 'L', 'SP', 'RP', 'unweighted')}; tot = {}
    print('==', arm, ''.join(seeds and [' '.join(seeds)]))
    for key in off:
        miss = np.zeros((8, 2, 12)); allp = 0
        for d, pit in D:
            hand = {h: np.array([p['throws'] == h for p in pit]) for h in 'RL'}; w = np.ones(len(d['u']))
            if key != 'unweighted':
                for h in 'RL':
                    m = hand[h][d['u']]; o = d['side'][m].mean(); w[m] = np.where(d['side'][m] == 1, OPP[h] / o, (1 - OPP[h]) / (1 - o))
            rel = np.array([p['relief'] for p in pit])
            for u in np.unique(d['u']):
                m = d['u'] == u
                if m.sum() < 300 or (key in 'RL' and not hand[key][u]) or (key == 'SP' and rel[u]) or (key == 'RP' and not rel[u]): continue
                t, s, c, ww = d['t'][m], d['side'][m], d['c'][m], w[m]; n = np.zeros((2, 12)); np.add.at(n, (s, c), ww)
                for i in np.unique(t):
                    k = t == i
                    if k.mean() < .03: continue
                    seen = np.zeros((2, 12)); np.add.at(seen, (s[k], c[k]), ww[k]); own = ww[k].sum() / ww.sum()
                    miss[i] += seen - n * own * np.array([[M[i, a, b] for b in range(12)] for a in (0, 1)]); allp += ww[k].sum()
        off[key] = 100 * np.abs(miss).sum() / allp
    print('off MLB\'s table, %:', {k: round(v, 2) for k, v in off.items()})
    cat = {k: np.concatenate([d[k] for d, _ in D]) for k in D[0][0]}; U = np.concatenate([d['u'] + 5000 * i for i, (d, _) in enumerate(D)]); f = cat['t'] < 3
    print('same / other side, %:', {T[i]: (round(100 * (cat['t'][cat['side'] == 0] == i).mean(), 1), round(100 * (cat['t'][cat['side'] == 1] == i).mean(), 1)) for i in (6, 1, 4)})
    cell = U * 24 + cat['side'] * 12 + cat['c']
    def within(a, b, big=0):   # fastballs in a less in b, inside each pitcher, side and count
        n = np.bincount(U); ok = n[U] >= big; q = cell.max() + 1; g = lambda m, w=None: np.bincount(cell[m & ok], None if w is None else w[m & ok], q); na, nb = g(a), g(b); k = (na > 0) & (nb > 0); w = na[k] * nb[k] / (na[k] + nb[k]); return 100 * (w * (g(a, f)[k] / na[k] - g(b, f)[k] / nb[k])).sum() / w.sum()
    print('fastballs: runner on 2nd/3rd less empty %.2f, 1st only less empty %.2f; 2nd time %.2f, 3rd %.2f' % (within(cat['on'] == 2, cat['on'] == 0, 900), within(cat['on'] == 1, cat['on'] == 0, 900), within(cat['tto'] == 2, cat['tto'] == 1, 300), within(cat['tto'] == 3, cat['tto'] == 1, 300)))
    print('zone % by count less MLB\'s:', [round(100 * cat['z'][cat['c'] == c].mean() - ZMLB[c], 1) for c in range(12)], 'all', round(100 * cat['z'].mean(), 2), '; fastballs %', [round(100 * f[cat['c'] == c].mean()) for c in range(12)])
    n = np.bincount(cat['c'], minlength=12) / len(U); print('zone % at one set of counts (MLB\'s by count, this arm\'s counts):', round(float((n * [100 * cat['z'][cat['c'] == c].mean() for c in range(12)]).sum()), 2), 'against', round(float((n * ZMLB).sum()), 2), '; share of pitches with 3 balls %.2f' % (100 * n[9:].sum()))
    r = np.concatenate([np.array([p['relief'] for p in pit])[d['u']] for d, pit in D]); print('relief-role pitches as a game\'s first pitcher: %.2f %%' % (100 * (r & (cat['tto'] > 0)).mean()))
