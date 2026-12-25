# Where the bat's middle is and how wide its error is, by height and type: arithmetic on u1's own swings (each keeps its spread's parts and core), fitted to MLB's misses, fouls and the side fouled.   SCR=.. python3 fit21.py [OUT.json]
# Models add one thing at a time. fast: FF SI FC. slow: the rest. Every number is an engine lever, or one lever21.py adds.
from places21 import *; from scipy.stats import norm; from scipy.optimize import least_squares
O = gO(ours('u1')); M = gM(mlb()); la = np.nan_to_num(M['la']); hasla = M['foul'] & np.isfinite(M['la']); np.seterr(all='ignore'); MU = band(M, M['wh'], M['foul'], (hasla & (la > 30), hasla & ((la > 30) | (la < 0))))[3]
W0, W1 = lib9.want9(O); rs = np.random.default_rng(5).random(len(O["t"])) < float(os.environ.get("PART", .4)); P = {k: v[rs] for k, v in lib9.places(O).items()}; d = {k: v[rs] for k, v in O.items() if isinstance(v, np.ndarray)}; W0, W1 = W0[rs], W1[rs]; t = d['t']; F = t < 3
A = d['kk'] * d['short'] * d['eff']; h, z, ax = d['z'] - 2.55, d['z'], abs(d['px']) - .83; mid = 2.55; BASE = dict(at=[-.9385] * 2, ht=[1.1792] * 2, rise=.0374, inn=[-.9622] * 2, out=[-.6484] * 2, up=[-.5483] * 2, low=[-.3647] * 2, chase=[1., 1.], csd=[1., 1.], sur=1., reach=[1.] * 8, core=[1.] * 8, bow=[0., 0.])
f2 = lambda v: np.where(F, v[0], v[1]); me = lambda p: f2(p['at']) - f2(p['ht']) * h - p['rise'] * (d['ivb'] - 8) - f2(p['bow']) * h * abs(h); M0 = me(BASE)
def prob(p):
    a = ax + np.where(d['in_'] > 0, f2(p['inn']), f2(p['out'])); up = z > 2.55; b = np.maximum(1.6 - z, z - 3.5) + np.where(up, f2(p['up']), f2(p['low'])); r = 2.5179; e = np.where((a > -r) & (b > -r), np.hypot(a + r, b + r) - r, np.maximum(a, b)); loc = 2.4 * np.maximum(0, e + .8) + 3 * d['ch'] * f2(p['chase']) * np.maximum(0, e)
    s = A * np.sqrt((d['csd'] * f2(p['csd'])) ** 2 + (d['mm'] * loc) ** 2 + d['bb'] ** 2); m = (d['mean'] - M0) * np.where(F, 1, p['sur']) + me(p); R = d['r0'] * np.array(p['reach'])[t]; C = np.minimum(R, d['core9'] * np.array(p['reach'])[t] * np.array(p['core'])[t]); c = lambda x: norm.cdf((x - m) / s); lo, hi, cl, ch = c(-R), c(R), c(-C), c(C); return 1 - hi + lo, cl - lo, hi - ch, ch - cl
core = abs(d['raw']) <= d['core']; side = d['foul'] & core; cell = t * 8 + d['k']; cel5 = cell * 5 + np.digitize(d['in_'], [-.83, -.4, .4, .83]); pl = d['plate']; n = np.bincount(cell, minlength=64); sh = lambda m: (np.bincount(cel5[side & m], minlength=320) / np.maximum(1, np.bincount(cel5[core & ~d['wh']], minlength=320)))[cel5]; sf, su, so = sh(side), sh(d['la'] > 30), sh(d['la'] < 0)   # fair-core balls that leave past the lines, by type, height and side of the plate
np8 = np.bincount(cell[pl], minlength=64).reshape(8, 8); bc = lambda v: np.bincount(cell[pl], v[pl], minlength=64).reshape(8, 8); PK = [k for k in PL]; good = np8 >= 250
def tables(p):
    ms, u, o, f = prob(p); con = 1 - ms; fo = u + o + f * sf; un, ov = u + f * su, o + f * so; T1 = 100 * bc(ms - W0) / np8; T2 = 100 * bc(fo - con * W1) / bc(con); T3 = 100 * bc(un) / bc(un + ov) - MU; pm = [[100 * (ms - W0)[P[k] & g].mean() for k in PK] for g in (F, ~F)]; pf = [[100 * ((fo - con * W1)[P[k] & g].sum() / con[P[k] & g].sum()) for k in PK] for g in (F, ~F)]; return T1, T2, T3, np.array(pm), np.array(pf), ms, fo, con
