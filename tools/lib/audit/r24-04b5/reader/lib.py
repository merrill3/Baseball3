# The second reader's own shared code: both sides as the same columns. Places use MLB's own rule-book zone a batter, padded by the ball's radius; the engine's zone is 1.6 to 3.5 ft, already padded.
#   MLB is compared at like places by smoothing on a grid (feet past the side edge, and height as a share of the zone with feet past its top and bottom), not by the trial's cells: an independent check.
import sys, numpy as np
HW = .83; RB = 1.45 / 12; T = ['FF','SI','FC','SL','ST','CU','CH','FS']; CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]; G = np.array([0, 0, 0, 1, 1, 1, 2, 2, 9, 9])
RT = np.dtype([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('sd','<f4'),('jl','<f4'),('pid','<u4'),('bid','<u4'),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('cs','u1'),('evt','u1'),('inn','u1')])
def place(d, bot, top):
    d['a'] = abs(d['px']) - HW; d['v'] = np.maximum(bot - d['z'], d['z'] - top); d['e'] = np.maximum(d['a'], d['v']); d['h'] = (d['z'] - bot) / (top - bot); d['low'] = d['h'] < .5; d['u'] = np.where(d['sl'], d['px'], -d['px']); d['c'] = d['b'].astype(int) * 3 + d['s']; d['g'] = G[d['t']]
    off = d['e'] > 0; two = (d['a'] > 0) & (d['v'] > 0); d['off2'] = two & (d['e'] <= .3); d['off1'] = off & ~two & (d['e'] <= .3); d['inc'] = (d['a'] <= 0) & (d['v'] <= 0) & (d['a'] > -.3) & (d['v'] > -.3); d['zone'] = ~off; d['off'] = off; d['tk'] = ~d['sw'] & ~d['hb']; return d
def mlb(f, years, keep=lambda z: True):                                # pitches the game could throw: no bunts, pitchouts, automatic calls or intentional balls; type and place known
    z = np.load(f); m = np.isin(z['y'], years) & (z['o'] < 9) & ~z['bunt'] & (z['t'] < 9) & np.isfinite(z['px'] + z['z'] + z['top'] + z['bot']); d = {k: z[k][m] for k in z.files}
    d['sw'] = np.isin(d['o'], (3, 4, 5)); d['wh'] = d['o'] == 3; d['hb'] = d['o'] == 6; d['cs'] = d['o'] == 2; d['ip'] = d['o'] == 5; k = d['gm'].astype('i8') * 1000 + d['ab']; d['pa'] = np.r_[k[1:] != k[:-1], True]; return place(d, d['bot'] - RB, d['top'] + RB)
def eng(dir, arm, seeds):
    X = [np.fromfile(f'{dir}/{arm}-{s}.rec', RT) for s in seeds]; sd = np.repeat(seeds, [len(x) for x in X]); x = np.concatenate(X); d = {k: x[k] for k in RT.names}; f = d['f']; d['seed'] = sd; d['sl'] = d['sl'] == 1; d['tl'] = d['tl'] == 1
    for k, i in (('sw', 1), ('wh', 2), ('ip', 4), ('pa', 8)): d[k] = (f & i) > 0
    d['hb'] = (f & 64) > 0; d['cs'] = d['cs'] == 1; return place(d, 1.6, 3.5)
def cell(d, st):                                                       # place cells of about st feet: signed distance past the side toward the batter and away, by the same up and down
    def ax(p, lo): q = np.clip(np.floor((p + .6) / st), 0, None).astype(int); n = int(round((1.8 + .6) / st)); return np.minimum(q, n), n + 1
    x, n = ax(d['a'], 0); y, _ = ax(d['v'], 0); return ((x * 2 + (d['u'] > 0)) * n + y) * 2 + d['low'], n * n * 4
def like(mm, my, ee, st, keys, prior=20):                              # MLB's rate of my at the engine pitches ee: a cell of place x keys, shrunk to the place alone where it is thin
    cm, N = cell(mm, st); ce, _ = cell(ee, st); base = np.bincount(cm, my, N); n0 = np.bincount(cm, minlength=N); p0 = (base + 1 * my.mean()) / (n0 + 1); km = keys(mm); ke = keys(ee); K = int(max(km.max(), ke.max())) + 1
    n = np.bincount(cm * K + km, minlength=N * K); k = np.bincount(cm * K + km, my, N * K); r = np.bincount(km, my, K) / np.maximum(1e-9, np.bincount(km, p0[cm], K)); r = np.where(np.bincount(km, minlength=K) > 0, r, 1); pr = np.clip(p0[ce] * r[ke], 0, .999); i = ce * K + ke; return (k[i] + prior * pr) / (n[i] + prior)
def sub(d, m): return {k: v[m] for k, v in d.items()}
