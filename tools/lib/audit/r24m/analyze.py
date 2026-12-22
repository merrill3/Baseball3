#!/usr/bin/env python3
# R2.4m's reads (fork.md). python3 -I analyze.py UNITS.json SPINDIR PART [--v3]
# PART: 1, 2 (with 3.3a item 7's three reads), 3 (v2 = 2024-26; --v3 adds 2021-23, the deciding read), 4 (needs out/engine-*.json).
# Writes out/part<PART>.json (rounded summaries) and prints the tables. Intervals: 95 % bootstrap over pitchers, 1,000 draws.
import csv, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TYPES = 'FF SI FC SL ST CU CH FS'.split()
YEARS = range(2021, 2027)
DRAWS = 1000
UNITS, SPIN, PART = sys.argv[1], sys.argv[2], sys.argv[3]


def load():
    C = json.load(open(UNITS))
    rows = []
    for y in YEARS:
        for r in csv.DictReader(open(os.path.join(SPIN, f'sd_{y}.csv'), encoding='utf-8-sig')):
            t = r['api_pitch_type']
            c = C.get(f"{y}|{r['player_id']}|{t}")
            if t not in TYPES or c is None:
                continue
            try:
                meas, mov = float(r['hawkeye_measured']), float(r['movement_inferred'])
                act, spin, spd = float(r['active_spin']), float(r['spin_rate']), float(r['release_speed'])
                if int(r['n_pitches']) < 50:
                    continue
            except ValueError:
                continue
            ang = (mov - meas + 180) % 360 - 180
            if r['pitch_hand'] == 'L':
                ang = -ang
            size = math.hypot(c['ivb'], c['hb'])
            rows.append(dict(y=y, pid=r['player_id'], t=t, ang=ang, across=size * math.sin(math.radians(ang)),
                             along=size * math.cos(math.radians(ang)), act=act, spin=spin,
                             S=act * spin * 2 * math.pi / 60 * (1.45 / 12) / (spd * 5280 / 3600),
                             v=c['v'], ivb=c['ivb'], hb=c['hb'], aa=c['aa'], vaa=c['vaa'], sw=c['sw'],
                             wh=100 * c['wh'] / c['sw'] if c['sw'] else None))
    return rows


def arr(rows, f):
    return np.array([f(r) if callable(f) else r[f] for r in rows], float)


def demean(M, groups):
    M = np.array(M, float)
    g = np.unique(groups, return_inverse=True)[1]
    out = M.copy()
    for k in range(g.max() + 1):
        out[g == k] -= M[g == k].mean(axis=0)
    return out


def resid(y, Z, w):
    X = np.column_stack([np.ones(len(y)), Z])
    s = np.sqrt(w)
    Y = y if y.ndim == 2 else y[:, None]
    b = np.linalg.lstsq(X * s[:, None], Y * s[:, None], rcond=None)[0]
    out = Y - X @ b
    return out if y.ndim == 2 else out[:, 0]


def corr(a, b, w):
    a = a - np.average(a, weights=w)
    b = b - np.average(b, weights=w)
    return float(np.sum(w * a * b) / math.sqrt(np.sum(w * a * a) * np.sum(w * b * b)))


def boot(ids, stat, seed=20261222):
    """stat(w) -> float or list; w = each row's weight. Returns (point, lo, hi) arrays."""
    u, inv = np.unique(ids, return_inverse=True)
    rng = np.random.default_rng(seed)
    point = np.atleast_1d(np.array(stat(np.ones(len(ids))), float))
    D = np.empty((DRAWS, len(point)))
    for i in range(DRAWS):
        w = np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u))[inv].astype(float)
        keep = w > 0
        full = np.zeros(len(ids))
        full[keep] = w[keep]
        D[i] = np.atleast_1d(stat(full))
    lo, hi = np.nanpercentile(D, [2.5, 97.5], axis=0)
    return point, lo, hi


def ci(t, d=2):
    p, lo, hi = (float(np.ravel(v)[0]) for v in t)
    return [round(float(p), d), round(float(lo), d), round(float(hi), d)]


def show(c, d=2):
    return f'{c[0]:.{d}f} [{c[1]:.{d}f}, {c[2]:.{d}f}]'


def wquant(x, w, q):
    o = np.argsort(x)
    c = np.cumsum(w[o])
    return float(x[o][min(np.searchsorted(c, q * c[-1]), len(x) - 1)])


