# Shared by 4b12: MLB's swings (s12.npz) and ours (.rec, .s9, .x9b, .s12) as the same columns; helpers.   SCR=SCRATCH
import os, sys, numpy as np
S = os.environ['SCR']; sys.path.append(S + '/site'); PIT = S + '/pit'; T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']; NAME = ['four-seamers', 'sinkers', 'cutters', 'sliders', 'sweepers', 'curves', 'changeups', 'splitters']
def sub(d, m): return {k: x[m] for k, x in d.items()}
def finish(d):                                                         # the ceiling (Savant's), efficiency, competitive swings (the fastest 90 % of a hitter-season's, or 60+ with 90+ off the bat), feet off the zone
    d['c'] = 1.23 * d['bs'] + .23 * d['spd'] * d.get('pl', 1); d['ef'] = d['ev'] / d['c']; none = d['wh'] & ~np.isfinite(d['bs']) & ('offq' in d); k = np.where(np.isfinite(d['bs']), d['hs'], -1); o = np.lexsort((np.nan_to_num(d['bs'], nan=-1), k)); _, s, n = np.unique(k[o], return_index=True, return_counts=True); r = np.empty(len(o)); r[o] = (np.arange(len(o)) - np.repeat(s, n)) / np.repeat(n, n)
    d['comp'] = (np.isfinite(d['bs']) & ((r >= .1) | ((d['bs'] >= 60) & (d['ev'] >= 90)))) | none; d['in_'] = np.where(d['L'], d['px'], -d['px']); d['off'] = np.maximum(abs(d['px']) - .83, abs(d['h']) - (d['half'] if 'half' in d else .95)); d['fair'] = d['ip']; return d
def mlb(years=(2024, 2025, 2026)):
    z = np.load(S + '/s12.npz'); m = np.isin(z['y'], years); d = {k: z[k][m] for k in z.files}; d['hs'] = d['bid'].astype(np.int64) * 10 + d['y'] - 2020; d['ps'] = d['pid'].astype(np.int64) * 10 + d['y'] - 2020; d['half'] = (d['top'] - d['bot']) / 2 + .12; d['t'] = d['t'].astype(int); return finish(d)
RT = np.dtype([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('sd','<f4'),('jl','<f4'),('pid','<u4'),('bid','<u4'),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('cs','u1'),('evt','u1'),('inn','u1')])
P12 = 'offq core0 bat top along sq ins nbar tm dep kOff kBar kTime kLoc kDep nev ev0 out bar path isf lift0 raw core'.split()
def ours(arm, seeds):
    D = []
    for s in seeds:
        r = np.fromfile(f'{PIT}/{arm}-{s}.rec', RT); x = np.fromfile(f'{PIT}/{arm}-{s}.x9b', '<f4').reshape(-1, 4); sw = (r['f'] & 1) > 0; x = x[sw]; r = r[sw]; w = np.fromfile(f'{PIT}/{arm}-{s}.s12', '<f4').reshape(-1, 24); q = np.fromfile(f'{PIT}/{arm}-{s}.s9', '<f4').reshape(-1, 18); assert len(w) == len(r) == len(q)
        d = {k: r[k].astype(float) for k in ('px', 'z', 'ev', 'la')}; d.update(t=r['t'].astype(int), b=r['b'].astype(int), s=r['s'].astype(int), L=r['sl'] == 1, tl=r['tl'] == 1, wh=(r['f'] & 2) > 0, ip=(r['f'] & 4) > 0, evt=r['evt'], gm=r['gm'].astype(int) + s * 10000, hs=r['bid'].astype(np.int64) * 1000 + s, ps=r['pid'].astype(np.int64) * 1000 + s, y=np.full(len(r), s))
        d.update({k: w[:, i].astype(float) for i, k in enumerate(P12)}); d.update(ivb=x[:, 0], vaa=x[:, 1], spd=q[:, 13].astype(float), mean=q[:, 2].astype(float), res=q[:, 15].astype(int), h=d['z'] - 2.55, half=np.full(len(r), .95)); d['foul'] = ~d['wh'] & ~d['ip']; d['hr'] = d['evt'] == 7; d['hit'] = np.isin(d['evt'], (4, 5, 6, 7)); d['bs'] = d['bat']
        assert np.nanmax(abs(np.maximum(20, d['ev0']) - d['ev'])[d['ip']]) < .06; d['ev'] = np.where(d['foul'], np.maximum(20, d['ev0']), d['ev']); D.append(d)
    return finish({k: np.concatenate([d[k] for d in D]) for k in D[0]})
def slope(y, x, *g, extra=None):                                       # y on x with groups held (each absorbed in turn), and its standard error; extra: further columns held
    X = np.column_stack([x] + (extra or [])).astype(float); y = np.array(y, float); Z = np.column_stack([y, X]); Z -= Z.mean(0); G = [np.unique(a, return_inverse=True)[1] for a in g]
    for _ in range(1 if len(G) == 1 else 12):
        for i in G: n = np.bincount(i); Z -= np.column_stack([np.bincount(i, Z[:, k]) / n for k in range(Z.shape[1])])[i]
    X, y = Z[:, 1:], Z[:, 0]; A = np.linalg.inv(X.T @ X); b = A @ X.T @ y; e = y - X @ b; return b[0], ((A @ (X.T * e ** 2) @ X @ A)[0, 0]) ** .5
def bytype(d, m, f): return [f(sub(d, m & (d['t'] == t))) for t in range(8)]
