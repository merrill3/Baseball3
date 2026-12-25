# The joint rule's sums (r24-04b9j/sumj.py) for MLB's seasons, whole and without a tenth of the games each.   SCR=.. python3 sjmlb.py OUT_DIR YEAR SETS     SCR holds m.npz (read.py on all years), s12.npz (read12.py)
#   A hitter's best tenth, the inch of rise and the slope are read on the whole season and copied (a tenth of the games leaves too few swings a hitter); bat speed starts in mid-2023, so exit speed and launch only from 2024.
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../r24-04b9j']; import numpy as np, sumj; from sumj import lib9b, lib12, sub
O, y, S = sys.argv[1], int(sys.argv[2]), [int(k) for k in sys.argv[3].split('-')]; a = lib9b.mlb((y,)); b = lib12.mlb((y,)); b = sub(b, ~b['ip'] | np.isfinite(b['dep'])) if y >= 2024 else b
gm = np.unique(np.concatenate([a['gm'], b['gm']])); blk = {g: k for g, k in zip(gm, np.random.default_rng(502).permutation(len(gm)) % 10 + 1)}; f = lambda d: np.array([blk[g] for g in d['gm']]); ka, kb = f(a), f(b); rise = sumj.rise(a)
if y < 2023: sumj.lib12.slope = lambda *q, **k: (float('nan'),) * 2                # no bat speed: exit speed by type is left out by read2.py
for k in range(S[0], S[-1] + 1):
    o = dict(swings=sumj.swings(sub(a, ka != k)), rise=rise, balls=sumj.balls(sub(b, kb != k)))
    if k == 0: whole = o['balls']
    json.dump(o, open(f'{O}/M{y}-{k}.sj.json', 'w'))
