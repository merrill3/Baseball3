# R2.4a, try 2: the chance to pass (fork3.md section 4). Every season-read gate worked out again on sets of seasons drawn at random, from per-season sums:
# the reads centre each season on its own mean, so pooled slopes and SDs are exact functions of those sums.
# python3 chance.py MLB.json DIR HEAD BUILD HEADZ BUILDZ|- FORMULA.json SEED,SEED,... [TRIALS]   (BUILDZ -: 3b left out)   FORMULA.json: formula.js's
import json, math, os, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gates as G
R = G.R
F = 1.1
B3 = {(t, k): .05 for t in R.TYPES for k in (0, 1)} | {('FF', 0): .064, ('CU', 0): .052, ('CH', 0): .057, ('FS', 0): .140}  # fork3.md section 3
FFV = ('wh%', 'ivb', 'hb', 'v', 'aa', 'rpm', 'eff')
SLOPES = {'1 ride': ('FF', 'ivb', ('v', 'aa', 'hb'), .75, 1.12, None), '8 spin rate': ('FF', 'rpm', ('v', 'aa'), .72, 1.23, 'part'), '8b spin rate, break held': ('FF', 'rpm', ('v', 'aa', 'ivb', 'hb'), .04, .52, 'part'),
          '9 efficiency': ('FF', 'eff', ('v', 'aa', 'rpm'), -.10, 1.21, 'part'), '10 ride per SD of spin': ('FF', 'rpm', ('v', 'aa'), .44, .74, 'plain'), '10 (the other SD, printed)': ('FF', 'rpm', ('v', 'aa'), -9, 9, 'part'),
          '4 seam FF': ('FF', 'seam', ('v', 'ivb', 'hb', 'aa', 'aa2', 'eff'), .39, .97, None), '4 seam SL': ('SL', 'seam', ('v', 'ivb', 'hb', 'aa', 'aa2', 'eff'), -1.13, -.55, None)}
COLS = ('wh%', 'ivb', 'hb', 'v', 'aa', 'aa2', 'rpm', 'eff', 'seam')


def sums(js):
    """Per season and type: units, cross products of COLS less the season's mean, sum of p(1-p)/swings; line values; hangers; mix."""
    o = {}
    for t in R.TYPES:
        n, X, z = [], [], []
        for j in js:
            u = R.use(j['units'], t)
            M = np.column_stack([R.col(u, k) for k in COLS]); M = M - M.mean(axis=0)
            p = np.array([r['wh'] / r['sw'] for r in u])
            n.append(len(u)); X.append(M.T @ M); z.append((1e4 * p * (1 - p) / np.array([r['sw'] for r in u])).sum())
        o[t] = (np.array(n, float), np.array(X), np.array(z))
    o['line'] = {k: np.array([j['line'][k] for j in js]) for k in ('league.runs', 'league.hr', 'league.k_pct', 'league.bb_pct', 'whiff', 'babip')}
    o['mix'] = {t: np.array([j['line']['mix'][t] for j in js]) for t in R.TYPES}
    o['hang'] = {t: np.array([j['hanger'][t] for j in js]) for t in list(G.HANG) + ['CH']}
    o['lg'] = {t: np.array([[sum(u[k] for u in j['units'] if u['t'] == t) for k in ('wh', 'sw')] for j in js], float) for t in R.TYPES}
    return o


