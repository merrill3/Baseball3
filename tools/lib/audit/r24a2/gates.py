# R2.4a, the re-run: gates 1-4, 6 (season parts), 8, 8b and 9 on engine seasons (fork.md section 4). Files are season.js's.
# python3 gates.py ../r24a/out/mlb.json DIR HEAD BUILD SEED[,SEED...] [OUT.json]   (DIR holds NAME-SEED.json; DRAWS=n: fewer bootstrap draws)
import json, math, os, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'r24a'))
import reads as R
D = int(os.environ.get('DRAWS', '1000'))
HANG = dict(all=(.953, 1.503), FF=(1.182, 2.076), SI=(.656, 1.81), SL=(-.345, 1.012), CU=(.099, 1.95), FS=(-2.198, 1.605))
DRIFT = {'league.bb_pct': .2750, 'whiff': .8953, 'babip': .0052}  # 3.5 x seed SD x sqrt(2/6), r24a/out/noise.txt
ABS = (('league.runs', 4.3, 4.6), ('league.hr', 1.049, 1.231), ('league.k_pct', 21.85, 23.15))
SPIN = {'8 spin rate': ('rpm', ('v', 'aa'), .72, 1.23), '8b spin rate, break held': ('rpm', ('v', 'aa', 'ivb', 'hb'), .04, .52), '9 efficiency': ('eff', ('v', 'aa', 'rpm'), -.10, 1.21)}


def per_sd(rows, x, holds):
    """Whiff points per SD of x, the SD of what the holds leave of it (r24arch/spinworth/read.py's scale)."""
    u = R.use(rows, 'FF')
    M = R.demean(np.column_stack([R.col(u, k) for k in ('wh%', x) + holds]), [r['y'] for r in u])
    M = M / M.std(axis=0) * np.array([M[:, 0].std()] + [1] * (M.shape[1] - 1))
    H = M[:, 2:]
    sd = (M[:, 1] - H @ np.linalg.lstsq(H, M[:, 1], rcond=None)[0]).std()
    p, lo, hi, se = R.boot([r['id'] for r in u], lambda w: R.fit(M, w), draws=D)
    return dict(n=len(u), b=p[0] * sd, se=se[0] * sd)


def side(js, pool):
    U = [u for j in js for u in j['units']]
    T = {}
    T['ride'] = pool.apply_async(R.slope, (U, 'FF') + R.RIDE, dict(draws=D))
    T['rideSI'] = pool.apply_async(R.slope, (U, 'SI') + R.RIDE, dict(draws=D))
    T['vaa'] = pool.apply_async(R.slope, (U, 'FF', 'vaa', ('v',)), dict(draws=D))
    for t in R.TYPES:
        T['sp ' + t] = pool.apply_async(R.spread, (U, t, D))
        for k in ('ivb', 'hb'):
            T[f'{k} {t}'] = pool.apply_async(R.shape, (U, t, k, D))
    for t in ('FF', 'SL'):
        T['seam ' + t] = pool.apply_async(R.slope, (U, t) + R.SEAM, dict(draws=D))
    for k, (x, h, _, _) in SPIN.items():
        T[k] = pool.apply_async(per_sd, (U, x, h))
    o = {k: v.get() for k, v in T.items()}
    o['line'] = {k: float(np.mean([j['line'][k] for j in js])) for k in js[0]['line'] if isinstance(js[0]['line'][k], (int, float))}
    o['mix'] = {t: float(np.mean([j['line']['mix'][t] for j in js])) for t in R.TYPES}
    o['hanger'] = {t: float(np.mean([j['hanger'][t] for j in js])) for t in js[0]['hanger']}
    o['lg'] = {t: 100 * sum(u['wh'] for u in U if u['t'] == t) / sum(u['sw'] for u in U if u['t'] == t) for t in R.TYPES}
    o['la'] = {t: sum(u['la'] * u['bip'] for u in U if u['t'] == t and u['bip']) / sum(u['bip'] for u in U if u['t'] == t) for t in R.TYPES}
    return o


def same(HJ, BJ, t, k):  # the same pitcher and type, a unit on both sides of a seed: the mean difference
    d = []
    for h, b in zip(HJ, BJ):
        x, y = [{u['id']: u[k] for u in R.use(j['units'], t)} for j in (h, b)]
        d += [y[i] - x[i] for i in x if i in y]
    return float(np.mean(d)), len(d)


