# Hitters apart in misses a swing: the spread with luck out, and the best and worst thirds, in the zone and off it. A hitter's odd swings choose the third, the even ones are measured (and the other way), so luck doesn't widen it.   SCR=.. python3 hitters.py ARM:SEEDS ..   (MLB: hitter-seasons, 2024 and 2025; 300 swings or more)
import sys, os; HJ = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('PIT', os.environ['SCR'] + '/pit'); sys.path.insert(0, HJ + '/../r24-04b9b'); from lib9b import *
def look(n, d, who):
    d['e'] = np.maximum(d['a'], d['v'])
    _, i = np.unique(who, return_inverse=True); N = np.bincount(i); ok = N[i] >= 300; i, d = i[ok], sub(d, ok); L = N.shape[0]; h = np.random.default_rng(5).integers(0, 2, len(i)); r = lambda m: np.bincount(i[m], 100. * d['wh'][m], minlength=L) / np.maximum(np.bincount(i[m], minlength=L), 1); a, b = r(h == 0), r(h == 1); z = N >= 300; w = N[z] / N[z].sum(); c = lambda x: x[z] - w @ x[z]; sd = (w @ (c(a) * c(b))) ** .5; off = d['e'] > 0; O = {}
    for nm, q in (('all', off | True), ('in the zone', ~off), ('off the zone', off), ('far off (over .5 ft)', d['e'] > .5)):
        v = []
        for third in (0, 1, 2):
            t = []
            for x, k in ((a, 1), (b, 0)): e = np.quantile(x[z], [1 / 3, 2 / 3]); g = np.digitize(x, e) == third; m = g[i] & (h == k) & q; t.append(100 * d['wh'][m].mean())
            v.append(np.mean(t))
        O[nm] = v
    print('%-8s hitters %4d  apart, luck out: %.2f   ' % (n, z.sum(), sd) + '  '.join('%s %.1f %.1f %.1f (worst less best %+.1f)' % (k, *v, v[2] - v[0]) for k, v in O.items()))
if __name__ == '__main__':
    M = mlb(); look('MLB', M, M['bid'].astype(np.int64) * 10 + M['y'] - 2020)
    for q in sys.argv[1:]: a, s = q.split(':'); d = ours(a, [int(x) for x in s.split(',')]); look(a, d, d['bid'].astype(np.int64) * 1000 + d['grp'])
