# Swings of a recorded season (.rec, .s9, .s14) as arrays, and MLB's at the same six places.   from lib14 import *
import numpy as np, os, glob, pandas as pd; from scipy.special import ndtr
S = os.environ.get('SCR', '/tmp/claude-0/s/460646025997/scratchpad'); PL = ['fast high', 'fast mid', 'fast low', 'slow high', 'slow mid', 'slow low']
MLBD = np.array([.81, .33, .40, .64, .53, 1.06]); AA = 3.35  # points a degree (uppercut.py), one SD of hitters' attack angle
ZB, ZT = 1.6 + 1.45 / 12, 3.5 - 1.45 / 12  # our zone as the engine's cache writes it (engine.js, ruleZone)
def ours(arm, seeds):
    L = []
    for s in seeds:
        p = f'{S}/pit/{arm}-{s}'; a = np.fromfile(p + '.s9', 'f4').reshape(-1, 18).astype(float); b = np.fromfile(p + '.s14', 'f4').reshape(-1, 5).astype(float); assert len(a) == len(b)
        d = pd.DataFrame(dict(t=a[:, 0].astype(int), k=a[:, 1].astype(int), mean=a[:, 2], sd=b[:, 4] * a[:, 8] * a[:, 9], R=a[:, 11], core=a[:, 12], v=a[:, 13], miss=100. * (a[:, 15] == 0), res=a[:, 15].astype(int), ins=a[:, 16], z=a[:, 17], id=b[:, 0].astype(int) + 100000 * s, sp=b[:, 1], hl=b[:, 2], con=b[:, 3], seed=s)); L.append(d)
    d = pd.concat(L, ignore_index=True); d['fast'] = d.t < 3; d['h'] = (d.z - ZB) / (ZT - ZB); d['pl'] = np.where(d.h > .66, 0, np.where(d.h >= .33, 1, 2)) + np.where(d.fast, 0, 3); return d
def pm(d, mul=1.): s = d.sd.values * mul; return 100 * np.where(d.R > 0, 1 - (ndtr((d.R - d['mean']) / s) - ndtr((-d.R - d['mean']) / s)), 1.)
def wls(X, y, w, i):
    X, y, w = [np.asarray(v, float) for v in X], np.asarray(y, float), np.asarray(w, float)
    X = np.column_stack([np.ones(len(y))] + X); A = np.linalg.inv(X.T @ (X * w[:, None])); b = A @ (X.T @ (w * y)); e = y - X @ b; U = pd.DataFrame(X * (w * e)[:, None]).groupby(i).sum().values; return b, np.sqrt(np.diag(A @ (U.T @ U) @ A))