wt = np.where(good, np.sqrt(np8 / np8.sum()), 0); wp = np.array([[np.sqrt((P[k] & g).mean()) for k in PK] for g in (F, ~F)]); ok3 = good & np.isfinite(MU)
def loss(p, x=None): T1, T2, T3, pm, pf, *_ = tables(p); return np.concatenate([(T1 * (wt + .02 * good)).ravel(), .7 * (T2 * (wt + .02 * good)).ravel(), .35 * np.where(ok3, np.nan_to_num(T3), 0).ravel() * wt.ravel(), (pm * (wp + .03)).ravel(), .5 * (pf * (wp + .03)).ravel()])
FREE = [('u1 as it is', []), ('the middle: one slope for all', ['at1', 'ht1', 'rise']), ('the middle: fast and slow apart', ['at', 'ht', 'rise']), ('and how far an unread slow pitch fools the bat', ['sur']), ('and the edges high and low, fast and slow apart', ['up', 'low']), ('and inside, outside, the chase and the calm spread', ['inn', 'out', 'chase', 'csd']), ('and reach and fair core, each type', ['reach', 'core'])]
def put(names, x):
    p = json.loads(json.dumps(BASE)); i = 0
    for k in names:
        if k in ('at1', 'ht1'): p[k[:2]] = [x[i]] * 2; i += 1
        elif isinstance(p[k], list): n_ = len(p[k]); p[k] = list(x[i:i + n_]); i += n_
        else: p[k] = x[i]; i += 1
    return p
def start(names, q): return np.concatenate([np.atleast_1d(q[k[:2]][0] if k in ('at1', 'ht1') else q[k]) for k in names]) if names else np.array([])
def show(nm, p):
    T1, T2, T3, pm, pf, ms, fo, con = tables(p); a = lambda T, m=good: np.average(abs(T[m]), weights=np8[m]); ty = [100 * (ms - W0)[t == i].mean() for i in range(8)]
    print(f'\n== {nm}\n   average gap, points: misses by type and height {a(T1):.2f} (worst {np.nanmax(abs(T1[good])):.1f}); fouls {a(T2):.2f}; side fouled {np.average(abs(T3[ok3]), weights=np8[ok3]):.1f}; misses by place, fast {np.average(abs(pm[0]), weights=wp[0]**2):.2f}, slow {np.average(abs(pm[1]), weights=wp[1]**2):.2f}; fouls by place, fast {np.average(abs(pf[0]), weights=wp[0]**2):.2f}, slow {np.average(abs(pf[1]), weights=wp[1]**2):.2f}; all misses {100*(ms-W0).mean():+.2f}, fouls {100*(fo-con*W1).mean():+.2f}')
    print('   four-seamers just inside the bottom %+.1f; slow pitches just inside the top %+.1f, just off it %+.1f; misses by type ' % (T1[0, 5], pm[1][PK.index('high, just in')], pm[1][PK.index('high, just off')]) + ' '.join(f'{T[i]} {v:+.1f}' for i, v in enumerate(ty)))
    print('   ' + '; '.join(f'{k} ' + (' '.join('%.3f' % y for y in v) if isinstance(v, list) else '%.4f' % v) for k, v in p.items() if v != BASE[k]))
    return T1, T2, T3, pm, pf
if __name__ == '__main__':
    print('check: misses by arithmetic %.2f, played %.2f; fouls %.2f, %.2f' % (100 * prob(BASE)[0].mean(), 100 * d['wh'].mean(), 100 * tables(BASE)[6].mean(), 100 * d['foul'].mean())); names, q, out = [], BASE, {}
    for nm, add in FREE:
        names = [k for k in names if k not in ('at1', 'ht1')] + [k for k in add if k not in names] if 'at' in add else names + add
        if names: x0 = start(names, q); r = least_squares(lambda x: np.concatenate([loss(put(names, x)), .15 * (x - start(names, BASE)) / np.maximum(.3, abs(x0))]), x0, diff_step=1e-3, max_nfev=12); q = put(names, r.x)
        X = show(nm, q); out[nm] = q
    for lab, Tt in zip(('misses', 'fouls', 'side fouled'), X[:3]):
        print(f'\nlast model, ours less MLB, {lab}'); print(' ' * 13 + ' '.join('%11s' % b for b in BN)); [print('%-13s' % NAME[i] + ' '.join('%11.1f' % (Tt[i, k] if good[i, k] else np.nan) for k in range(8))) for i in range(8)]
    print('\nby place, last model: misses fast, slow; fouls fast, slow'); [print('  %-22s %+5.1f %+5.1f  | %+5.1f %+5.1f' % (k, X[3][0][i], X[3][1][i], X[4][0][i], X[4][1][i])) for i, k in enumerate(PK)]
    if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), indent=1)
