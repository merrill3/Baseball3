# R2.4a's reads, the same code for both sides (fork.md section 2). Import, or:
#   python3 -I reads.py mlb UNITS.json BOARDDIR OUT.json       MLB's targets for gates 1, 2 and 4
import csv, json, math, os, sys
import numpy as np
TYPES = 'FF SI FC SL CU CH FS'.split()
DRAWS = 1000


def demean(M, g):
    M, g = np.array(M, float), np.unique(g, return_inverse=True)[1]
    out = M.copy()
    for k in range(g.max() + 1):
        out[g == k] -= M[g == k].mean(axis=0)
    return out


def boot(ids, stat, seed=20261222, draws=DRAWS):
    u, inv = np.unique(ids, return_inverse=True)
    rng = np.random.default_rng(seed)
    p = np.atleast_1d(np.array(stat(np.ones(len(ids))), float))
    D = np.array([np.atleast_1d(stat(np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u))[inv].astype(float))) for _ in range(draws)])
    lo, hi = np.nanpercentile(D, [2.5, 97.5], axis=0)
    return p, lo, hi, D.std(axis=0)


def fit(M, w):  # M: y, x, holds (demeaned); the slope on x
    s = np.sqrt(w)[:, None]
    return float(np.linalg.lstsq(M[:, 1:] * s, M[:, 0] * s[:, 0], rcond=None)[0][0])


def use(rows, t, need=()):
    return [r for r in rows if r['t'] == t and r['n'] >= 250 and r['sw'] >= 80 and r['aa'] is not None and all(r.get(k) is not None for k in need)]


def col(R, k):
    if k == 'wh%':
        return np.array([100 * r['wh'] / r['sw'] for r in R])
    if k == 'aa2':
        return np.array([r['aa'] ** 2 for r in R])
    return np.array([r[k] for r in R], float)


def slope(rows, t, x, holds, draws=DRAWS):
    R = use(rows, t, (x,) + tuple(h for h in holds if h != 'aa2'))
    M = demean(np.column_stack([col(R, k) for k in ('wh%', x) + tuple(holds)]), [r['y'] for r in R])
    M[:, 1:] /= (sc := M[:, 1:].std(axis=0))
    p, lo, hi, se = boot([r['id'] for r in R], lambda w: fit(M, w), draws=draws)
    return dict(n=len(R), pitchers=len({r['id'] for r in R}), b=p[0] / sc[0], lo=lo[0] / sc[0], hi=hi[0] / sc[0], se=se[0] / sc[0])


def spread(rows, t, draws=DRAWS):
    R = use(rows, t)
    p = np.array([r['wh'] / r['sw'] for r in R])
    e, nz = demean(100 * p, [r['y'] for r in R]), 1e4 * p * (1 - p) / np.array([r['sw'] for r in R])

    def f(w):
        m = np.average(e, weights=w)
        return math.sqrt(max(0, np.average((e - m) ** 2, weights=w) - np.average(nz, weights=w)))
    q, lo, hi, se = boot([r['id'] for r in R], f, draws=draws)
    return dict(n=len(R), sd=q[0], lo=lo[0], hi=hi[0], se=se[0], raw=float(e.std()), mean=float(100 * p.mean()))


def shape(rows, t, k, draws=DRAWS):
    R = use(rows, t)
    x = demean(col(R, k), [r['y'] for r in R])
    q, lo, hi, se = boot([r['id'] for r in R], lambda w: math.sqrt(np.average((x - np.average(x, weights=w)) ** 2, weights=w)), draws=draws)
    return dict(n=len(R), sd=q[0], se=se[0], mean=float(col(R, k).mean()), out25=100 * float(np.mean(np.abs(x) > 2.5 * x.std())))


RIDE = ('ivb', ('v', 'aa', 'hb'))
RUN = ('hb', ('v', 'aa', 'ivb'))
SEAM = ('seam', ('v', 'ivb', 'hb', 'aa', 'aa2', 'eff'))


def board(rows, d):
    by = {(r['y'], r['id'], r['t']): r for r in rows}
    n = 0
    for y in range(2021, 2027):
        for b in csv.DictReader(open(os.path.join(d, f'sd_{y}.csv'), encoding='utf-8-sig')):
            r = by.get((y, b['player_id'], b['api_pitch_type']))
            try:
                ang, eff = float(b['movement_inferred']) - float(b['hawkeye_measured']), float(b['active_spin'])
            except ValueError:
                continue
            if r is None:
                continue
            ang = ((ang + 180) % 360 - 180) * (-1 if b['pitch_hand'] == 'L' else 1)
            r['seam'], r['eff'] = math.hypot(r['ivb'], r['hb']) * math.sin(math.radians(ang)), eff
            n += 1
    return n


def main():
    rows = json.load(open(sys.argv[2]))
    print('units', len(rows), 'joined to the board', board(rows, sys.argv[3]))
    o = {}
    for t in TYPES:
        o[t] = dict(spread=spread(rows, t), ride=slope(rows, t, *RIDE), run=slope(rows, t, *RUN), vaa=slope(rows, t, 'vaa', ('v',)),
                    ivb=shape(rows, t, 'ivb'), hb=shape(rows, t, 'hb'), seam=slope(rows, t, *SEAM))
        s = lambda k: f"{o[t][k]['b']:+.2f} [{o[t][k]['lo']:+.2f}, {o[t][k]['hi']:+.2f}]"
        w = o[t]['spread']
        print(f"{t} n {w['n']} | whiff % {w['mean']:.1f}, SD raw {w['raw']:.2f}, less noise {w['sd']:.2f} [{w['lo']:.2f}, {w['hi']:.2f}] | an inch of ivb {s('ride')}, of hb {s('run')} | a degree of VAA {s('vaa')}"
              f" | a seam inch {s('seam')} (n {o[t]['seam']['n']}) | beyond 2.5 SD: ivb {o[t]['ivb']['out25']:.1f} %, hb {o[t]['hb']['out25']:.1f} %")
    json.dump(o, open(sys.argv[4], 'w'), indent=1)


if __name__ == '__main__':
    main()
