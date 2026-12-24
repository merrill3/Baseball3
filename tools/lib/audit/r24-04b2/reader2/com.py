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
    d['seed'] = np.concatenate([np.full(os.path.getsize(f'{D}/{arm}-{s}.pit') // 24, s) for s in seeds]); return finish(d, 1.6, 3.5)
def mlb(f, years, extra=()):                                         # regular pitches with a place; bunts, pitchouts and automatic calls out
    q = pd.read_pickle(f); q = q[q.y.isin(years) & q.pitch_type.isin(list(NAME)) & (q.balls < 4) & (q.strikes < 3) & (q.bunt != 1) & ~q.description.isin(['pitchout','automatic_ball','automatic_strike','swinging_pitchout','foul_pitchout'])].dropna(subset=['plate_x','plate_z','sz_top','sz_bot'])
    ds, ev = q.description.astype(str).values, q.events.astype(str).values; n = lambda c: q[c].values
    d = dict(px=n('plate_x').astype('f4'), z=n('plate_z').astype('f4'), pid=n('pitcher'), bid=n('batter'), t=q.pitch_type.astype(str).map(NAME).values.astype('u1'), b=n('balls').astype('u1'), s=n('strikes').astype('u1'), sl=(q.stand.astype(str).values == 'L').astype('u1'), tl=(q.p_throws.astype(str).values == 'L').astype('u1'),
        sw=n('swing') == 1, wh=n('whiff') == 1, ip=n('inplay') == 1, cs=ds == 'called_strike', hb=ds == 'hit_by_pitch', bb=ev == 'walk', k=np.char.startswith(ev, 'strikeout'), y=n('y'))
    for c in extra: d[c] = n(c)
    return finish(d, n('sz_bot') - R, n('sz_top') + R)
def cell(d):                                                          # count x type group x 2-D place
    x = np.clip(np.floor((d['u'] + 2.1) / .2), 0, 20).astype(int); y = np.clip(np.floor((d['v'] + 2.8) / .2), 0, 27).astype(int); return ((d['c'] * 3 + d['g']) * 2 + d['same']) * 21 * 28 + x * 28 + y
NC = 12 * 3 * 2 * 21 * 28
def surface(d, w=None):                                               # swing chance by cell, thin cells leaning on the same place over both sides, then all counts with the same strikes
    c = cell(d); n = np.bincount(c, w, NC).reshape(4, 3, 3, 2, 21, 28); s = np.bincount(c, d['sw'] * (1. if w is None else w), NC).reshape(n.shape)
    p0 = (s.sum((0, 1, 2, 3)) + 1) / (n.sum((0, 1, 2, 3)) + 2); f = lambda a, ax: a.sum(ax, keepdims=True); p1 = (f(s, (0, 3)) + 20 * p0) / (f(n, (0, 3)) + 20); p2 = (f(s, 3) + 20 * p1) / (f(n, 3) + 20); return ((s + 20 * p2) / (n + 20)).ravel()
