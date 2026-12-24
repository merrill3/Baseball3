# Shared by the reader's scripts: pitches of the engine (dump.js) and of MLB (load.py) in one form.
import numpy as np, pandas as pd, os
T = ['FF','SI','FC','SL','ST','CU','CH','FS']; NAME = {t: i for i, t in enumerate(T)} | {'KC': 5, 'SV': 5, 'FO': 7}; TG = np.array([0,0,0,1,1,1,2,2]); R = 1.45 / 12; W = .83
CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]
DT = np.dtype([('px','<f4'),('z','<f4'),('pid','<u4'),('bid','<u4'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('f','u1'),('cs','u1'),('o','u1')])
def finish(d, bot, top):                                            # u: feet to the batter's side; v: -1..1 in the zone, beyond it feet off the edge added
    mid, half = (bot + top) / 2, (top - bot) / 2; y = d['z'] - mid; d['u'] = np.where(d['sl'] == 1, d['px'], -d['px']); d['v'] = np.where(abs(y) <= half, y / half, np.sign(y) * (1 + abs(y) - half))
    d['edge'] = np.maximum(abs(d['px']) - W, abs(y) - half); d['zone'] = d['edge'] <= 0; d['c'] = 3 * d['b'].astype(int) + d['s']; d['same'] = d['sl'] == d['tl']; d['g'] = TG[d['t']]; return d
def engine(D, arm, seeds):
    a = np.concatenate([np.fromfile(f'{D}/{arm}-{s}.pit', DT) for s in seeds]); d = {k: a[k] for k in DT.names if k not in ('f', 'o')}; f = a['f']
    for k, m in (('sw',1),('wh',2),('ip',4),('pa',8),('bb',16),('k',32),('hb',64)): d[k] = (f & m) > 0
    d['seed'] = np.concatenate([np.full(os.path.getsize(f'{D}/{arm}-{s}.pit') // 24, s) for s in seeds]); d['cs'] = d['cs'] == 1; return finish(d, 1.6, 3.5)
def mlb(f, years, extra=()):                                         # regular pitches with a place; bunts, pitchouts and automatic calls out
    q = pd.read_pickle(f); q = q[q.y.isin(years) & q.pitch_type.isin(list(NAME)) & (q.balls < 4) & (q.strikes < 3) & (q.bunt != 1) & ~q.description.isin(['pitchout','automatic_ball','automatic_strike','swinging_pitchout','foul_pitchout'])].dropna(subset=['plate_x','plate_z','sz_top','sz_bot'])
    ds, ev = q.description.astype(str).values, q.events.astype(str).values; n = lambda c: q[c].values
    d = dict(px=n('plate_x').astype('f4'), z=n('plate_z').astype('f4'), pid=n('pitcher'), bid=n('batter'), t=q.pitch_type.astype(str).map(NAME).values.astype('u1'), b=n('balls').astype('u1'), s=n('strikes').astype('u1'), sl=(q.stand.astype(str).values == 'L').astype('u1'), tl=(q.p_throws.astype(str).values == 'L').astype('u1'),
        sw=n('swing') == 1, wh=n('whiff') == 1, ip=n('inplay') == 1, cs=ds == 'called_strike', hb=ds == 'hit_by_pitch', bb=ev == 'walk', k=np.isin(ev, ['strikeout', 'strikeout_double_play']), y=n('y'))
    for c in extra: d[c] = n(c)
    return finish(d, n('sz_bot') - R, n('sz_top') + R)
def cell(d):                                                          # count x type group x 2-D place
    x = np.clip(np.floor((d['u'] + 2.1) / .2), 0, 20).astype(int); y = np.clip(np.floor((d['v'] + 2.8) / .2), 0, 27).astype(int); return ((d['c'] * 3 + d['g']) * 2 + d['same']) * 21 * 28 + x * 28 + y
NC = 12 * 3 * 2 * 21 * 28
def surface(d, w=None):                                               # swing chance by cell, thin cells leaning on the same place over both sides, then all counts with the same strikes
    c = cell(d); n = np.bincount(c, w, NC).reshape(4, 3, 3, 2, 21, 28); s = np.bincount(c, d['sw'] * (1. if w is None else w), NC).reshape(n.shape)
    p0 = (s.sum((0, 1, 2, 3)) + 1) / (n.sum((0, 1, 2, 3)) + 2); f = lambda a, ax: a.sum(ax, keepdims=True); p1 = (f(s, (0, 3)) + 20 * p0) / (f(n, (0, 3)) + 20); p2 = (f(s, 3) + 20 * p1) / (f(n, 3) + 20); return ((s + 20 * p2) / (n + 20)).ravel()
# A finer one: all eight types, bins that start at the zone's edges, thin cells leaning on type by strikes, then type group.
OUT = [.15, .3, .45, .65, .9, 1.3]; IN = [.13, .38, .62]; UE = np.array(sorted([W + o for o in [0] + OUT] + [-W - o for o in [0] + OUT] + IN + [-i for i in IN])); VE = np.array(sorted([1 + o for o in [0] + OUT] + [-1 - o for o in [0] + OUT] + [.2, .5, .8, -.2, -.5, -.8])); NU, NV = len(UE) + 1, len(VE) + 1; N2 = 12 * 8 * 2 * NU * NV
def cell2(d): return (((d['c'] * 8 + d['t']) * 2 + d['same']) * NU + np.searchsorted(UE, d['u'])) * NV + np.searchsorted(VE, d['v'])
def surface2(d, k=15, what='sw', on=None):
    c = cell2(d); w = None if on is None else d[on] * 1.; n = np.bincount(c, w, N2).reshape(4, 3, 8, 2, NU, NV); s = np.bincount(c, d[what] * (1. if w is None else w), N2).reshape(n.shape); fast = np.array([[1 if TG[a] == TG[b] else 0 for b in range(8)] for a in range(8)], float)
    g = lambda a: np.einsum('bstduv,qt->bsqduv', a, fast); f = lambda a, ax: a.sum(ax, keepdims=True); p0 = (f(s, (0, 1, 2, 3)) + 1) / (f(n, (0, 1, 2, 3)) + 2)
    p = (f(g(s), (0, 3)) + k * p0) / (f(g(n), (0, 3)) + k); p = (f(s, (0, 3)) + k * p) / (f(n, (0, 3)) + k); p = (f(s, 3) + k * p) / (f(n, 3) + k); return ((s + k * p) / (n + k)).ravel()
# The one used: as surface2, but the place's own rate (type by strikes) is first moved to each count's level (count x type group x in or out of the zone), so thin cells at 3-0 or 2-0 don't borrow the swings of 0-0.
def surface3(d, k=15, on=None):
    c = cell2(d); w = np.ones(len(c)) if on is None else d[on] * 1.; sh = (4, 3, 8, 2, NU, NV); n = np.bincount(c, w, N2).reshape(sh); s = np.bincount(c, d['sw'] * w, N2).reshape(sh); fast = np.array([[1. if TG[a] == TG[b] else 0 for b in range(8)] for a in range(8)]); f = lambda a, ax: a.sum(ax, keepdims=True); g = lambda a: np.einsum('bstduv,qt->bsqduv', a, fast)
    p = (f(s, (0, 1, 2, 3)) + 1) / (f(n, (0, 1, 2, 3)) + 2); p = (f(g(s), (0, 3)) + k * p) / (f(g(n), (0, 3)) + k); p = (f(s, (0, 3)) + k * p) / (f(n, (0, 3)) + k); p = np.broadcast_to(np.clip(p, 1e-4, 1 - 1e-4), sh); L = np.log(p / (1 - p)); inz = np.zeros((NU, NV), bool); iu, iv = np.searchsorted(UE, 0.), np.searchsorted(VE, 0.); uo = np.concatenate([[-9], UE, [9]]); vo = np.concatenate([[-9], VE, [9]]); inz[:] = ((uo[:-1] >= -W) & (uo[1:] <= W))[:, None] & ((vo[:-1] >= -1) & (vo[1:] <= 1))[None, :]
    q = p.copy()
    for b in range(4):
        for st in range(3):
            for tg in range(3):
                for z in (True, False):
                    ix = np.ix_([b], [st], np.where(TG == tg)[0], [0, 1]); N, T0, l = n[ix][0, 0][..., inz == z], s[ix][0, 0][..., inz == z].sum(), L[ix][0, 0][..., inz == z]; lo, hi = -6., 6.
                    for _ in range(40):
                        m = (lo + hi) / 2; lo, hi = (m, hi) if (N / (1 + np.exp(-(l + m)))).sum() < T0 else (lo, m)
                    for t in np.where(TG == tg)[0]:
                        for sd in (0, 1): q[b, st, t, sd][inz == z] = 1 / (1 + np.exp(-(L[b, st, t, sd][inz == z] + m)))
    q = (f(s, 3) + k * q) / (f(n, 3) + k); return ((s + k * q) / (n + k)).ravel()