def stats(o, W):
    """Every read on sets of seasons; W: sets x seasons, how often each season is in the set."""
    r = {}
    for t in R.TYPES:
        n, X, z = o[t]
        N, C = W @ n, np.tensordot(W, X, 1)
        for i, k in ((1, 'ivb'), (2, 'hb')):
            r[f'sd {t} {k}'] = np.sqrt(C[:, i, i] / N)
        r[f'sp {t}'] = np.sqrt(np.maximum(0, (C[:, 0, 0] - W @ z) / N))
    for k, (t, x, holds, _, _, sc) in SLOPES.items():
        n, X, _ = o[t]
        N, C, q = W @ n, np.tensordot(W, X, 1), [COLS.index(c) for c in (x,) + holds]
        y = 1 if k.startswith('10') else 0
        A, b = C[:, q][:, :, q], C[:, q, y]
        d = np.sqrt(np.einsum('nii->ni', A)); A, b = A / d[:, :, None] / d[:, None, :], b / d
        s = np.linalg.solve(A, b[:, :, None])[:, 0, 0] / d[:, 0]
        if sc == 'part':
            s = s * np.sqrt(1 / np.linalg.inv(A)[:, 0, 0]) * d[:, 0] / np.sqrt(N)
        elif sc:
            s = s * d[:, 0] / np.sqrt(N)
        r[k] = s
    m = W / W.sum(axis=1, keepdims=True)
    for a in ('line', 'mix', 'hang'):
        for k, v in o[a].items():
            r[f'{a} {k}'] = m @ v
    for t, v in o['lg'].items():
        w = W @ v; r[f'lg {t}'] = 100 * w[:, 0] / w[:, 1]
    return r


def moves(HJ, BJ, HZ, BZ, FJ):
    """Per season and type the sums behind 3a, 3b, 3b's rest and 3c."""
    o = {}
    for t in R.TYPES:
        a3, c3, b3 = [], [], []
        for i, h in enumerate(HJ):
            hu = {u['id']: u for u in h['units'] if u['t'] == t}; q = FJ
            x = [(u['n'],) + tuple(q[k + '|' + t]) for k, u in hu.items() if k + '|' + t in q]
            x = np.array(x); a3.append([x[:, 0].sum(), (x[:, 0] * x[:, 1]).sum(), (x[:, 0] * x[:, 2]).sum()])
            s = lambda js: [sum(u['n'] * (1 if k is None else u[k]) for u in js['units'] if u['t'] == t) for k in (None, 'ivb', 'hb')]
            c3.append(s(h) + s(BJ[i]))
            if BZ:
                hz, bz = [{u['id']: u for u in z[i]['units'] if u['t'] == t} for z in (HZ, BZ)]
                y = [(hu[k]['n'] if k in hu else 0, bz[k]['ivb'] - hz[k]['ivb'], bz[k]['hb'] - hz[k]['hb']) + (tuple(q[k + '|' + t]) if k + '|' + t in q else (np.nan, np.nan)) for k in hz if k in bz]
                y = np.array(y); f = ~np.isnan(y[:, 3])
                b3.append([y[:, 0].sum(), y[:, 0] @ y[:, 1], y[:, 0] @ y[:, 2], y[f, 0].sum(), y[f, 0] @ (y[f, 1] - y[f, 3]), y[f, 0] @ (y[f, 2] - y[f, 4])])
        o[t] = [np.array(z, float) for z in (a3, c3, b3)]
    return o


def judge(H, B, V, SE, M, W, W12, n6=6):
    h, b, h12, b12 = stats(H, W), stats(B, W), stats(H, W12), stats(B, W12)
    o = {}  # line -> (value, low edge, high edge, the head's value)
    for k, (_, _, _, lo, hi, _) in SLOPES.items():
        o[k] = (b[k], lo, hi, h[k])
    for t in R.TYPES:
        m = M[t]['spread']
        bd, bh = [F * max(.15 * m['sd'], 2 * math.hypot(SE[s]['sp ' + t], m['se'])) for s in ('B', 'H')]
        dh = abs(h['sp ' + t] - m['sd']); w = np.where(dh > bh, np.maximum(bd, dh), bd)  # no farther from MLB than a head that is outside
        o[f'2 spread {t}'] = (b['sp ' + t], m['sd'] - w, m['sd'] + w, h['sp ' + t])
        for i, k in enumerate(('ivb', 'hb')):
            x, y = b[f'sd {t} {k}'], h[f'sd {t} {k}']
            w = np.maximum(5 * F, 100 * 2 * F * math.hypot(SE['B'][f'{k} {t}'], SE['H'][f'{k} {t}']) / y)
            o[f'3 SD {t} {k}'] = (100 * (x / y - 1), -w, w, y)
            two = lambda v, e: (v, -e, e, v * 0)
            a3, c3, b3 = V[t]
            q = W @ a3; o[f'3a {t} {k}'] = two(q[:, i + 1] / q[:, 0], B3[t, i])
            q = W @ c3; o[f'3c {t} {k}'] = two(q[:, i + 4] / q[:, 3] - q[:, i + 1] / q[:, 0], max(.30, 2 * SE['3c'][t][i]))
            if len(b3):
                q = W @ b3; o[f'3b {t} {k}'] = two(q[:, i + 1] / q[:, 0], B3[t, i]); o[f'3b rest {t} {k}'] = two(q[:, i + 4] / q[:, 3], .05)
        o[f'3 mix {t}'] = two(b['mix ' + t] - h['mix ' + t], .5)
    for t, (lo, hi) in G.HANG.items():
        o[f'6 hanger {t}'] = (b['hang ' + t], lo, hi, h['hang ' + t])
    o['6 hanger CH, twelve'] = (b12['hang CH'], -99, 2.51, h12['hang CH'])
    for k, lo, hi in G.ABS:
        w = (hi - lo) / 2 * (F - 1); o['6 ' + k] = (b['line ' + k], lo - w, hi + w, h['line ' + k])
    for k, w in G.DRIFT.items():
        o['6 ' + k] = two(b['line ' + k] - h['line ' + k], F * w)
    return o


