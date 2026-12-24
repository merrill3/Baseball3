# The levers by arithmetic: every ball we put in play worked out again with the losses changed, nothing redrawn (who stays fair doesn't move).   arith.py ARM:SEED [fit]
#   inch a: the off-centre loss counted in shares of core^(1-a) x ref^a inches (a 1: in inches; 0: today). loss: offLoss. dep: the exit speed kept by depth (knots AT). la: degrees by depth, a line (deg an inch) capped, or None: today's. time: timeLoss. perms: the bar's timing part.
from lib12 import *
from scipy.optimize import least_squares
AT = np.array([10., 20, 26, 32, 38, 44, 55]); LAT = ([-5, 23.51, 27.98, 31.92, 36.58, 71.59], [-21.36, -3.77, 8.69, 9.87, 4.38, -2.46]); LOSS0 = ([-1.73, 25.62, 29.3, 32.78, 37.1, 67.59], [1.04, .9208, .992, .9876, 1.0794, 1.0552])
def play(d, inch=0, ref=1.65, loss=.34, dep=None, la=None, time=.245, perms=.18, lift=None, lvl=1.):
    core = d['core0'] ** (1 - inch) * ref ** inch; kO = 1 - np.minimum(.9, d['sq'] * loss * (1 + 1.9 * np.maximum(0, d['out'])) * np.abs(d['offq'] / core) ** 2.25)
    b = 11 * d['ins'] + perms * d['tm'] + d['nbar']; kB = 1 - np.minimum(.9, d['sq'] * .135 * np.abs(b / 10) ** 1.8 * np.where(b > 0, 1.35, 1)); kT = 1 - d['sq'] * time * (d['tm'] / 80) ** 2
    kD = np.interp(d['dep'], *LOSS0) if dep is None else np.interp(d['dep'], AT, dep); ev = lvl * d['top'] * kO * kB * kT * kD + d['nev']; a = d['la'].copy()
    if la is not None: a = np.clip(a - np.interp(d['dep'], *LAT) + la[0] + la[1] * np.clip(d['dep'] - 30, -25, la[2] if len(la) > 2 else 12), -80, 89)
    if lift is not None: a = np.clip(a + np.asarray(lift)[d['t']], -80, 89)
    return np.maximum(20, ev), a
def held(d, v): _, i = np.unique(d['hs'], return_inverse=True); return v - (np.bincount(i, v) / np.bincount(i))[i] + v.mean()
DE = [-20, 18, 22, 26, 30, 34, 38, 42, 90]; LE = [-91, 0, 10, 25, 50, 91]
def cells(d, ev, la): v = held(d, ev); i = np.digitize(d['dep'], DE[1:-1]) * 5 + np.digitize(la, LE[1:-1]); n = np.bincount(i, minlength=40); return np.bincount(i, v, minlength=40) / np.maximum(n, 1), n, v
def dmean(d, v, w=None): i = np.digitize(d['dep'], DE[1:-1]); return np.bincount(i, v, minlength=8) / np.bincount(i, minlength=8)
def ty(d, v): return np.bincount(d['t'], v, minlength=8) / np.bincount(d['t'], minlength=8)
def mlbip(): A = mlb(); return sub(A, A['ip'] & A['comp'] & np.isfinite(A['ev'] + A['dep'] + A['la']))
