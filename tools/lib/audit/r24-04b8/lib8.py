# Shared by step 4b8: a season's pitches (.rec, r24-04b5/reader/rec.js) with, from a probe copy (.probe), what each swing choice rested on; MLB's chance of a swing at each (surface8.npz, like8.py); and the swing choice worked out again under other numbers.
import sys, os, math, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); BOT, TOP, HW = 1.6, 3.5, .83; T = ['FF','SI','FC','SL','ST','CU','CH','FS']; CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]
RT = np.dtype([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('sd','<f4'),('jl','<f4'),('pid','<u4'),('bid','<u4'),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('cs','u1'),('evt','u1'),('inn','u1')])
_S = None
def want8(d):                                                          # MLB's hitters at these places, counts and types
    global _S
    if _S is None: _S = np.load(H + '/surface8.npz')['p'] / 1000.
    i, j = np.clip(np.round((d['u'] + 3.5) / .05), 0, 140).astype(int), np.clip(np.round((d['z'] - 2.55 + 3) / .05), 0, 120).astype(int); return _S[d['c'], d['t'], i, j]
def rec(dir, arm, seeds, probe=False):
    X = [np.fromfile(f'{dir}/{arm}-{s}.rec', RT) for s in seeds]; x = np.concatenate(X); d = {k: x[k] for k in RT.names}; f = d['f']; d['seed'] = np.repeat(seeds, [len(v) for v in X]); d['sl'] = d['sl'] == 1; d['tl'] = d['tl'] == 1; d['cs'] = d['cs'] == 1; d['c'] = d['b'].astype(int) * 3 + d['s']
    for k, i in (('sw', 1), ('wh', 2), ('ip', 4), ('pa', 8), ('hb', 64)): d[k] = (f & i) > 0
    d['a'] = abs(d['px']) - HW; d['v'] = np.maximum(BOT - d['z'], d['z'] - TOP); d['e'] = np.maximum(d['a'], d['v']); d['u'] = np.where(d['sl'], d['px'], -d['px']); d['off'] = d['e'] > 0; d['zone'] = ~d['off']
    if probe:
        q = np.concatenate([np.fromfile(f'{dir}/{arm}-{s}.probe', '<f4').reshape(-1, 12) for s in seeds]); assert len(q) == len(x) and np.allclose(q[:, 0], d['px'], atol=1e-5), 'probe and pitches differ'
        for k, i in (('sx', 2), ('sz', 3), ('o', 4), ('nsd', 5), ('line', 7), ('tk', 8)): d[k] = q[:, i].astype(float)
    return d
_g = np.linspace(-6, 6, 4001); _p = np.array([.5 * (1 + math.erf(v / math.sqrt(2))) for v in _g]); Phi = lambda v: np.interp(v, _g, _p)
def edge(x, z, r=.82): a, b = abs(x) - HW, np.maximum(BOT - z, z - TOP); return np.where((a > -r) & (b > -r), np.hypot(np.maximum(a + r, 0), np.maximum(b + r, 0)) - r, np.maximum(a, b))
def swing(d, x=None, z=None, o=None, sd=None, out=.097, add=0): return (1 - np.minimum(1, d['tk'])) * Phi((d['line'] + add - edge(d['sx'] if x is None else x, d['sz'] if z is None else z) - (d['o'] if o is None else o) + out) / (d['nsd'] if sd is None else sd))
def cells(d): two = d['s'] == 2; return [('off', d['off']), ('in', d['zone']), ('off, 2 strikes', d['off'] & two), ('in, 2 strikes', d['zone'] & two)]
def bytype(d, y, m): return np.array([100 * y[m & (d['t'] == t)].mean() for t in range(8)])
row = lambda v, f='%+6.1f': ' '.join(f % x for x in v)
