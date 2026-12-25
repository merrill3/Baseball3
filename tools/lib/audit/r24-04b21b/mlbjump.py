# MLB's own jump between two names at the same pitch: pitches of either name whose speed, rise and side movement a straight split can't tell well apart; the name's effect with speed, movement, place, count and hitter's side held.   SCR=.. python3 mlbjump.py
from lib12 import *
import sys
z = np.load(S + '/s12.npz'); d = {k: z[k] for k in z.files}; L = np.where(d['tl'], -1, 1); hb = d['hb'] * L; hb = hb * np.sign(np.nanmean(hb[d['t'] == 0])); ff = {}
o = d['t'] == 0; key = d['pid'].astype(np.int64) * 10 + d['y'] - 2020; u, i = np.unique(key, return_inverse=True); n = np.bincount(i[o], minlength=len(u)); fb = np.bincount(i[o], d['spd'][o], minlength=len(u)) / np.maximum(n, 1); gap = d['spd'] - np.where(n >= 20, fb, np.nan)[i]
def fit(y, X, w): A = X.T @ X; V = np.linalg.pinv(A); b = V @ X.T @ y; e = y - X @ b; return b[-1], ((V @ (X.T * e**2) @ X @ V)[-1, -1])**.5
for a, b in (('CH', 'FS'), ('CH', 'FF'), ('CH', 'SI'), ('SL', 'ST'), ('SL', 'CU'), ('ST', 'CU'), ('FC', 'SL'), ('FF', 'FC'), ('FF', 'SI')):
    ia, ib = T.index(a), T.index(b); m = np.isin(d['t'], (ia, ib)) & np.isfinite(d['ivb'] + hb + d['spd'] + d['h']); Q = np.column_stack([d['spd'], d['ivb'], hb])[m]; q = (d['t'][m] == ib) * 1.; mu = [Q[q == k].mean(0) for k in (0, 1)]; W = np.linalg.inv(np.cov(Q[q == 0].T) + np.cov(Q[q == 1].T)); s = (Q - (mu[0] + mu[1]) / 2) @ W @ (mu[1] - mu[0]); from numpy.linalg import lstsq
    ln = s - s.mean(); p = np.clip(((mu[1] - mu[0]) @ W @ (mu[1] - mu[0])) / 2, .1, None); near = abs(s) < .25 * p; near &= True; ix = np.flatnonzero(m)[near]; k = (d['t'][ix] == ib) * 1.; h, px = d['h'][ix], np.where(d['L'][ix], d['px'][ix], -d['px'][ix]); pt = d['L'][ix] == d['tl'][ix]
    X = np.column_stack([np.ones(len(ix)), d['spd'][ix], d['ivb'][ix], hb[ix], h, h**2, h**3, px, px**2, px * h, h**2 * px**2, d['s'][ix] == 1, d['s'][ix] == 2, d['b'][ix], pt, k]).astype(float); r = []
    for y, mm in ((100. * d['wh'][ix], np.ones(len(ix), bool)), (100. * d['foul'][ix], ~d['wh'][ix]), (d['ev'][ix], d['ip'][ix] & np.isfinite(d['ev'][ix] + d['la'][ix])), (d['la'][ix], d['ip'][ix] & np.isfinite(d['ev'][ix] + d['la'][ix]))): r.append(fit(y[mm], X[mm], None))
    print('%s > %s: %6d and %6d swings in the middle; %s less %s, all else held: misses %+.1f (%.1f), fouls %+.1f (%.1f), exit speed %+.1f (%.1f), launch %+.1f (%.1f)' % (a, b, (k == 0).sum(), (k == 1).sum(), b, a, *sum(r, ())))
