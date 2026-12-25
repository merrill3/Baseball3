# Balls in play as one table, from MLB (balls.py), a toss (toss.js) or our own seasons (games.sh). Kinds: 0 out, 1 single, 2 double, 3 triple, 4 homer, 5 error.
import os, sys, numpy as np, pandas as pd; S = os.environ['SCR']
F = 'ev la sp pull L code fd land hang on outs t0 t1 tb dive r am'.split(); CK = np.array([0, 0, 0, 0, 0, 0, 0, 5, 1, 2, 3, 4]); EV = {'single': 1, 'double': 2, 'triple': 3, 'home_run': 4, 'field_error': 5}
LB = [-91, -40, -20, -12, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 50, 60, 91]; EB = [0, 60, 70, 80, 90, 95, 100, 105, 130]; CL = [-91, 10, 25, 50.0001, 91]; CN = ['grounders', 'liners', 'flies', 'pop-ups']
def mlb(which='mlball'): d = pd.read_pickle(f'{S}/{which}.pkl'); d = d[d.ev.notna() & d.la.notna()].copy(); d['k'] = d.events.map(EV).fillna(0).astype(int); d['pull'] = np.where(d.L > 0, d.sp, -d.sp); return d
def bip(f): a = np.fromfile(f, '<f4').reshape(-1, 17); d = pd.DataFrame(a.astype(float), columns=F); d['k'] = CK[d.code.astype(int)]; return d
def toss(f, M=None): a = np.fromfile(f, '<f4').reshape(-1, 18); d = pd.DataFrame(a[:, 1:].astype(float), columns=F); d['i'] = a[:, 0].astype(int); d = d[d.ev >= 0].copy(); d['k'] = CK[d.code.astype(int)]; return d
def cuts(x, B): return np.clip(np.digitize(x, B) - 1, 0, len(B) - 2)
def rates(d, c, n): N = np.bincount(c, minlength=n); return N, np.array([np.bincount(c, d.k.values == j, minlength=n) for j in range(6)]) / np.maximum(1, N)
