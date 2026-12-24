# Shared by step 4b4's scripts: a pitch's place against the zone, the seven regions the gates read, and MLB's rates at given places.
# a, b: feet past the zone's side and past its top or bottom (below 0: inside). u: toward the batter; v: up. MLB's zone is each batter's own, padded by a ball's radius, as the engine's is.
import numpy as np, os
T = ['FF','SI','FC','SL','ST','CU','CH','FS']; NAME = {t: i for i, t in enumerate(T)} | {'KC': 5, 'SV': 5, 'FO': 7}; TG = np.array([0,0,0,1,1,1,2,2]); R = 1.45 / 12; W = .83; BOT, TOP = 1.6, 3.5; CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]
DT = np.dtype([('px','<f4'),('z','<f4'),('pid','<u4'),('bid','<u4'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('f','u1'),('cs','u1'),('o','u1')])
def place(d, bot, top):
    d['a'] = abs(d['px']) - W; d['bb_'] = np.maximum(bot - d['z'], d['z'] - top); d['up'] = d['z'] > (bot + top) / 2; d['h'] = (d['z'] - bot) / (top - bot); d['u'] = np.where(d['sl'] == 1, d['px'], -d['px']); d['c'] = 3 * d['b'].astype(int) + d['s']; d['g'] = TG[d['t']]; d['take'] = ~d['sw'] & ~d['hb']; return d
def regions(d):
    a, b = d['a'], d['bb_']; e = np.maximum(a, b); two = (a > 0) & (b > 0); return {'off2': two & (e <= .3), 'off1': ~two & (e > 0) & (e <= .3), 'inc': (a <= 0) & (b <= 0) & (a > -.3) & (b > -.3), 'chase': e > 0, 'zone': e <= 0}
def mlb(npz, years):
    z = np.load(npz); m = np.isin(z['y'], list(years)); d = {k: z[k][m] for k in z.files}; return place(d, d['bot'].astype('f4'), d['top'].astype('f4'))
def pit(files):                                                       # the engine's pitches, dump.js's file
    x = np.concatenate([np.fromfile(f, DT) for f in files]); f = x['f']; d = {k: x[k] for k in ('px','z','t','b','s','sl','tl')}; d['sw'] = (f & 1) > 0; d['hb'] = (f & 64) > 0; d['cs'] = x['cs'] == 1; return place(d, BOT, TOP)
# Cells. Fine: the edges by 0.05 ft, for the umpire (place only). Broad: by 0.1 ft near the edge, all the way out, for swings (x count, type group).
def cut(d, step, far):
    k = int(round(.3 / step)); lad = [-.3 + step * i for i in range(2 * k + 1)] + far; n = len(lad)                      # rungs past an edge, from 0.3 ft inside it outward
    ra, rb = np.searchsorted(lad, d['a'], 'left'), np.searchsorted(lad, d['bb_'], 'left'); mu, mv = np.clip(((d['u'] + .53) / 1.06 * 3).astype(int), 0, 2), np.clip((d['h'] * 3).astype(int), 0, 2)
    x = np.where(ra == 0, 2 * n + mu, (ra - 1) + n * (d['u'] > 0)); y = np.where(rb == 0, 2 * n + mv, (rb - 1) + n * d['up']); N = 2 * n + 3; return x * N + y, N * N
def ucell(d): return cut(d, .05, [])
def scell(d): return cut(d, .1, [.45, .65, .9, 1.3])
class Calls:                                                           # MLB's called strikes on takes, by place alone
    def __init__(s, d, w=None):
        c, N = ucell(d); t = d['take']; q = None if w is None else w[t] * 1.; n = np.bincount(c[t], q, N); k = np.bincount(c[t], d['cs'][t] * (1. if q is None else q), N); s.p = np.where(n > 0, k / np.maximum(n, 1e-9), np.nan)
    def at(s, d): return s.p[ucell(d)[0]]
class Swings:                                                          # MLB's swings: a level for each count x type group, a value for each place x type group x (two strikes or not); logistic, so both margins are met exactly
    def key(s, d): c, N = scell(d); return d['c'] * 3 + d['g'], (c * 3 + d['g']) * 2 + (d['s'] == 2), N * 6
    def __init__(s, d, w=None):
        i, j, N = s.key(d); u, inv = np.unique(i.astype(np.int64) * N + j, return_inverse=True); q = None if w is None else w * 1.; n = np.bincount(inv, q); k = np.bincount(inv, d['sw'] * (1. if q is None else q)); i, j = u // N, u % N; s.A = np.zeros(36); s.B = np.zeros(N); sg = lambda x: 1 / (1 + np.exp(-np.clip(x, -30, 30)))
        for it in range(60):
            p = sg(s.A[i] + s.B[j]); s.B += np.clip((np.bincount(j, k - n * p, N) - .3 * s.B) / (np.bincount(j, n * p * (1 - p), N) + .3), -1.5, 1.5); p = sg(s.A[i] + s.B[j]); s.A += np.clip(np.bincount(i, k - n * p, 36) / (np.bincount(i, n * p * (1 - p), 36) + 1e-6), -1.5, 1.5)
        s.sg = sg
    def at(s, d): i, j, _ = s.key(d); return s.sg(s.A[i] + s.B[j])
GATES = [('1', 'off2', 'cs'), ('2', 'off1', 'cs'), ('3', 'inc', 'cs'), ('4', 'off2', 'sw'), ('5', 'off1', 'sw'), ('6', 'inc', 'sw'), ('7a', 'chase', 'sw'), ('7b', 'zone', 'sw')]
WORDS = {'1': 'called strikes on takes just off two edges', '2': '... just off one edge', '3': '... just inside a corner', '4': 'swings just off two edges', '5': '... just off one edge', '6': '... just inside a corner', '7a': 'swings off the plate (chase)', '7b': 'swings in the zone'}
def rnd(d, r):                                                         # feet from the zone with round corners of radius r (0: the box)
    a, b = d['a'], d['bb_']; return np.where((a > -r) & (b > -r), np.hypot(np.maximum(a + r, 0), np.maximum(b + r, 0)) - r, np.maximum(a, b)) if r > 0 else np.maximum(a, b)
