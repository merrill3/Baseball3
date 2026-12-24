# Shared by step 4b9: MLB's swings (mine.npz, r24-04b8/reader/mine.py) and ours (.rec with .s9, probe9.py) as the same columns, the places the rule names, and helpers.   SCR=SCRATCH holds mine.npz, mlbx.npz, site/ (scikit-learn)
#   A swing ends as a miss, a foul or a ball in play. u: feet toward the batter from the plate's middle; a, v: feet past the side and past the top or bottom (below 0: inside), with the ball's radius in the zone, as the engine's; height past the zone's middle by its own half.
import sys, os, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S = os.environ.get('SCR', ''); sys.path.append(S + '/site'); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; RB = 1.45 / 12; HW = .83; CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]
RT = np.dtype([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('sd','<f4'),('jl','<f4'),('pid','<u4'),('bid','<u4'),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('cs','u1'),('evt','u1'),('inn','u1')])
C9 = 'q_ty q_st mean kk csd mm bb ch eff short tv r0 core spd off res in_ z_'.split()   # named apart from the places' own a, v, b, u
def place(d, bot, top):
    d['u'] = np.where(d['sl'], d['px'], -d['px']); d['a'] = abs(d['px']) - HW; d['v'] = np.maximum(bot - d['z'], d['z'] - top); d['up'] = d['z'] > (bot + top) / 2; d['e'] = np.maximum(d['a'], d['v']); d['s'] = d['c'] % 3; d['same'] = d['sl'] == d['tl']; return d
def sub(d, m): return {k: x[m] for k, x in d.items() if isinstance(x, np.ndarray) and len(x) == len(m)}
def mlb(years, swings=True):                                           # no bunts; type and place known
    z = np.load(S + '/mine.npz'); m = np.isin(z['y'], years) & z['ok'] & (z['t'] < 8) & np.isfinite(z['px'] + z['z'] + z['top'] + z['bot']); m = m & z['sw'] if swings else m
    d = {k: z[k][m] for k in 'y gm ab pn bid pid t c px z top bot v sl tl sw wh foul ip'.split()}; d['spd'] = d.pop('v'); d['c'] = d['c'].astype(int); d['t'] = d['t'].astype(int); d['grp'] = d['gm']; return place(d, d['bot'] - RB, d['top'] + RB)
def eng(dir, arm, seeds, swings=True):
    X = [np.fromfile(f'{dir}/{arm}-{s}.rec', RT) for s in seeds]; x = np.concatenate(X); d = {k: x[k] for k in RT.names}; f = d['f']; d['grp'] = np.repeat(seeds, [len(q) for q in X]); d['c'] = 3 * d['b'].astype(int) + d['s']; d['t'] = d['t'].astype(int); d['sl'] = d['sl'] == 1; d['tl'] = d['tl'] == 1; d['cs_'] = d.pop('cs') == 1
    for k, i in (('sw', 1), ('wh', 2), ('ip', 4), ('pa', 8), ('hb', 64)): d[k] = (f & i) > 0
    d['foul'] = d['sw'] & ~d['wh'] & ~d['ip']; place(d, 1.6, 3.5)
    if not swings: return d
    d = sub(d, d['sw']); w = np.concatenate([np.fromfile(f'{dir}/{arm}-{s}.s9', '<f4').reshape(-1, 18) for s in seeds]).astype(float); assert len(w) == len(d['t']), (len(w), len(d['t'])); assert (w[:, 0] == d['t']).all() and np.allclose(w[:, 16], d['u'], atol=1e-3)
    for n, k in enumerate(C9): d[k] = w[:, n]
    return d
E = .3                                                                 # a band of 0.3 ft (3.6 in) each side of the edge
def places(d):                                                         # the places the rule names; only the first four groups may overlap
    a, v, u, up = d['a'], d['v'], d['u'], d['up']; i = u > 0; mid = v < -E
    return {'inside, just off': (a > 0) & (a <= E) & i & (v <= 0), 'inside, just in': (a > -E) & (a <= 0) & i & mid, 'outside, just off': (a > 0) & (a <= E) & ~i & (v <= 0), 'outside, just in': (a > -E) & (a <= 0) & ~i & mid,
        'low, just off': (v > 0) & (v <= E) & ~up & (a <= 0), 'low, just in': (v > -E) & (v <= 0) & ~up & (a < -E), 'high, just off': (v > 0) & (v <= E) & up & (a <= 0), 'high, just in': (v > -E) & (v <= 0) & up & (a < -E),
        'off two edges': (a > 0) & (v > 0), 'just inside a corner': (a > -E) & (a <= 0) & (v > -E) & (v <= 0), 'middle': (a <= -E) & (v <= -E),
        'far inside': (a > E) & i & (v <= 0), 'far outside': (a > E) & ~i & (v <= 0), 'far low': (v > E) & ~up & (a <= 0), 'far high': (v > E) & up & (a <= 0)}
_S = None
def want9(d):                                                          # MLB's chance of a miss, and of a foul once met, at these places, counts and types
    global _S
    if _S is None: z = np.load(H + '/surf9.npz'); _S = z['miss'] / 1000., z['foul'] / 1000.
    i, j = np.clip(np.round((d['u'] + 3.5) / .05), 0, 140).astype(int), np.clip(np.round((np.where(d['up'], 1, -1) * (d['v'] + .95) + 3) / .05), 0, 120).astype(int); return _S[0][d['c'], d['t'], i, j], _S[1][d['c'], d['t'], i, j]
