# What a rating is worth, both engines: a pitcher's Command (his scatter) and a hitter's Discipline (his lean), per standard deviation, over players of 200 plate appearances a season. No line of the rule reads them.   python3 -I worth.py LIBDIR SEASONS_DIR SEEDS
import sys; sys.path.insert(0, sys.argv[1]); from lib import *
seeds = [int(x) for x in sys.argv[3].split(',')]; WV = np.array([0, .7, .7, 0, .9, 1.25, 1.6, 2., 0, .9, 0]); L = ['walks %', 'strikeouts %', 'hit batters %', 'wOBA x1000']; O = {}
for a in ('today', 'point'):
    for who, r in (('pid', 'sd'), ('bid', 'jl')):
        out = []
        for s in seeds:
            d = eng(sys.argv[2], a, [s]); p = d['pa']; n = np.bincount(d[who][p]); m = n >= 200; x = np.bincount(d[who][p], np.log(d['sd'][p]) if r == 'sd' else d['jl'][p]) / np.maximum(n, 1); e = d['evt'][p]; Y = [100 * (e == 1), 100 * (e == 3), 100 * (e == 2), 1000 * WV[e]]
            z = (x - np.average(x[m], weights=n[m])) / np.sqrt(np.cov(x[m], aweights=n[m])); out.append([(n[m] * z[m] * (np.bincount(d[who][p], y) / np.maximum(n, 1))[m]).sum() / (n[m] * z[m] ** 2).sum() for y in Y])
        O[a, who] = np.array(out)
for who, w in (('pid', "a pitcher one SD wilder (scatter), %s"), ('bid', "a hitter one SD more prone to see strikes (lean), %s")):
    for j, n in enumerate(L): t, q = O['today', who][:, j], O['point', who][:, j]; k = q - t; print((w % n).ljust(70), 'today %.2f   point %.2f   change %+.2f (SE %.2f)   x%.2f' % (t.mean(), q.mean(), k.mean(), k.std(ddof=1) / len(k) ** .5, q.mean() / t.mean()))
