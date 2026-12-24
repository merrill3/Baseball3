# Each lever alone and together: exit speed by type, the slope on speed, tails.   arith1.py ARM:SEED
from arith import *
a, s = sys.argv[1].split(':'); D = ours(a, [int(x) for x in s.split(',')]); D = sub(D, D['ip'] & (D['ev'] > 0)); M = mlbip(); mt = ty(M, M['ev']); w = np.bincount(M['t'], minlength=8) / len(M['t']); mt -= mt @ w; print('MLB, less its mean      ' + ' '.join('%+5.1f' % x for x in mt)); MC, MN, _ = cells(M, M['ev'], M['la']); md = dmean(M, held(M, M['ev']))
def fitdep(kw):                                                       # exit speed by depth and launch angle to MLB's shape (level free)
    def f(p): ev, la = play(D, dep=p[:7], **kw); c, n, _ = cells(D, ev, la); g = (c - MC) * (n > 80) * (MN > 500); W = np.sqrt(MN / MN.sum()); return np.r_[(g - (g * W ** 2).sum()) * W, .3 * (p[1:7] - p[:6]), 3 * (p[3] - 1)]
    return least_squares(f, np.ones(7), diff_step=.01).x.round(3)
def show(n, kw):
    ev, la = play(D, **kw); t = ty(D, ev); t0 = t @ w; r = lambda q, ex=None: slope(ev[q], D['spd'][q], D['hs'][q], extra=ex)[0]; q = np.ones(len(ev), bool); f = D['t'] == 0; h = D['t'] == 6; P = lambda q: [x[q] for x in (D['px'], D['px'] ** 2, D['h'], D['h'] ** 2, D['in_'])]; c, nn, _ = cells(D, ev, la); g = c - MC; ok = (nn > 80) & (MN > 500); g = g - (g * MN)[ok].sum() / MN[ok].sum()
    print('%-24s' % n + ' '.join('%+5.1f' % x for x in t - t0) + ' | FF-CH %+.1f | off MLB %.2f | mean %.1f | slope: all %+.2f, FF %+.2f, CH %+.2f | 95+ %.1f 110+ %.2f | by depth and angle off %.1f | launch %.1f' % (t[0] - t[6], abs(t - t0 - mt) @ w, ev.mean(), r(q), r(f, P(f)), r(h, P(h)), 100 * (ev >= 95).mean(), 100 * (ev >= 110).mean(), np.sqrt((g ** 2 * MN)[ok].sum() / MN[ok].sum()), la.mean()))
show('as played', {}); show('A inches', dict(inch=1)); show('no depth loss', dict(dep=np.ones(7)))
line = (12.5, .85, 12); k = dict(la=line); d1 = fitdep(k); print('depth kept, fitted (at 10 20 26 32 38 44 55):', d1); show('B line, depth refit', dict(dep=d1, **k)); show('A and B', dict(dep=d1, inch=1, **k))
k = dict(la=line, time=0, perms=.18); d2 = fitdep(k); print('and no timing loss:', d2); show('C B with no time loss', dict(dep=d2, **k)); k['inch'] = 1; d3 = fitdep(k); print(d3); show('A and C', dict(dep=d3, **k)); k['perms'] = 0; d4 = fitdep(k); print(d4); show('A, C, bar blind to time', dict(dep=d4, **k))
