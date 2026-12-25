# What stops the flies? The played balls of an arm, with MLB's launches put in, then MLB's exit speeds, then MLB's directions, each priced by the arm's own field (its hits by speed and launch, and by direction).   SCR=.. python3 why13.py ARM SEEDS
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]; from ballfit13 import *; A, SD = sys.argv[1], sys.argv[2].split(','); X = pd.concat([lib13.bip(f'{S}/pit/{A}-{s}.bip') for s in SD]); k = X.k.values; Y = dict(ev=X.ev.values, la=X.la.values); G = {n: fine(Y, np.isin(k, z) * 1.) for n, z in (('hits', (1, 2, 3)), ('hr', (4,)))}; rg = np.random.default_rng(3)
def show(n, ev, la, w=None):
    g = np.digitize(la, CL); h, hr = look1(G['hits'], ev, la), look1(G['hr'], ev, la); w = np.ones(len(ev)) if w is None else w; q = lambda v, m: 1000 * (v * w)[m].sum() / w[m].sum(); print('%-44s' % n + ' '.join('%6.0f' % q(h + hr, g == i) for i in range(4)) + ' | flies without homers %4.0f, homers %4.0f | BABIP %.4f' % (q(h, g == 2), q(hr, g == 2), (h * w).sum() / ((1 - hr) * w).sum()))
print('hits in 1,000 (homers in)                     ' + ' '.join('%6s' % x[:6] for x in CNM)); m = MB.k.values; g = np.digitize(MB.la, CL); print('%-44s' % 'MLB, real' + ' '.join('%6.0f' % (1000 * np.isin(m[g == i], (1, 2, 3, 4)).mean()) for i in range(4)) + ' | flies without homers %4.0f, homers %4.0f' % (1000 * HM[2], 1000 * HRM[2]))
show('ours, on its own list', Y['ev'], Y['la']); show('MLB\'s speeds and launches', MB.ev.values, MB.la.values)
def qmap(x, gx, y, gy, n):                                              # each value of x moved to the same place in y's spread, group by group
    o = x.copy()
    for i in range(n):
        a, b = np.where(gx == i)[0], np.sort(y[gy == i])
        if len(a) > 5 and len(b) > 5: r = np.empty(len(a)); r[np.argsort(x[a] + rg.random(len(a)) * 1e-3)] = (np.arange(len(a)) + .5) / len(a); o[a] = np.interp(r, (np.arange(len(b)) + .5) / len(b), b)
    return o
z = np.zeros(len(X), int); la2 = qmap(Y['la'], z, MB.la.values, np.zeros(len(MB), int), 1); LB3 = np.arange(-60, 76, 5); show('our speeds (by place), MLB\'s launches', Y['ev'], la2); ev2 = qmap(Y['ev'], np.digitize(Y['la'], LB3), MB.ev.values, np.digitize(MB.la.values, LB3), len(LB3) + 1); show('MLB\'s speeds at each launch, our launches', ev2, Y['la'])
top = qmap(Y['ev'], np.digitize(Y['la'], LB3), MB.ev.values, np.digitize(MB.la.values, LB3), len(LB3) + 1); e = Y['ev']; show('  only the speeds under 88 made MLB\'s', np.where((top < 88), top, e), Y['la']); show('  only the speeds of 88 or more made MLB\'s', np.where(top >= 88, top, e), Y['la'])