def wsd(x, w):
    m = np.average(x, weights=w)
    return math.sqrt(np.average((x - m) ** 2, weights=w))


# ---- part 1 ----
def part1_resid(rows):
    """Adds r['dAcross'] (season-demeaned) and r['res'] (residual after active spin, arm angle, its square, velocity)."""
    for t in TYPES:
        R = [r for r in rows if r['t'] == t and r['aa'] is not None]
        g = arr(R, 'y')
        M = demean(np.column_stack([arr(R, 'across'), arr(R, 'act'), arr(R, 'aa'), arr(R, 'aa') ** 2, arr(R, 'v')]), g)
        e = resid(M[:, 0], M[:, 1:], np.ones(len(R)))
        for r, d, x in zip(R, M[:, 0], e):
            r['dAcross'], r['res'] = float(d), float(x)


def pairs(rows, t, gap, key):
    by = {(r['pid'], r['y']): r for r in rows if r['t'] == t and key in r}
    P = [(r, by[(p, y + gap)]) for (p, y), r in by.items() if (p, y + gap) in by]
    return P


def yy(P, key):
    a = arr([p[0] for p in P], key)
    b = arr([p[1] for p in P], key)
    c = ci(boot(np.array([p[0]['pid'] for p in P]), lambda w: corr(a, b, w)))
    return dict(n=len(P), pitchers=len({p[0]['pid'] for p in P}), r=c)


def part1(rows):
    part1_resid(rows)
    out = {}
    for t in TYPES:
        R = [r for r in rows if r['t'] == t and r['aa'] is not None]
        ids = np.array([r['pid'] for r in R])
        o = dict(units=len(R), pitchers=len(set(ids)))
        for nm, k in (('angle', 'ang'), ('inches', 'across')):
            x = arr(R, k)
            p, lo, hi = boot(ids, lambda w: [np.average(x, weights=w), wsd(x, w), wquant(x, w, .1), wquant(x, w, .9)])
            o[nm] = {s: [round(float(p[i]), 2), round(float(lo[i]), 2), round(float(hi[i]), 2)] for i, s in enumerate(['mean', 'sd', 'p10', 'p90'])}
        e = arr(R, 'res')
        o['residSD'] = ci(boot(ids, lambda w: wsd(e, w)))
        o['deSD'] = round(float(np.std(arr(R, 'dAcross'))), 2)
        o['r2'] = round(1 - float(np.var(e) / np.var(arr(R, 'dAcross'))), 2)
        for lab, sub in (('all', rows), ('v2', [r for r in rows if r['y'] >= 2024])):
            o[lab] = {f'{k}{g}': yy(pairs(sub, t, g, k), k) for k in ('dAcross', 'res') for g in (1, 3) if pairs(sub, t, g, k)}
        out[t] = o
        a = o['all']
        print(f"{t} units {o['units']} pitchers {o['pitchers']} | angle mean {show(o['angle']['mean'],1)} sd {o['angle']['sd'][0]} p10/p90 {o['angle']['p10'][0]}/{o['angle']['p90'][0]}"
              f" | in mean {show(o['inches']['mean'])} sd {show(o['inches']['sd'])} p10/p90 {o['inches']['p10'][0]}/{o['inches']['p90'][0]} | resid sd {show(o['residSD'])} R2 {o['r2']}")
        print('   y2y ' + '  '.join(f"{k} n={v['n']} {show(v['r'])}" for k, v in a.items()))
        print('   y2y 2024-26 ' + '  '.join(f"{k} n={v['n']} {show(v['r'])}" for k, v in o['v2'].items()))
    return out


# ---- part 2 and 3.3a item 7 ----
def fit_curve(R, per_type):
    S, y = arr(R, 'S'), arr(R, 'along')
    T = np.array([r['t'] for r in R])

    def solve(s0):
        f = S / (S + s0)
        if per_type:
            K = {t: float(np.dot(f[T == t], y[T == t]) / np.dot(f[T == t], f[T == t])) for t in TYPES}
            pred = f * np.array([K[t] for t in T])
        else:
            K = float(np.dot(f, y) / np.dot(f, f))
            pred = K * f
        return float(np.sum((y - pred) ** 2)), K

    grid = np.concatenate([np.linspace(0, .5, 501), np.geomspace(.5, 1000, 400)[1:]])  # top end = the linear limit
    s0 = min(grid, key=lambda s: solve(s)[0])
    for step in (1e-3, 1e-4, 1e-5) if s0 < .5 else ():
        s0 = min(np.arange(max(0, s0 - 10 * step), s0 + 10 * step, step), key=lambda s: solve(s)[0])
    return float(s0), solve(s0)[1]


