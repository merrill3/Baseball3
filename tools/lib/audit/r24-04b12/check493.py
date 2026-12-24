# 493 checked with my own code: misses by height for four-seamers and changeups (0.25 ft bins over the zone's middle), and the bat's middle and spread turned back from misses and the side fouled.   python3 check493.py s12.npz [REC_DIR ARM SEED]
import sys, numpy as np
from math import erf
z = np.load(sys.argv[1]); m = np.isin(z['y'], (2024, 2025)) & (abs(z['px']) < .83); d = {k: z[k][m] for k in ('t', 'h', 'wh', 'foul', 'ip', 'la', 'y', 's')}; E = np.arange(-1.25, 1.26, .25); N = lambda x: .5 * (1 + erf(x / 2 ** .5)); R = 2.75
def solve(miss, under):                                                # the bat passes over the ball by N(mu, sd) inches and reaches 2.75: miss share, and of fouls (tipped at 1.5 to 2.75, either side) the share met from under (off < 0)
    best = (9, 0, 0)
    for sd in np.arange(1.0, 4.5, .04):
        for mu in np.arange(-4, 4.01, .08):
            hi, lo = N((R - mu) / sd), N((-R - mu) / sd); c = hi - lo; u, o = N((-1.5 - mu) / sd) - lo, hi - N((1.5 - mu) / sd); e = (1 - c - miss) ** 2 + .25 * (u / (u + o + 1e-9) - under) ** 2
            if e < best[0]: best = (e, mu, sd)
    return best
def show(name, d, side):
    for t, n in ((0, 'four-seamers'), (6, 'changeups')):
        X, Y = [], []; print(f'{name}, {n}: height ft, swings, missed %, of fouls met from under %, middle in, spread in')
        for a, b in zip(E[:-1], E[1:]):
            q = (d['t'] == t) & (d['h'] >= a) & (d['h'] < b); k = q.sum()
            if k < 250: continue
            miss = d['wh'][q].mean(); un, ov = side(d, q); u = un / max(1, un + ov); e, mu, sd = solve(miss, u); X.append((a + b) / 2); Y.append(mu); print('  %+.2f %7d %5.1f %5.0f  %+.2f %.2f' % ((a + b) / 2, k, 100 * miss, 100 * u, mu, sd))
        p = np.polyfit(X, Y, 1); print('   line: %.2f inches a foot, r %.3f, square at %+.2f ft' % (p[0], np.corrcoef(X, Y)[0, 1], -p[1] / p[0] if abs(p[0]) > .05 else np.nan))
show('MLB', d, lambda d, q: ((d['foul'][q] & (d['la'][q] > 30)).sum(), (d['foul'][q] & (d['la'][q] < 0)).sum()))
if len(sys.argv) > 2:
    RT = np.dtype([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('x','<f4',2),('id','<u4',2),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('r','u1',3)]); r = np.fromfile(f'{sys.argv[2]}/{sys.argv[3]}-{sys.argv[4]}.rec', RT); r = r[(r['f'] & 1) > 0]; o = np.fromfile(f'{sys.argv[2]}/{sys.argv[3]}-{sys.argv[4]}.s9', '<f4').reshape(-1, 18); q = abs(r['px']) < .83
    show('Ours, ' + sys.argv[3], dict(t=r['t'][q], h=r['z'][q] - 2.55, wh=(r['f'][q] & 2) > 0, off=o[q, 14], foul=((r['f'][q] & 6) == 0) & (o[q, 15] == 1)), lambda d, q: ((d['foul'][q] & (d['off'][q] < 0)).sum(), (d['foul'][q] & (d['off'][q] > 0)).sum()))
