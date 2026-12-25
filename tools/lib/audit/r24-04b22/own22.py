# How far apart hitters are in launch once the swing's angle is taken out, by how well the ball is met (chance out): MLB, v2, and v2 with the fade by arithmetic; so the size and shape of a hidden launch trait.   PIT=.. python3 own22.py
from reach22 import *; import mlb22 as M
def rest(i, x, f5, X):   # hitters' means less a line in X (angle, bat speed), chance out; by fifth and all
    o = []
    for k in (1, 2, 3, 4, 5, 0):
        w = np.ones(len(x), bool) if k == 0 else f5 == k; s = pd.Series(x[w]).groupby(i[w]).agg(['mean', 'var', 'size']); s = s[s['size'] >= (150 if k == 0 else 30)].join(X, how='inner').dropna(); D = np.column_stack([np.ones(len(s)), s[X.columns].values]); W = s['size'].values.astype(float); b = np.linalg.solve(D.T @ (D * W[:, None]), D.T @ (W * s['mean'].values)); r = s['mean'].values - D @ b; o.append(np.sqrt(max(0, np.average(r**2, weights=W) - np.average(s['var'] / s['size'], weights=W))))
    return o
if __name__ == '__main__':
    d = M.p[M.p.q.notna()]; i = (d.id * 10 + d.y - 2020).values; X = M.A.reset_index(); X.index = X.id * 10 + X.y - 2020; pr = lambda n, o: print('%-34s' % n + ' '.join('%5.2f' % v for v in o)); print('degrees between hitters, angle and bat speed out     met 1 .. 5, all'); a = rest(i, d.la.values, d.f5.values, X[['aa', 'bat']]); pr('MLB', a)
    for n, (T, F, s) in (('v2', (3.2, 0, 0)), ('v2 with the fade', (3.5, 3.5, .0022))): b = rest(t.id.values, go(T, F, s)[0], t.f5.values, u[['sp', 'bat']]); pr(n, b)
    pr('missing (squares)', [np.sqrt(max(0, x * x - y * y)) for x, y in zip(a, b)])
    y = d.groupby(['id', 'y']).la.mean().rename('l').to_frame().join(M.A).dropna(); D = np.column_stack([np.ones(len(y)), y.aa, y.bat]); y['r'] = y.l - D @ np.linalg.lstsq(D, y.l, rcond=None)[0]; z = y.r.reset_index(); w = z.merge(z.assign(y=z.y + 1), on=['id', 'y']); print('\nthe rest, the same hitter a year apart: r %.2f (%d pairs); mean launch itself r %.2f' % (w.r_x.corr(w.r_y), len(w), (lambda v: v.l_x.corr(v.l_y))(y.l.reset_index().merge(y.l.reset_index().assign(y=lambda q: q.y + 1), on=['id', 'y']))))
    g = d.groupby(['id', 'y']).agg(ev=('ev', 'mean'), q=('q', 'mean')); mw = M.m.groupby(['id', 'y']).whiff.mean(); k = y.join(g).join(mw); print('with it go: exit speed r %+.2f, share of the most %+.2f, misses %+.2f' % tuple(k.r.corr(k[c]) for c in ('ev', 'q', 'whiff')))
