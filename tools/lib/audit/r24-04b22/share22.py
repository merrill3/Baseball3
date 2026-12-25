# Is steep hitters' harder contact in the air only WHICH balls go there? Every MLB ball keeps its exit speed and gets its launch turned by the measured degrees a SD for how well it was met (half a SD up less half down); what that gives against what MLB's hitters show, bat speed held.   python3 share22.py
from mlb22 import *
MID = np.array([.1, .3, .5, .7, .9]); rng = np.random.default_rng(3)
R = {'exit speed at 20 to 40': lambda la, e: e[(la >= 20) & (la <= 40)].mean(), 'under 0': lambda la, e: e[la < 0].mean(), 'at 50 on': lambda la, e: e[la >= 50].mean(), '95+ mph at 8 to 40, points': lambda la, e: 100 * (e[(la >= 8) & (la <= 40)] >= 95).mean(), 'balls under 0, points': lambda la, e: 100 * (la < 0).mean(), 'balls at 50 on, points': lambda la, e: 100 * (la >= 50).mean(), 'launch': lambda la, e: la.mean()}
V = {'exit speed at 20 to 40': lambda d: d.ev.where(d.la.between(20, 40)), 'under 0': lambda d: d.ev.where(d.la < 0), 'at 50 on': lambda d: d.ev.where(d.la >= 50), '95+ mph at 8 to 40, points': lambda d: (100. * (d.ev >= 95)).where(d.la.between(8, 40)), 'balls under 0, points': lambda d: 100. * (d.la < 0), 'balls at 50 on, points': lambda d: 100. * (d.la >= 50), 'launch': lambda d: d.la}
d = p[p.q.notna()]; la, e = d.la.values, d.ev.values; r = d.q.groupby([d.id, d.y]).rank(pct=True).values
F = [per(d[d.f5 == i], d.la[d.f5 == i]) for i in range(1, 6)]; D, E = np.array([x[0] for x in F]), np.array([x[1] for x in F])
# the finer turn: by fifth AND by where in the fifth's own launch spread the ball sits
Q = np.array([.1, .25, .5, .75, .9]); G = []
for i in range(1, 6):
    k = d[d.f5 == i]; row = []
    for q in Q: t = k.groupby(['id', 'y']).la.quantile(q).rename('v').to_frame(); t['n'] = k.groupby(['id', 'y']).size(); t = t.join(A).dropna().reset_index(); row.append(S * fit(t, 'v', ['aa', 'bat'])[0])
    G.append(row)
w = d.groupby('f5').la.rank(pct=True).values; f = d.f5.values.astype(int) - 1; fine = np.array([np.interp(w, Q, g) for g in G])[f, np.arange(len(w))]
def moved(s, fn): return fn(la + s / 2, e) - fn(la - s / 2, e)
print('\n%-30s %16s %18s %10s %18s %26s' % ('a SD of angle, bat held', 'MLB shows', 'turned by fifth', 'share', 'left over', 'turned by the whole shape'))
for n in R:
    o = per(d, V[n](d)); a = moved(np.interp(r, MID, D), R[n]); bs = [moved(np.interp(r, MID, D + E * rng.normal(size=5)), R[n]) for _ in range(20)]; se = np.std(bs); c = moved(fine, R[n]); print('%-30s %s %12.2f (%.2f) %8.0f %% %+10.2f (%.2f) %16.2f = %.0f %%' % (n, fm(o), a, se, 100 * a / o[0], o[0] - a, (o[1]**2 + se**2)**.5, c, 100 * c / o[0]))
print('\nThe same with one tilt for every ball (the mean, %.2f degrees):' % per(d, d.la)[0]); [print('   %-30s %+.2f' % (n, moved(np.full(len(la), per(d, d.la)[0]), R[n]))) for n in R]
print('\nHow well steep hitters meet the ball, bat held: share of the most exit speed %s points; the same at 20 to 40 degrees %s; bat speed itself on balls at 20 to 40 %s mph; contact out front %s inches, in the air %s' % tuple(fm(per(d, v)) for v in (100 * d.q, (100 * d.q).where(d.la.between(20, 40)), d.bs.where(d.la.between(20, 40)), d.iy, d.iy.where(d.la.between(20, 40)))))
print('year apart: exit speed at 20 to 40 %s; share of the most %s' % (fm(per(d, V['exit speed at 20 to 40'](d), diff=True)), fm(per(d, 100 * d.q, diff=True))))
print('\nBy place: exit speed at 20 to 40, MLB shows | turned by that place\'s own fifths')
for t in (True, False):
    for z in ('high', 'middle', 'low'):
        k = d[(d.fast == t) & (d.z3 == z)].copy(); k['f5'] = rk(k); rr = k.q.groupby([k.id, k.y]).rank(pct=True).values; dd = np.array([per(k[k.f5 == i], k.la[k.f5 == i])[0] for i in range(1, 6)]); s = np.interp(rr, MID, dd); x, y = k.la.values, k.ev.values; q = R['exit speed at 20 to 40']; print('   %-12s %s | %+.2f' % (('fast ' if t else 'slow ') + z, fm(per(k, V['exit speed at 20 to 40'](k))), q(x + s / 2, y) - q(x - s / 2, y)))