def predict(R, s0, K):
    return np.array([(K[r['t']] if isinstance(K, dict) else K) * r['S'] / (r['S'] + s0) for r in R])


def part2(rows):
    part1_resid(rows)
    fit = [r for r in rows if r['y'] in (2024, 2025)]
    read = [r for r in rows if r['y'] == 2026]
    base = fit_curve(fit, False)
    fac = fit_curve(fit, True)
    out = dict(fitUnits=len(fit), readUnits=len(read), one=dict(s0=base[0], K=base[1]),
               per=dict(s0=fac[0], K=fac[1], factor={t: fac[1][t] / base[1] for t in TYPES}))
    print(f"one curve: K {base[1]:.3f} s0 {base[0]:.4f} | per type: s0 {fac[0]:.4f} K " + ' '.join(f"{t} {fac[1][t]:.2f}" for t in TYPES))
    # Added after the first run (s0 came out near 10-14 against S of about 0.2): the curve against its linear limit, and each
    # type's slope. factor = slope ratio (K_t / s0_per) / (K / s0_one): K_t / K alone mixes two different s0.
    S, yfit = arr(fit, 'S'), arr(fit, 'along')
    Sr, yr = arr(read, 'S'), arr(read, 'along')
    lin = float(np.dot(S, yfit) / np.dot(S, S))
    out['linear'] = dict(k=lin, r2read=round(1 - float(np.sum((yr - lin * Sr) ** 2) / np.sum((yr - yr.mean()) ** 2)), 4),
                         sseRatioFit=float(np.sum((yfit - predict(fit, *base)) ** 2) / np.sum((yfit - lin * S) ** 2)))
    out['per']['slope'] = {t: fac[1][t] / fac[0] for t in TYPES}
    out['per']['factor'] = {t: fac[1][t] / fac[0] / (base[1] / base[0]) for t in TYPES}
    out['meanS'] = {t: round(float(np.mean([r['S'] for r in rows if r['t'] == t])), 4) for t in TYPES}
    print(f"linear limit: k {lin:.1f} R2 2026 {out['linear']['r2read']} SSE curve/linear on the fit {out['linear']['sseRatioFit']:.4f} | one slope K/s0 {base[1]/base[0]:.1f}")
    print('per-type slope K_t/s0 ' + ' '.join(f"{t} {out['per']['slope'][t]:.1f} (x{out['per']['factor'][t]:.3f}, mean S {out['meanS'][t]})" for t in TYPES))
    for lab, (s0, K) in (('one', base), ('per', fac)):
        e = arr(read, 'along') - predict(read, s0, K)
        y = arr(read, 'along')
        r2 = 1 - float(np.sum(e ** 2) / np.sum((y - y.mean()) ** 2))
        o = dict(r2=round(r2, 3), types={})
        for t in TYPES:
            i = np.array([r['t'] == t for r in read])
            ids = np.array([r['pid'] for r in read])[i]
            x = e[i]
            o['types'][t] = dict(n=int(i.sum()), mean=ci(boot(ids, lambda w: np.average(x, weights=w))), sd=ci(boot(ids, lambda w: wsd(x, w))))
        out[lab + '2026'] = o
        print(f"2026 {lab}: R2 {r2:.3f} | " + ' | '.join(f"{t} n={v['n']} mean {show(v['mean'])} sd {v['sd'][0]:.2f}" for t, v in o['types'].items()))
    # item 7: the along residual's year-to-year r (both curves, season-demeaned within type)
    out['alongYY'] = {}
    for lab, (s0, K) in (('one', base), ('per', fac)):
        e = arr(rows, 'along') - predict(rows, s0, K)
        d = demean(e[:, None], np.array([f"{r['t']}{r['y']}" for r in rows]))[:, 0]
        for r, x in zip(rows, d):
            r['aRes' + lab] = float(x)
        out['alongYY'][lab] = {t: yy(pairs(rows, t, 1, 'aRes' + lab), 'aRes' + lab) for t in TYPES}
        print(f'along residual y2y ({lab}): ' + '  '.join(f"{t} n={v['n']} {show(v['r'])}" for t, v in out['alongYY'][lab].items()))
    # item 7: the same pitcher's seam part between types
    by = {}
    for r in rows:
        if 'res' in r:
            by.setdefault((r['pid'], r['y']), {})[r['t']] = r['res']
    out['between'] = {}
    for i, a in enumerate(TYPES):
        for b in TYPES[i + 1:]:
            P = [(k[0], d[a], d[b]) for k, d in by.items() if a in d and b in d]
            x, y = np.array([p[1] for p in P]), np.array([p[2] for p in P])
            c = ci(boot(np.array([p[0] for p in P]), lambda w: corr(x, y, w)))
            out['between'][a + '-' + b] = dict(n=len(P), pitchers=len({p[0] for p in P}), r=c)
    print('between types (residual seam inches): ' + '  '.join(f"{k} n={v['n']} {show(v['r'])}" for k, v in out['between'].items()))
    # item 7: seam inches with active spin, spin rate and velocity, within type
    out['with'] = {}
    for t in TYPES:
        R = [r for r in rows if r['t'] == t and r['aa'] is not None]
        M = demean(np.column_stack([arr(R, k) for k in ('across', 'act', 'spin', 'v')]), arr(R, 'y'))
        ids = np.array([r['pid'] for r in R])
        out['with'][t] = {k: ci(boot(ids, lambda w: corr(M[:, 0], M[:, j], w))) for j, k in ((1, 'act'), (2, 'spin'), (3, 'velo'))}
        print(f"{t} seam inches with: " + '  '.join(f"{k} {show(v)}" for k, v in out['with'][t].items()))
    return out