def pairs(HJ, BJ, t):  # every pitcher of the type: (pitches, sum of ivb, sum of hb) on the head and the build, by seed + id
    o = {}
    for i, js in enumerate((HJ, BJ)):
        for j in js:
            for u in j['units']:
                if u['t'] == t:
                    o.setdefault(u['id'], np.zeros((2, 3)))[i] = (u['n'], u['n'] * u['ivb'], u['n'] * u['hb'])
    return np.array([o[k] for k in sorted(o)])


def thrown(HJ, BJ, t):  # fork2.md 3c: the mean over all pitches thrown, build less head, and its error (the same pitchers drawn on both sides)
    a = pairs(HJ, BJ, t)
    d = lambda x: x[1, 1:] / x[1, 0] - x[0, 1:] / x[0, 0]
    rng = np.random.default_rng(20261222)
    W = rng.multinomial(len(a), np.ones(len(a)) / len(a), D)
    return d(a.sum(axis=0)), np.array([d(np.tensordot(w, a, 1)) for w in W]).std(axis=0)


def zeroed(HJ, BJ, t, W=None):  # fork2.md 3b: the same pitcher and type on both sides; weights: the normal head's pitches (W; the ruling, section 7), or without W the zeroed head's; noise from the spread over pitchers
    n = {u['id']: u['n'] for j in W or HJ for u in j['units'] if u['t'] == t}
    ids = sorted({u['id'] for js in (HJ, BJ) for j in js for u in j['units'] if u['t'] == t})
    a, w = pairs(HJ, BJ, t), np.array([n.get(i, 0) for i in ids], float)
    keep = (a[:, 0, 0] > 0) & (a[:, 1, 0] > 0)
    a, w = a[keep], w[keep] / w[keep].sum()
    d = a[:, 1, 1:] / a[:, 1, :1] - a[:, 0, 1:] / a[:, 0, :1]
    m = w @ d
    return m, np.sqrt((w ** 2) @ (d - m) ** 2)


def judge(M, H, B, HJ, BJ, f=1.0, own=None, Z=None):  # f: the noise check's factor, never on MLB's intervals
    out, ok, n = [], lambda x: 'pass' if x else 'MISS', len(BJ)
    inside = lambda name, b, h, lo, hi: out.append((name, f"{b['b']:+.2f} +- {b['se']:.2f} (head {h['b']:+.2f}) [{lo:+.2f}, {hi:+.2f}]", ok(lo <= b['b'] <= hi)))
    inside('1 ride', B['ride'], H['ride'], .75, 1.12)
    for t in R.TYPES:
        b, h, m = B['sp ' + t], H['sp ' + t], M[t]['spread']
        band, bandH = [f * max(.15 * m['sd'], 2 * math.hypot(x['se'], m['se'])) for x in (b, h)]
        d, dh = abs(b['sd'] - m['sd']), abs(h['sd'] - m['sd'])
        out.append((f'2 spread {t}', f"{b['sd']:.2f} (head {h['sd']:.2f}, MLB {m['sd']:.2f}) band {m['sd']-band:.2f}-{m['sd']+band:.2f}" + (' [no farther than the head]' if dh > bandH and band < d <= dh else ''), ok(d <= band or (dh > bandH and d <= dh))))
    for t in R.TYPES:
        for k in ('ivb', 'hb'):
            b, h = B[f'{k} {t}'], H[f'{k} {t}']
            r, se, (dm, c) = b['sd'] / h['sd'] - 1, math.hypot(b['se'], h['se']), same(HJ, BJ, t, k)
            s5, s2 = abs(r) <= .05 * f, abs(b['sd'] - h['sd']) <= 2 * f * se
            out.append((f'3 SD {t} {k}', f"{b['sd']:.2f} / {h['sd']:.2f} ({100*r:+.1f} %)" + (' [inside 2 SE]' if s2 and not s5 else ''), ok(s5 or s2)))
            if own is None:  # fork.md's line; fork2.md replaces it by the three below
                out.append((f'3 mean {t} {k}', f"{dm:+.3f} in over {c} [0.10] (all units {b['mean']-h['mean']:+.2f})", ok(abs(dm) <= .10)))
        if own is not None:
            v, e = thrown(HJ, BJ, t)
            for i, k in enumerate(('ivb', 'hb')):
                out.append((f'3a own shift {t} {k}', f"{own[t][i]:+.3f} in [0.05]", ok(abs(own[t][i]) <= .05)))
                out.append((f'3c as played {t} {k}', f"{v[i]:+.3f} +- {e[i]:.3f} in [{max(.30, 2*e[i]):.2f}]", ok(abs(v[i]) <= max(.30, 2 * e[i]))))
        if Z is not None:
            (v, e), (z, _) = zeroed(*Z, t, HJ), zeroed(*Z, t)
            for i, k in enumerate(('ivb', 'hb')):
                out.append((f'3b zeroed draws {t} {k}', f"{v[i]:+.3f} in, noise {e[i]:.3f} [0.05] (the zeroed head's weights, not judged: {z[i]:+.3f})", ok(abs(v[i]) <= .05)))
        x = B['mix'][t] - H['mix'][t]
        out.append((f'3 mix {t}', f"{B['mix'][t]:.2f} % ({x:+.2f}) [0.5]", ok(abs(x) <= .5)))
    inside('4 seam FF', B['seam FF'], H['seam FF'], .39, .97)
    inside('4 seam SL', B['seam SL'], H['seam SL'], -1.13, -.55)
    for t, (lo, hi) in HANG.items():
        out.append((f'6 hanger {t}', f"{B['hanger'][t]:.3f} (head {H['hanger'][t]:.3f}) [{lo}, {hi}]", ok(lo <= B['hanger'][t] <= hi)))
    for t in ('CH', 'FC'):
        out.append((f'6 hanger {t}', f"{B['hanger'][t]:.3f} (head {H['hanger'][t]:.3f})", 'printed'))
    for k, lo, hi in ABS:
        w = (hi - lo) / 2 * (f - 1)
        out.append((f'6 {k}', f"{B['line'][k]:.3f} (head {H['line'][k]:.3f}) [{lo-w:.3f}, {hi+w:.3f}]", ok(lo - w <= B['line'][k] <= hi + w)))
    for k, w in DRIFT.items():
        w, x = w * f * math.sqrt(6 / n), B['line'][k] - H['line'][k]
        out.append((f'6 {k}', f"{B['line'][k]:.4f} (less the head {x:+.4f}) [{w:.4f}]", ok(abs(x) <= w)))
    for k, (_, _, lo, hi) in SPIN.items():
        inside(k, B[k], H[k], lo, hi)
    return out


