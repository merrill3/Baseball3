# The aim fork's three means with 95 % intervals: MLB's pitchers redrawn (400 draws), the engine's cells held. python3 -I fork_ci.py ENGINE_WORK MLB_WORK
import sys, os, numpy as np, pandas as pd
sys.dont_write_bytecode = True
ew, mw = sys.argv[1:3]
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, '..', 'r24-02'))
from lib import Boot
COLS = ['y','pitcher','t','side','balls','strikes','x','plate_z','sz_top','sz_bot','zc']
def get(w, years):
    d = pd.concat([pd.read_pickle(f'{w}/p{y}.pkl')[COLS] for y in years], ignore_index=True)
    d = d.dropna(subset=['x','plate_z','sz_top','sz_bot']); d = d[d.zc >= 0].reset_index(drop=True)
    b, s = d.balls.values, d.strikes.values
    g = np.select([s == 2, (b == 3) & (s == 0), s > b, s == b], [3, 4, 0, 1], 2)
    d['c'] = (d.t.values.astype(int) * 2 + d.side.values) * 5 + g
    d['h'] = (d.plate_z - d.sz_bot) / (d.sz_top - d.sz_bot)
    d['cw'] = 100.0 * d.zc.isin([2, 3])
    return d
E, M = get(ew, range(2021, 2027)), get(mw, (2024, 2025, 2026))
h_in = float((M.sz_top - M.sz_bot).mean()) * 12
e = E.groupby('c')[['x','h','cw']].mean().reindex(range(80))
B = Boot(M.pitcher.unique()); pid = np.searchsorted(B.ids, M.pitcher.values)
P = len(B.ids)
S = np.zeros((P, 80, 4))
np.add.at(S, (pid, M.c.values), np.column_stack([np.ones(len(M)), M.x.values, M.h.values, M.cw.values]))
T = (B.W @ S.reshape(P, -1)).reshape(len(B.W), 80, 4)
n = T[:, :, 0]; w = n / n.sum(axis=1, keepdims=True)
L = [f'Aim fork, MLB 2024-26 (n = {len(M)} pitches, {P} pitchers) against the engine\'s six seasons (n = {len(E)}), cells weighted by MLB pitches; 95 % over MLB pitchers; limits 1.0 in, 1.0 in, 2.0 points']
with np.errstate(all='ignore'):
    for i, (nm, scale, lab) in enumerate((('x', 1, 'place, in'), ('h', h_in, 'height, in'), ('cw', 1, 'chase-and-waste, points'))):
        v = np.nansum(w * np.abs(e[nm].values - T[:, :, i + 1] / n) * scale, axis=1)
        L.append(f'  {lab}: {v[0]:.2f} [{np.percentile(v[1:], 2.5):.2f}, {np.percentile(v[1:], 97.5):.2f}]')
open(f'{here}/out/fork_ci.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
