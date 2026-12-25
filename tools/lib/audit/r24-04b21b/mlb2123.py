# Read once: MLB's 2021 to 2023, which the fit never saw. Misses by height and type (the rule's 128 cells), misses and exit speed by type; 2024 to 2026 by the same code as the check.   SCR=.. python3 mlb2123.py CACHE_DIR ARM FROM-TO
#   No bat speed before mid-2023, so exit speed is every tracked ball in play, and ours is moved by MLB's own change between the periods.
import sys, os, glob, json, numpy as np, pandas as pd; from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__)); T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']; RB = 1.45 / 12; C = 'plate_x plate_z sz_top sz_bot pitch_type launch_speed swing whiff inplay bunt'.split(); MAP = {**{t: t for t in T}, 'KC': 'CU', 'FO': 'FS'}
def one(f):
    d = pd.read_csv(f, sep='\t', usecols=C, low_memory=False); d[[c for c in C if c != 'pitch_type']] = d[[c for c in C if c != 'pitch_type']].replace({'true': 1, 'false': 0, True: 1, False: 0}).apply(pd.to_numeric, errors='coerce').astype(float); d = d[(d.swing == 1) & (d.bunt != 1)]; t = d.pitch_type.map({k: float(T.index(v)) for k, v in MAP.items()}).astype(float); m = t.notna() & np.isfinite((d.plate_x + d.plate_z + d.sz_top + d.sz_bot).values); d, t = d[m], t[m].astype(int).values
    bot, top, z = d.sz_bot.values - RB, d.sz_top.values + RB, d.plate_z.values; v = np.maximum(bot - z, z - top); up = z > (bot + top) / 2; k = np.where(v > .3, 0, np.where(v > 0, 1, np.where(v > -.3, 2, 3))); k = np.where(up, k, 7 - k); c = t * 8 + k + np.where(abs(d.plate_x.values) <= .83, 0, 64); w = d.whiff.values == 1; ip = (d.inplay.values == 1) & np.isfinite(d.launch_speed.values); b = lambda i, wt=None, n=128: np.bincount(i, wt, minlength=n)
    return b(c), b(c[w]), b(t[ip], None, 8), b(t[ip], d.launch_speed.values[ip], 8)
if __name__ == '__main__':
    R = {}
    for nm, ys in (('2021-23', (2021, 2022, 2023)), ('2024-26', (2024, 2025, 2026))):
        with Pool(4) as p: r = p.map(one, sorted(sum([glob.glob(f'{sys.argv[1]}/pitches-{y}-*.tsv.gz') for y in ys], [])), chunksize=1)
        R[nm] = [np.sum([x[i] for x in r], 0) for i in range(4)]
    J = json.load(open(H + '/../r24-04b9j/mlbj.json'))['swings']; JN, JR = np.array(J['n'], float), np.array(J['miss']) / np.maximum(1, J['n']); n, w, _, _ = R['2024-26']; print('check: 2024-26 here against the rule\'s own cells, mean gap %.2f points, swings %d and %d' % (100 * np.average(abs(w / np.maximum(1, n) - JR), weights=np.where(n > 200, JN, 0)), n.sum(), JN.sum()))
    a, b = sys.argv[3].split('-'); ty = lambda v: v.reshape(2, 8, 8).sum((0, 2)); ex = {k: v[3] / v[2] - v[3].sum() / v[2].sum() for k, v in R.items()}
    for arm in sys.argv[2].split(','):
        P = [json.load(open(f'{os.environ["SCR"]}/ls/{arm}-{s}.sj.json'))['swings'] for s in range(int(a), int(b) + 1)] if os.path.exists(f'{os.environ["SCR"]}/ls/{arm}-{a}.sj.json') else None
        if not P: continue
        on, om = (np.sum([p[k] for p in P], 0) for k in ('n', 'miss')); V = json.load(open(f'{os.environ["SCR"]}/ls/{arm}.val.json')); oe = np.array([np.nanmean(V['j exit ' + t]) for t in T]); print('\n' + arm)
        for k, (n, w, _, _) in R.items():
            q = np.where((n > 200) & (on >= 60), n, 0); g = 100 * (om / np.maximum(1, on) - w / np.maximum(1, n)); mt = 100 * (ty(om) / ty(on) - ty(w) / ty(n)); print('  against %s: misses by height and type %.2f; by type %s, mean %.2f' % (k, np.average(abs(g), weights=q), ' '.join('%s %+.2f' % x for x in zip(T, mt)), abs(mt).mean()))
        import re; G = {l['id']: l['number'] for l in json.load(open(H + '/../r24-rule2/rule2-1.json'))['lines'] if l['id'].startswith('j exit ')}; g0 = oe - np.array([G['j exit ' + t] for t in T]); g1 = g0 - (ex['2021-23'] - ex['2024-26']); print('  exit speed by type, ours less MLB: 2024-26 ' + ' '.join('%s %+.2f' % x for x in zip(T, g0)) + ', mean %.2f' % abs(g0).mean() + '\n                                     2021-23 ' + ' '.join('%s %+.2f' % x for x in zip(T, g1)) + ', mean %.2f' % abs(g1).mean())
    print('\nMLB 2021-23 less 2024-26, exit speed by type: ' + ' '.join('%s %+.2f' % x for x in zip(T, ex['2021-23'] - ex['2024-26'])))
