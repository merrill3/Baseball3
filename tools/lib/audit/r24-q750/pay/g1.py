# G: the engine's own form fitted to the 90th and 95th percentile by step: value = a + s * (d - rate*soft*ln(1+exp((d-from)/soft))), soft 1.4
import sys; sys.path.insert(0, "/tmp/claude-0/s/436410762147/scratchpad/v750/pay/"); from lib import *; from b1 import *
from scipy.optimize import least_squares
m0, o0 = mlb(), ours(); M1 = prep(m0); O1 = prep(o0); m = setup(M1.copy()); o = setup(O1.copy()); T = np.bincount(m.cell, minlength=144).astype(float); T /= T.sum(); r = np.random.default_rng(21)
def form(p, d, soft=1.4): return p[0] + p[1] * (d - p[3] * soft * np.log1p(np.exp((d - p[2]) / soft)))
def fitf(S, i, free_soft=False):
    d, y, w = S[:, NS], S[:, i], np.sqrt(S[:, NS + 2]); g = ~np.isnan(y)
    if free_soft: f = lambda p: (form(p[:4], d[g], p[4]) - y[g]) * w[g]; return least_squares(f, [y[g].mean(), 1.1, 2., .8, 1.4], bounds=([0, .3, -4, 0, .3], [200, 2, 8, 1.5, 5])).x
    f = lambda p: (form(p, d[g]) - y[g]) * w[g]; return least_squares(f, [y[g].mean(), 1.1, 2., .8], bounds=([0, .3, -4, 0], [200, 2, 8, 1.5])).x
def go(t, q, y, ml, draws=80):
    C = Curve(q, y, T); S = C.stats()
    if ml: nb = q.who.max() + 1; D = [C.stats(np.bincount(r.integers(0, nb, nb), minlength=nb).astype(float)) for _ in range(draws)]; f = 1
    else: D = [Curve(q[q.y == k], y, T).stats() for k in sorted(q.y.unique())]; f = .5
    for i, nm in ((3, '75th'), (4, '90th'), (5, '95th')):
        p = fitf(S, i); e = np.std([fitf(x, i) for x in D], 0, ddof=1) * f; p5 = fitf(S, i, True)
        rms = np.sqrt(np.nanmean((form(p, S[:, NS]) - S[:, i]) ** 2))
        print('%-44s %s: slope below %.2f (%.2f) | bends from %+.1f (%.1f) | held back %.2f (%.2f) of each mph past it | slope far past %.2f | misfit %.2f mph || soft free: from %+.1f rate %.2f soft %.1f' % (t, nm, p[1], e[1], p[2], e[2], p[3], e[3], p[1] * (1 - p[3]), rms, p5[2], p5[3], p5[4]))
go('MLB all touched', m, 'ev', True); go('MLB fair', m[m.fair].reset_index(drop=True), 'ev', True)
mt = setup(prep(m0, meanmode='top90')); go('MLB, own mean on fastest 90 of 100', mt, 'ev', True, 40)
go('ours, bs over own mean', o, 'ev', False); go('ours fair', o[o.fair].reset_index(drop=True), 'ev', False)
od = setup(O1.copy(), 'dv'); C = Curve(od, 'ev', T, 'dv'); S = C.stats(); p = fitf(S, 4); print('ours by engine dv, 90th: slope %.2f from %+.1f rate %.2f' % (p[1], p[2], p[3]), '| mean of dv %.2f, of d %.2f' % (O1.dv.mean(), O1.d.mean()))
for sd in (1.0, 1.5):
    q = O1.copy(); q['bs'] = q.bs + r.normal(0, sd, len(q)); q['d'] = q.bs - q.groupby('unit').bs.transform('mean'); q = setup(q[q.d.abs() <= 10].reset_index(drop=True)); go('ours + noise SD %.1f' % sd, q, 'ev', False)