def _se(a):
    f, args = a
    return dict(sp=lambda *x: R.spread(*x)['se'], sh=lambda *x: R.shape(*x)['se'], th=lambda *x: G.thrown(*x)[1].tolist())[f](*args)


if __name__ == '__main__':
    M, d, hn, bn, hz, bz, fj, seeds = json.load(open(sys.argv[1])), *sys.argv[2:8], sys.argv[8].split(',')
    N = int(sys.argv[9]) if len(sys.argv) > 9 else 10000
    L = lambda n: [json.load(open(f'{d}/{n}-{s}.json')) for s in seeds]
    HJ, BJ, HZ, BZ, FJ = L(hn), L(bn), L(hz) if bz != '-' else None, L(bz) if bz != '-' else None, json.load(open(fj))
    U = {'H': [u for j in HJ for u in j['units']], 'B': [u for j in BJ for u in j['units']]}
    G.D, S, k6 = 300, len(seeds), math.sqrt(len(seeds) / 6)
    job = [((s, 'sp ' + t), ('sp', (U[s], t, 300))) for s in 'HB' for t in R.TYPES] + [((s, f'{k} {t}'), ('sh', (U[s], t, k, 300))) for s in 'HB' for t in R.TYPES for k in ('ivb', 'hb')] + [(('3c', t), ('th', (HJ, BJ, t))) for t in R.TYPES]
    with Pool(4) as p:
        r = p.map(_se, [x[1] for x in job])
    SE = {'H': {}, 'B': {}, '3c': {}}
    for (a, _), v in zip(job, r):
        SE[a[0]][a[1]] = [x * k6 for x in v] if a[0] == '3c' else v * k6
    H, B, V = sums(HJ), sums(BJ), moves(HJ, BJ, HZ, BZ, FJ)
    rng = np.random.default_rng(20261222)
    c = lambda ix: np.array([np.bincount(x, minlength=S) for x in ix], float)
    first = rng.integers(0, S, (N, S))
    six, more = [np.take_along_axis(first, rng.integers(0, S, (N, 6)), 1) for _ in range(2)]
    one = np.ones((1, S))
    P, Q = judge(H, B, V, SE, M, one, one), judge(H, B, V, SE, M, c(six), c(six) + c(more))
    inside = lambda v, d=0: (v[0] - d >= v[1]) & (v[0] - d <= v[2])
    ok, pt = {k: inside(v) for k, v in Q.items()}, {k: bool(inside(v)[0]) for k, v in P.items()}
    allok = np.all(list(ok.values()), axis=0)
    print(f'{bn} against {hn}, {S} seasons, {N} trials' + (' (3b left out)' if bz == '-' else ''))
    print('gate | all seasons, build (head) | passes alone, % | trials: 5 %, 50 %, 95 %')
    for k in P:
        if ok[k].mean() < .9995 or not k.startswith(('3', '2', '6 h')) or not pt[k]:
            print(f"  {k}: {P[k][0][0]:+.3f} ({P[k][3][0]:+.3f}){'' if pt[k] else ' OUTSIDE'} | {100*ok[k].mean():.1f} | " + ' '.join(f'{x:+.3f}' for x in np.percentile(Q[k][0], [5, 50, 95])))
    print('  every line not shown passes in at least 99.95 % of trials')
    t8 = ok['8 spin rate'] & ok['8b spin rate, break held'] & ok['9 efficiency']
    print(f'8, 8b and 9 together: {100*t8.mean():.1f} %; with 10 and 1: {100*(t8 & ok["10 ride per SD of spin"] & ok["1 ride"]).mean():.1f} %')
    print(f'THE CHANCE TO PASS, every season-read line at once: {100*allok.mean():.1f} %')
    for k in sorted(ok, key=lambda k: ok[k].mean())[:6]:
        rest = np.all([v for q, v in ok.items() if q != k], axis=0)
        print(f'  without {k}: {100*rest.mean():.1f} %')
    # What no point can beat: the lines no lever of fork3.md moves, as they stand; and every line put at the middle of its band, its noise kept.
    lever = ('1 ', '8', '9', '10', '4 seam FF', '2 spread FF', '6 hanger FF', '6 hanger all', '6 league', '6 whiff', '6 babip', '3 mix')
    print(f'only the lines no lever moves (3 but the shares, 2 and 6 of the other types, 4 SL): {100*np.all([v for k, v in ok.items() if not k.startswith(lever)], axis=0).mean():.1f} %')
    mid = lambda k: 0 if k.startswith('6 hanger CH') else P[k][0][0] - float(np.mean(P[k][1] + P[k][2])) / 2
    cen = {k: inside(v, mid(k)) for k, v in Q.items()}
    print(f'every line but CH\'s hanger at the middle of its band: {100*np.all(list(cen.values()), axis=0).mean():.1f} %; without CH\'s hanger {100*np.all([v for k, v in cen.items() if not k.startswith("6 hanger CH")], axis=0).mean():.1f} %')
    print('  the lines that hold that down, each alone, %: ' + ', '.join(f'{k} {100*cen[k].mean():.1f}' for k in sorted(cen, key=lambda k: cen[k].mean())[:12]))
    # Diagnosis only (after the rule): the share with whole groups of lines left out, and with the sets drawn once (no resampling of the 21 first).
    drop = {'3a, 3b (and its rest)': ('3a', '3b'), '3c': ('3c',), "3's SD lines": ('3 SD',), 'the hangers': ('6 hanger',), '3a, 3b, 3c': ('3a', '3b', '3c'), '3a, 3b, 3c and the hangers': ('3a', '3b', '3c', '6 hanger'), 'all of 3': ('3',)}
    print('the chance without: ' + '; '.join(f"{n} {100*np.all([v for k, v in ok.items() if not k.startswith(g)], axis=0).mean():.1f} %" for n, g in drop.items()))
    s6, m6 = rng.integers(0, S, (N, 6)), rng.integers(0, S, (N, 6))
    print(f'the chance with the sets drawn once: {100*np.all([inside(v) for v in judge(H, B, V, SE, M, c(s6), c(s6) + c(m6)).values()], axis=0).mean():.1f} %')
    print(f'{len(ok)} lines, one of them printed only; the chance with more seasons in the judge, every band as wide as on six: ' + '; '.join(
        f"{n} seasons {100*np.all([inside(v) for v in judge(H, B, V, SE, M, w, w).values()], axis=0).mean():.1f} %" for n in (12, 18, 24)
        for w in [c(np.take_along_axis(first, rng.integers(0, S, (N, n)), 1))]))
    print('whiff % by type, build less head: ' + ', '.join(f"{t} {stats(B, one)['lg ' + t][0] - stats(H, one)['lg ' + t][0]:+.2f}" for t in R.TYPES))