# ---- part 3 ----
def whiff_read(R):
    g = arr(R, 'y')
    ivb, hb, aa, v, act = (arr(R, k) for k in ('ivb', 'hb', 'aa', 'v', 'act'))
    A = [v, ivb, hb, aa, aa ** 2, act]
    B = A + [ivb ** 2, hb ** 2, ivb * hb, ivb * aa, hb * aa]
    ids = np.array([r['pid'] for r in R])
    out = dict(n=len(R), pitchers=len(set(ids)))
    for lab, H in (('A', A), ('B', B)):
        M = demean(np.column_stack([arr(R, 'wh'), arr(R, 'across')] + H), g)
        Y, Z = M[:, :2], M[:, 2:]
        Z = Z / Z.std(axis=0)  # scale only; the fit is unchanged
        e = resid(Y, Z, np.ones(len(R)))

        def stat(w):
            E = resid(Y, Z, w)
            c = corr(E[:, 0], E[:, 1], w)
            slope = float(np.sum(w * E[:, 0] * E[:, 1]) / np.sum(w * E[:, 1] ** 2))
            return [c, slope]

        p, lo, hi = boot(ids, stat)
        out[lab] = dict(r=ci((p[0], lo[0], hi[0]), 3), slope=ci((p[1], lo[1], hi[1]), 3),
                        half=round(float((hi[0] - lo[0]) / 2), 3), r2across=round(1 - float(np.var(e[:, 1]) / np.var(Y[:, 1])), 3))
    return out


def part3(rows):
    sets = [('v2 2024-26', (2024, 2025, 2026))]
    if '--v3' in sys.argv:
        sets += [('v3 2021-23', (2021, 2022, 2023)), ('2021', (2021,)), ('2022', (2022,)), ('2023', (2023,))]
    out = {}
    for lab, ys in sets:
        out[lab] = {}
        for t in TYPES:
            R = [r for r in rows if r['t'] == t and r['y'] in ys and r['aa'] is not None and r['sw'] >= 80]
            o = out[lab][t] = whiff_read(R)
            print(f"{lab} {t} n={o['n']} pitchers {o['pitchers']} | " + ' | '.join(
                f"{s}: r {show(o[s]['r'], 3)} half {o[s]['half']} slope {show(o[s]['slope'], 2)} R2(across) {o[s]['r2across']}" for s in 'AB'))
    if '--v3' in sys.argv:
        print('\nfork line 3:')
        v2, v3 = out['v2 2024-26'], out['v3 2021-23']
        out['fork'] = {}
        for t in TYPES:
            passes = all((v3[t][s]['r'][1] > 0 or v3[t][s]['r'][2] < 0) and v3[t][s]['r'][0] * v2[t][s]['r'][0] > 0 for s in 'AB')
            half = max(v3[t]['A']['half'], v3[t]['B']['half'])
            out['fork'][t] = 'passes' if passes else 'not decidable' if half > .15 else 'no whiff value'
            print(t, out['fork'][t], 'half-width', half)
    return out


