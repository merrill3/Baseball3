# One season's sums for the joint rule: swings by height band and type (misses, fouls, in play, side fouled), balls in play by type (exit speed, launch, homers), the best-hit tenth's launch, a sinker's inch of rise inside its pitcher, exit speed on pitch speed inside four-seamers.
#   SCR=.. python3 sumj.py ARM-SEED.. | mlb        -> out/seasons/ARM-SEED.sj.json, or mlbj.json. PIT: where the recordings are.
import sys, os, json, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('PIT', os.environ['SCR'] + '/pit'); sys.path[:0] = [H + '/../r24-04b9b', H + '/../r24-04b12']
import lib9b, lib12; from lib12 import sub
def swings(d):
    if 'off' in d: uf, of = d['off'] < 0, d['off'] > 0
    else: uf, of = d['la'] > 30, d['la'] < 0
    c = np.where(d['over'], 0, 64) + d['t'] * 8 + d['k']; b = lambda m: np.bincount(c[m], minlength=128).tolist(); f = d['foul']; return dict(n=b(f | True), miss=b(d['wh']), foul=b(f), play=b(d['ip']), under=b(f & uf), sided=b(f & (uf | of)))
def rise(d):                                                           # points of misses an inch, each pitcher's own rise and speed taken out; height, side and strikes held (within.py)
    x = sub(d, (d['t'] == 1) & np.isfinite(d['ivb'] + d['spd'])); pk = x['pid'].astype(np.int64) * 10 + (x['y'] - 2020 if 'y' in x else 0); _, i = np.unique(pk, return_inverse=True); n = np.bincount(i); D = lambda v: v - (np.bincount(i, v) / n)[i]; R = np.column_stack([D(x['ivb']), D(x['spd'])]); O = {}
    for nm, k in (('top', 2), ('bottom', 5)):
        m = x['over'] & (x['k'] == k); h, u = x['h'][m], x['u'][m]; X = np.column_stack([R[m], np.eye(3)[x['s'][m].astype(int)], h, h ** 2, u, u ** 2]); y = 100. * x['wh'][m]; V = np.linalg.pinv(X.T @ X); b = V @ X.T @ y; e = y - X @ b; _, g = np.unique(x['grp'][m], return_inverse=True); E = X * e[:, None]; C = np.zeros((g.max() + 1, X.shape[1])); np.add.at(C, g, E); O[nm] = [float(b[0]), float((V @ (C.T @ C) @ V)[0, 0] ** .5)]
    return O
def balls(d):
    a = sub(d, d['ip'] & np.isfinite(d['ev'] + d['la'])); c = sub(a, a['comp']); s = lambda x, y: np.bincount(x['t'], y.astype(float), minlength=8).round(3).tolist(); i = sub(d, d['ip']); o = np.lexsort((a['ev'], a['hs'])); _, st, n = np.unique(a['hs'][o], return_index=True, return_counts=True); r = np.empty(len(o)); r[o] = (np.arange(len(o)) - np.repeat(st, n) + .5) / np.repeat(n, n); q = sub(a, r > .9); w = lambda x: s(x, x['t'] >= 0)
    P = (lambda b: [b['px'], b['px'] ** 2, b['h'], b['h'] ** 2, b['in_']]); f = sub(c, c['t'] == 0); return dict(n=w(a), comp=w(c), ev=s(c, c['ev']), la=s(a, a['la']), la2=s(a, a['la'] ** 2), ground=s(a, a['la'] < 10), pop=s(a, a['la'] > 50), h95=s(a, a['ev'] >= 95), h110=s(a, a['ev'] >= 110), ip=w(i), hr=s(i, i['hr']), best=w(q), bestla=s(q, q['la']), ffslope=[float(x) for x in lib12.slope(f['ev'], f['spd'], f['hs'], extra=P(f))])
def one(a, b):
    if len(np.unique(a['grp'])) < 50: a['grp'] = a['gm']                # ours: errors over games
    return dict(swings=swings(a), rise=rise(a), balls=balls(b))
if __name__ == '__main__':
    for q in sys.argv[1:]:
        if q == 'mlb': m = lib12.mlb(); json.dump(one(lib9b.mlb(), sub(m, ~m['ip'] | np.isfinite(m['dep']))), open(H + '/mlbj.json', 'w')); continue
        a, s = q.rsplit('-', 1); json.dump(one(lib9b.ours(a, [int(s)]), lib12.ours(a, [int(s)])), open(f'{H}/out/seasons/{q}.sj.json', 'w')); print(q)
