# The reader's own library: MLB's packs and the engine's .pit files as one kind of table; no step 4b3 script is used.
import numpy as np, glob, os
D = np.dtype([('x','<f4'),('z','<f4'),('pid','<u4'),('bid','<u4'),('t','u1'),('b','u1'),('s','u1'),('L','u1'),('TL','u1'),('f','u1'),('cs','u1'),('e','u1')])
HW, BOT, TOP, R = .83, 1.6, 3.5, 1.45 / 12; CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]; TY = ['FF','SI','FC','SL','ST','CU','CH','FS']; GRP = np.array([0,0,0,1,1,1,2,2])
WV = np.array([0, .7, .7, 0, .9, 1.25, 1.6, 2., 0, 0, 0, 0]); ENDS = np.array([0, 1, 3, 2, 0, 0, 0, 0, 5, 5, 0, 0])
def shape(d, bot, top):                                                # u: feet from the plate's middle toward the batter; dx, dz: feet past the side, past the top or bottom; v: height as a share of the zone
    d['u'] = np.where(d['L'], d['x'], -d['x']); d['dx'] = np.abs(d['x']) - HW; d['dz'] = np.maximum(bot - d['z'], d['z'] - top); d['v'] = (d['z'] - bot) / (top - bot); d['c'] = d['b'].astype(int) * 3 + d['s']; d['g'] = GRP[np.minimum(d['t'], 7)]
    d['sw'] = np.isin(d['o'], (2, 3, 4, 5)); d['miss'] = np.isin(d['o'], (2, 3)); d['tk'] = d['o'] <= 1; d['e'] = np.maximum(d['dx'], d['dz']); return d
def mlb(folder, years, pad=R, whole=False):                            # whole: every pitch of a plate appearance wOBA counts; else only pitches an engine could throw
    X = [np.load(f'{folder}/{y}.npz') for y in years]; d = {k: np.concatenate([z[k] for z in X]) for k in X[0].files}; d['x'], d['z'] = d.pop('px'), d.pop('pz')
    m = d['end'] < 4; m = m if whole else m & (d['o'] < 7) & (d['t'] < 9) & np.isfinite(d['x'] + d['z'] + d['top'] + d['bot']); d = {k: v[m] for k, v in d.items()}; return shape(d, d['bot'] - pad, d['top'] + pad)
def engine(folder, arm, seeds=range(104, 110)):
    out = []
    for k, s in enumerate(seeds):
        a = np.fromfile(f'{folder}/{arm}-{s}.pit', D); f = a['f']; sw, wh, ip, hb = f & 1, f & 2, f & 4, f & 64
        o = np.select([hb > 0, ip > 0, wh > 0, sw > 0, a['cs'] == 1], [6, 5, 2, 4, 1], 0).astype('u1'); last = (f & 8) > 0
        start = np.r_[True, last[:-1] | (a['bid'][1:] != a['bid'][:-1])]; pa = np.cumsum(start) - 1; n = pa[-1] + 1; ev = np.zeros(n, int); ev[pa[last]] = a['e'][last]
        whole = np.zeros(n, bool); whole[pa[last]] = True; m = whole[pa] & (ENDS[ev[pa]] < 5)
        out.append({'x': a['x'][m], 'z': a['z'][m], 't': a['t'][m], 'b': a['b'][m], 's': a['s'][m], 'L': a['L'][m] == 1, 'TL': a['TL'][m] == 1, 'pid': a['pid'][m], 'bid': a['bid'][m], 'o': o[m], 'last': last[m], 'pa': pa[m] + k * 10 ** 7, 'end': ENDS[ev[pa[m]]], 'w': WV[ev[pa[m]]], 'gm': np.full(m.sum(), k)})
    return shape({k: np.concatenate([x[k] for x in out]) for k in out[0]}, BOT, TOP)
def rate(y, m): return 100 * float(np.mean(y[m]))
def totals(d): l = d['last']; f = d['c'] == 0; return dict(bb=rate(d['end'] == 1, l), k=rate(d['end'] == 2, l), fps=100 - rate(np.isin(d['o'], (0, 6)), f), woba=1000 * d['w'][l].mean())
# like places: MLB's rate in the cell of each of the engine's pitches
XE = np.r_[-9, np.arange(-1.73, 1.75, .1), 9]; VE = np.r_[-9, -.45, -.3, -.2, -.14, -.09, -.045, 0, .045, .09, .14, .25, .5, .75, .86, .91, .955, 1, 1.045, 1.09, 1.14, 1.2, 1.3, 1.45, 9]
def cell(d): return (np.searchsorted(XE, d['u']) * 40 + np.searchsorted(VE, d['v'])) * 3 + d['g']
def like(M, E, y, mm, em, prior=12):                                  # y(d): the outcome; mm, em: which pitches count; gives MLB's rate at each of the engine's pitches
    # Each cell x count: MLB's plain rate there, held by `prior` pitches of a guess: the cell's rate in all counts, moved on the log odds by its count's own amount in that band of distance.
    N = 40 * 40 * 3; cm, ce = cell(M)[mm], cell(E)[em]; ym = y(M)[mm].astype(float); xm, xe = M['c'][mm], E['c'][em]; band = lambda d, m: np.searchsorted([-.4, -.15, 0, .2, .5, .9], d['e'][m]); bm, be = xm * 7 + band(M, mm), xe * 7 + band(E, em)
    n = np.bincount(xm * N + cm, minlength=12 * N); k = np.bincount(xm * N + cm, ym, 12 * N); n0, k0 = np.bincount(cm, minlength=N), np.bincount(cm, ym, N); p0 = np.clip((k0 + ym.mean()) / (n0 + 1), 1e-4, 1 - 1e-4); lo = np.log(p0 / (1 - p0)); A = np.zeros(84); sg = lambda x: 1 / (1 + np.exp(-x)); kb = np.bincount(bm, ym, 84)
    for _ in range(12): p = sg(lo[cm] + A[bm]); A += np.clip((kb - np.bincount(bm, p, 84)) / (np.bincount(bm, p * (1 - p), 84) + 1), -2, 2)
    i = xe * N + ce; return (k[i] + prior * sg(lo[ce] + A[be])) / (n[i] + prior)
