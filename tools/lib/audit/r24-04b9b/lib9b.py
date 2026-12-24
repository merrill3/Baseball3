# Shared by 4b9b: MLB's swings (m.npz, read.py) and ours (.rec, .s9, .x9b) as the same columns, the eight height bands, table helpers.   SCR=SCRATCH holds m.npz; PYTHONPATH=SITE
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../r24-04b9']; S = os.environ['SCR']; PIT = os.environ.get('PIT', '/home/user/w/pit'); from lib9 import eng, sub, T, RB, HW
B = ['over >.3', 'over 0-.3', 'top in', 'mid up', 'mid low', 'bottom in', 'under 0-.3', 'under >.3']
def band(d):                                                           # feet past the top or bottom, ball's radius in the zone
    v, up = d['v'], d['up']; k = np.where(v > .3, 0, np.where(v > 0, 1, np.where(v > -.3, 2, 3))); d['k'] = np.where(up, k, 7 - k); d['h'] = np.where(up, 1, -1) * (v + .95); d['over'] = d['a'] <= 0; return d   # h: feet from the middle, on the engine's zone (its edges at +-.95)
def mlb(years=(2024, 2025), swings=True):
    z = np.load(S + '/m.npz'); m = np.isin(z['y'], years); m = m & z['sw'] if swings else m; d = {k: z[k][m] for k in z.files}; d['grp'] = d['gm']; bot, top = d['bot'] - RB, d['top'] + RB; d['u'] = np.where(d['sl'], d['px'], -d['px']); d['a'] = abs(d['px']) - HW; d['v'] = np.maximum(bot - d['z'], d['z'] - top); d['up'] = d['z'] > (bot + top) / 2; return band(d)
def ours(arm, seeds, swings=True):
    X = np.concatenate([np.fromfile(f'{PIT}/{arm}-{s}.x9b', '<f4').reshape(-1, 4) for s in seeds]); a = eng(PIT, arm, list(seeds), swings=False); d = eng(PIT, arm, list(seeds)) if swings else a; X = X[a['sw']] if swings else X
    for i, k in enumerate(('ivb', 'vaa', 'dvaa', 'rz')): d[k] = X[:, i]
    d['hr'] = d['evt'] == 7; return band(d)
def rate(y, g, m):                                                     # a rate in %, with its standard error over groups (games, or seasons when few)
    y, g = y[m].astype(float), g[m]
    if len(y) < 30: return np.nan, np.nan
    p = y.mean(); _, i = np.unique(g, return_inverse=True); r = np.bincount(i, y - p); n = len(r); return p, (r @ r * n / max(1, n - 1)) ** .5 / len(y)
FAM = {'four-seamers': [0], 'sinkers': [1], 'cutters': [2], 'sliders': [3], 'sweepers': [4], 'curves': [5], 'changeups': [6], 'splitters': [7]}
