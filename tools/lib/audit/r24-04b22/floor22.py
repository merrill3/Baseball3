# Two checks the architect asked for: (a) does MLB's tilt go below zero on the very worst-met balls; (b) the tilt read without sorting by exit speed: launch percentiles, grounders and pop-ups by place; beside ours, v2 and the fade with and without a floor at zero, by arithmetic.   PIT=.. python3 floor22.py
from reach22 import *; import mlb22 as M
if __name__ == '__main__':
    d = M.p[M.p.q.notna()].copy(); r = d.q.groupby([d.id, d.y]).rank(pct=True); fm = M.fm; la_ = d.la; B = [(0, .05), (.05, .1), (0, .1), (.1, .2), (.2, .4)]
    print('(a) MLB, launch a SD by how well met (share of the hitter\'s own balls, 0 worst)'); 
    for a_, b_ in B: k = (r > a_) & (r <= b_); g = pd.DataFrame(dict(id=d.id, y=d.y, v=la_.where(k))); print('   %3.0f to %3.0f %%: %s   a year apart %s   lost %.0f %%' % (100 * a_, 100 * b_, fm(M.per(d, la_.where(k))), fm(M.per(d, la_.where(k), diff=True)), 100 * (1 - d.q[k].mean())))
    ro = pd.Series(t.q.values).groupby(t.id.values).rank(pct=True).values; ARM = {'v2': (3.2, 0, 9), 'fade 3.5, 3.5 no floor': (3.5, 3.5, 9), 'floor at 0: 3.5, 3.5': (3.5, 3.5, 1), 'floor at 0: 3.5, 5': (3.5, 5, 1), 'floor at 0: 3.6, 6': (3.6, 6, 1), 'floor at 0: 3.8, 6': (3.8, 6, 1)}
    lost = np.clip(1 - e0 / t.top.values, 0, 1); X = {n: la + (T * (1 - np.minimum(C, F * lost)) - 3.2) * p for n, (T, F, C) in ARM.items()}
    for n, x in X.items(): print('   ours %-24s' % n, ' '.join('%5.2f' % per(t, u, np.where((ro > a_) & (ro <= b_), x, np.nan)) for a_, b_ in B))
    print('\nThe gates'); head()
    for n, x in X.items(): o = table(t, u, x); line(n, o); print('      out: ' + (', '.join(k for k in GT if not GT[k][0] <= o[k] <= GT[k][1]) or 'none'))
    print('\n(b) launch percentiles a SD: 10 25 50 75 90'); Q = (.1, .25, .5, .75, .9)
    def pct_m(q): z = d.groupby(['id', 'y']).la.quantile(q).rename('v').to_frame(); z['n'] = d.groupby(['id', 'y']).size(); return S_ * fit(z.join(M.A).dropna().reset_index(), 'v', ['aa', 'bat'])[0]
    S_ = M.S; print('   %-28s' % 'MLB', ' '.join('%5.2f' % pct_m(q) for q in Q))
    def pct_o(x, q): z = pd.Series(x).groupby(t.id.values); v = z.quantile(q); n = z.size(); U = u.loc[v.index]; D = np.column_stack([np.ones(len(v)), U.sp, U.bat - 72]); W = n.values * 1.; return u.sp.std() * np.linalg.solve(D.T @ (D * W[:, None]), D.T @ (W * v.values))[1]
    for n, x in X.items(): print('   %-28s' % n, ' '.join('%5.2f' % pct_o(x, q) for q in Q))
    print('\ngrounders under 0 | pop-ups at 50 on, points a SD, by place: fast high, middle, low; slow high, middle, low'); PL = [(f, z) for f in (True, False) for z in ('high', 'middle', 'low')]; z3 = np.where(t.h > 2 / 3, 'high', np.where(t.h > 1 / 3, 'middle', 'low')); f_ = t.fast.values
    s = lambda g: ' '.join('%5.1f' % v for v in g); print('   %-28s' % 'MLB', s([M.per(d, (100. * (la_ < 0)).where((d.fast == f) & (d.z3 == z)))[0] for f, z in PL]), '|', s([M.per(d, (100. * (la_ >= 50)).where((d.fast == f) & (d.z3 == z)))[0] for f, z in PL])); print('   %-28s' % '(error)', s([M.per(d, (100. * (la_ < 0)).where((d.fast == f) & (d.z3 == z)))[1] for f, z in PL]), '|', s([M.per(d, (100. * (la_ >= 50)).where((d.fast == f) & (d.z3 == z)))[1] for f, z in PL]))
    for n, x in X.items(): print('   %-28s' % n, s([per(t, u, np.where((f_ == f) & (z3 == z), 100. * (x < 0), np.nan)) for f, z in PL]), '|', s([per(t, u, np.where((f_ == f) & (z3 == z), 100. * (x >= 50), np.nan)) for f, z in PL]))