if __name__ == '__main__':
    M, d, hn, bn, seeds = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5].split(',')
    HJ, BJ = [[json.load(open(f'{d}/{n}-{s}.json')) for s in seeds] for n in (hn, bn)]
    own = json.load(open(os.environ['OWN'])) if 'OWN' in os.environ else None  # own.js's table: fork2.md 3a (turns on 3a and 3c)
    Z = [[json.load(open(f'{d}/{n}-{s}.json')) for s in seeds] for n in os.environ['ZERO'].split(',')] if 'ZERO' in os.environ else None  # HEAD,BUILD played with no own draws: 3b
    with Pool(4) as pool:
        H, B = side(HJ, pool), side(BJ, pool)
    J = judge(M, H, B, HJ, BJ, float(os.environ.get('FACTOR', '1')), own, Z)
    for x in J:
        print(' | '.join(x))
    print(f"{bn}: missed " + ('; '.join(x[0] for x in J if x[2] == 'MISS') or 'none'))
    print('whiff % by type (less the head): ' + ', '.join(f"{t} {B['lg'][t]:.2f} ({B['lg'][t]-H['lg'][t]:+.2f})" for t in R.TYPES))
    print('mean launch angle less the head: ' + ', '.join(f"{t} {B['la'][t]-H['la'][t]:+.2f}" for t in R.TYPES))
    print(f"read: VAA {B['vaa']['b']:.2f} (head {H['vaa']['b']:.2f}), SI ride {B['rideSI']['b']:.2f} (head {H['rideSI']['b']:.2f}), K % SD {B['line']['k_sd']:.2f} (head {H['line']['k_sd']:.2f}), SP pitches {B['line']['sp_pitches']:.1f} ({H['line']['sp_pitches']:.1f})")
    print('beyond 2.5 SD, % (build / MLB): ' + ', '.join(f"{t} {k} {B[f'{k} {t}']['out25']:.1f}/{M[t][k]['out25']:.1f}" for t in R.TYPES for k in ('ivb', 'hb')))
    print('CH hanger by seed, build / head: ' + ', '.join(f"{s} {b['hanger']['CH']:.2f}/{h['hanger']['CH']:.2f}" for s, h, b in zip(seeds, HJ, BJ)))
    if len(sys.argv) > 6:
        json.dump(dict(judge=J, head=H, build=B), open(sys.argv[6], 'w'), indent=1)
