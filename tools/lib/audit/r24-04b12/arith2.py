# The levers fitted by arithmetic, and what follows for homers, hits and runs: our own chance of each result at an exit speed, launch angle and depth (depth sets the direction), learned on this arm's balls.   arith2.py ARM:SEED[,SEED] OUT.json
import json
from arith import *; from sklearn.ensemble import HistGradientBoostingRegressor as R
a, s = sys.argv[1].split(':'); D = ours(a, [int(x) for x in s.split(',')]); N = 4860 * len(s.split(',')); D = sub(D, D['ip'] & (D['ev'] > 0)); M = mlbip(); w = np.bincount(M['t'], minlength=8) / len(M['t']); me, ml = ty(M, M['ev']), ty(M, M['la']); MC, MN, _ = cells(M, M['ev'], M['la']); MDL = dmean(M, M['la']); W = np.sqrt(MN / MN.sum()); OK = MN > 500
X = lambda ev, la: np.column_stack([ev, la, D['dep']]); G = lambda y: R(max_iter=150, min_samples_leaf=150, early_stopping=False, random_state=0).fit(X(D['ev'], D['la']), y); VAL = np.array([0, 0, 0, 0, .47 + .27, .78 + .27, 1.05 + .27, 1.40 + .27]); val = VAL[np.minimum(D['evt'], 7) * (D['evt'] < 8)]; GH, GT, GV = G(D['hr'] * 1.), G(D['hit'] * 1.), G(val)
MX = ty(sub(M, np.isfinite(M['xw'])), M['xw'][np.isfinite(M['xw'])]); mr = lambda v: v - v @ w
P0 = lambda p, fix: dict(dep=p[:7], la=(p[7], p[8]), inch=p[9] if fix is None else fix, lift=p[10:18], time=TM)
def fit(tm, fix=None, lvl=0.):                                         # lvl: mph over today's mean
    global TM; TM = tm; base = D['ev'].mean() + lvl
    def f(p):
        ev, la = play(D, **P0(p, fix)); c, n, _ = cells(D, ev, la); g = (c - MC) * ((n > 80) & OK); g = g - (g * W ** 2).sum(); return np.r_[g * W, 1.5 * np.sqrt(w) * mr(ty(D, ev) - me), .25 * np.sqrt(w) * (ty(D, la) - LAT_), .25 * (mdl(dmean(D, la)) - mdl(MDL)) / 2.8, 3 * (ev.mean() - base), 6 * (p[1:7] - p[:6]), .15 * p[9]]
    mdl = lambda v: v - v.mean(); LAT_ = ml + (D['la'].mean() - ml @ w)
    x0 = np.r_[np.ones(7), 4.5, .85, .3, np.zeros(8)]; lo = np.r_[np.full(7, .7), -30, 0, 0, np.full(8, -20.)]; hi = np.r_[np.full(7, 1.5), 30, 1.5, 1, np.full(8, 20.)]; return least_squares(f, x0, bounds=(lo, hi), diff_step=.01, max_nfev=25).x
def tell(n, kw):
    ev, la = play(D, **kw) if kw is not None else (D['ev'], D['la']); t = ty(D, ev); c, nn, _ = cells(D, ev, la); g = (c - MC) * ((nn > 80) & OK); g = g - (g * W ** 2).sum(); hr, h, v = [m.predict(X(ev, la)) for m in (GH, GT, GV)]; f, ch = D['t'] == 0, D['t'] == 6; pl = lambda q: [x[q] for x in (D['px'], D['px'] ** 2, D['h'], D['h'] ** 2, D['in_'])]; sl = lambda q: slope(ev[q], D['spd'][q], D['hs'][q], extra=pl(q))[0]
    print('\n%s\n  exit speed by type less the mean: %s | four-seamers less changeups %+.1f | off MLB %.2f' % (n, ' '.join('%+.1f' % x for x in mr(t)), t[0] - t[6], abs(mr(t - me)) @ w)); print('  mean %.1f; 95+ %.1f, 110+ %.2f %%; slope inside a type: four-seamers %+.2f, changeups %+.2f, across all %+.2f; depth x angle off %.2f; launch %.1f, by depth %s; ground balls %.1f %%, over 50 %.1f %%' % (ev.mean(), 100 * (ev >= 95).mean(), 100 * (ev >= 110).mean(), sl(f), sl(ch), slope(ev, D['spd'], D['hs'])[0], np.sqrt((g ** 2 * W ** 2).sum()), la.mean(), ' '.join('%.0f' % x for x in dmean(D, la)), 100 * (la < 10).mean(), 100 * (la > 50).mean()))
    print('  homers a team-game %.3f, by type a ball %s; BABIP %.4f; runs %+.2f a team-game on this arm; worth of a ball by type less the mean, runs x 100: %s' % (hr.sum() / N, ' '.join('%.1f' % (100 * x) for x in ty(D, hr)), (h - hr).sum() / (1 - hr).sum(), (v.sum() - val.sum()) / N, ' '.join('%+.1f' % (100 * x) for x in mr(ty(D, v)))))
print('MLB: exit speed by type less the mean', ' '.join('%+.1f' % x for x in mr(me)), '; launch by depth', ' '.join('%.0f' % x for x in MDL), '; homers a ball', ' '.join('%.1f' % x for x in 100 * ty(M, M['hr'])), '; worth (xwOBA/1.25 x 100) less the mean', ' '.join('%+.1f' % x for x in 80 * mr(MX)))
if __name__ == '__main__':
    tell('as played', None); out = {}
    for n, tm, fix, lv in (('B: depth put right, off centre as today', .245, 0, 0), ('A+B: and off centre partly in inches (free)', .245, None, 0), ('A+B, off centre wholly in inches', .245, 1, 0)):
        p = fit(tm, fix, lv); out[n] = p.tolist(); tell(n, P0(p, fix)); print('  numbers: depth kept %s; launch %.1f + %.2f an inch; share in inches %.2f; lift added %s' % (p[:7].round(3), p[7], p[8], p[9] if fix is None else fix, ' '.join('%+.1f' % x for x in p[10:18])))
    json.dump(out, open(sys.argv[2], 'w'))