# ---- part 4 ----
def shape_read(R, ids, g):
    out = dict(n=len(R), pitchers=len(set(ids)))
    wh = np.array([r['wh'] for r in R])
    for lab, x, holds in (('ivb', 'ivb', ('v', 'aa')), ('vaa', 'vaa', ('v',))):
        M = demean(np.column_stack([wh, [r[x] for r in R]] + [[r[h] for r in R] for h in holds]), g)

        def stat(w):
            E = resid(M[:, :2], M[:, 2:], w)
            return [corr(E[:, 0], E[:, 1], w), float(np.sum(w * E[:, 0] * E[:, 1]) / np.sum(w * E[:, 1] ** 2))]

        p, lo, hi = boot(ids, stat)
        out[lab] = dict(r=ci((p[0], lo[0], hi[0]), 3), slope=ci((p[1], lo[1], hi[1]), 3))
    for k in ('ivb', 'vaa', 'aa', 'v'):
        x = np.array([r[k] for r in R])
        out['sd_' + k] = round(float(np.std(x)), 2)
        out['mean_' + k] = round(float(np.mean(x)), 2)
    out['whiff'] = round(float(np.mean(wh)), 2)
    out['corr_ivb_aa'] = round(float(np.corrcoef([r['ivb'] for r in R], [r['aa'] for r in R])[0, 1]), 2)
    return out


def part4(rows):
    C = json.load(open(UNITS))
    R, ids, g = [], [], []
    for k, c in C.items():
        y, pid, t = k.split('|')
        if t == 'FF' and int(y) >= 2024 and c['n'] >= 250 and c['sw'] >= 80 and c['aa'] is not None and c['vaa'] is not None:
            R.append(dict(c, wh=100 * c['wh'] / c['sw']))
            ids.append(pid)
            g.append(int(y))
    out = dict(mlb=shape_read(R, np.array(ids), np.array(g)))
    E, ids, g, meta = [], [], [], {}
    for y in (2027, 2028, 2029):
        d = json.load(open(os.path.join(HERE, 'out', f'engine-{y}.json')))
        meta[y] = dict(seed=d['seed'], pitches=d['pitches'], blankRows=d['blankRows'])
        for row in d['rows']:
            x = dict(zip(d['cols'], row))
            if x['type'] == 'FF' and x['n'] >= 250 and x['swings'] >= 80:
                E.append(dict(ivb=x['ivb'], vaa=x['vaa'], aa=x['armAngle'], v=x['velo'], wh=100 * x['whiffs'] / x['swings']))
                ids.append(f"{y}|{x['pitcher']}")
                g.append(y)
    out['engine'] = shape_read(E, np.array(ids), np.array(g))
    out['seeds'] = meta
    for k in ('mlb', 'engine'):
        o = out[k]
        print(f"{k}: n {o['n']} pitchers {o['pitchers']} | ivb r {show(o['ivb']['r'],3)} slope {show(o['ivb']['slope'],3)} | vaa r {show(o['vaa']['r'],3)} slope {show(o['vaa']['slope'],3)}"
              f" | sd ivb {o['sd_ivb']} vaa {o['sd_vaa']} arm {o['sd_aa']} velo {o['sd_v']} | mean ivb {o['mean_ivb']} vaa {o['mean_vaa']} arm {o['mean_aa']} velo {o['mean_v']} whiff {o['whiff']} | r(ivb,arm) {o['corr_ivb_aa']}")
    out['fork'] = {}
    for x in ('ivb', 'vaa'):
        fire = all(out['engine'][x][m][2] < out['mlb'][x][m][1] for m in ('r', 'slope'))
        out['fork'][x] = 'under-valued' if fire else 'not under-valued'
        print('fork line 4', x, out['fork'][x])
    return out


rows = load()
print('joined units', len(rows), {y: sum(r['y'] == y for r in rows) for y in YEARS})
res = {'1': part1, '2': part2, '3': part3, '4': part4}[PART](rows)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
json.dump(res, open(os.path.join(HERE, 'out', f'part{PART}.json'), 'w'), indent=1)
