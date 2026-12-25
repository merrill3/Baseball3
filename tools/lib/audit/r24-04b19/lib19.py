# Our swings of a recorded season, every one (.rec, .s9, .s12, .s14), and MLB's (mlb19.pkl, prep19.py) in the same cells.   PIT=.. from lib19 import *
import numpy as np, os, pandas as pd
PIT = os.environ.get('PIT', '.'); ZB, ZT = 1.6 + 1.45 / 12, 3.5 - 1.45 / 12; OB = [-1, 0, .25, .5, 1, 9]
RT = np.dtype([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('sd','<f4'),('jl','<f4'),('pid','<u4'),('bid','<u4'),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('cs','u1'),('evt','u1'),('inn','u1')])
P12 = 'offq core0 bat top along sq insf nbar tm dep kOff kBar kTime kLoc kDep nev ev0 out bar path isf lift0 raw core'.split()
def ours(arm, seeds, batsd=3.8, two=1.):
    L = []
    for s in seeds:
        p = f'{PIT}/{arm}-{s}'; r = np.fromfile(p + '.rec', RT); r = r[(r['f'] & 1) > 0]; a = np.fromfile(p + '.s9', '<f4').reshape(-1, 18); w = np.fromfile(p + '.s12', '<f4').reshape(-1, 24); q = np.fromfile(p + '.s14', '<f4').reshape(-1, 5); assert len(r) == len(a) == len(w) == len(q)
        d = pd.DataFrame({k: w[:, i].astype(float) for i, k in enumerate(P12)}); d['raw0'] = d.raw
        d = d.assign(seed=s, t=r['t'].astype(int), k=r['s'].astype(int), balls=r['b'].astype(int), pid=r['pid'], id=q[:, 0].astype(int) + 100000 * s, px=r['px'].astype(float), z=r['z'].astype(float), L=r['sl'] == 1, whiff=(r['f'] & 2) > 0, inplay=(r['f'] & 4) > 0, ev=r['ev'].astype(float), la=r['la'].astype(float), evt=r['evt'].astype(int), tm=a[:, 10].astype(float) * 80, v=a[:, 13].astype(float), u=(a[:, 8].astype(float) - 1) / .005, sp=q[:, 1].astype(float), con=q[:, 3].astype(float)); d['foul'] = ~d.whiff & ~d.inplay; L.append(d)
    d = pd.concat(L, ignore_index=True); d['two'] = d.k == 2; d['fast'] = d.t < 3; d['h'] = (d.z - ZB) / (ZT - ZB); d['ins'] = np.where(d.L, 1, -1) * d.px; d['off'] = np.maximum(d.px.abs() - .83, np.maximum(-d.h * 2, (d.h - 1) * 2)).clip(lower=0); d['edge'] = np.maximum(d.px.abs() - .83, np.maximum(1.6 - d.z, d.z - 3.5)).clip(lower=0)
    d['ob'] = pd.cut(d.off, OB, labels=False); d['x'] = batsd * d.u - two * d.two; return d
def own(x, i): return x - pd.Series(np.asarray(x)).groupby(np.asarray(i)).transform('median').values
def cells(d): return d.fast.astype(int).values * 0 + (~d.fast).astype(int).values * 10 + d.two.astype(int).values * 5 + d.ob.values   # 20 cells
CUT = [-16, -12, -8, -4, 0, 4]
def curve(b, g, n): N = np.maximum(np.bincount(g, minlength=n), 1); return np.column_stack([np.bincount(g, b < c, minlength=n) / N for c in CUT])
