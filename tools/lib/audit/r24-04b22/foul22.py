# With the tilt never below zero our worst-met fifth still rises 1.8 a SD. Where from? Steep hitters' topped balls are pulled over the line and never counted. Each ball in play is weighed by how often a ball struck as far under or over stays in for an average hitter over how often it does for one of this swing.   PIT=.. python3 foul22.py    then a wider look for a setting with the floor
from reach22 import *
if __name__ == '__main__':
    D = ours('v2', (104, 105, 106)); o = np.concatenate([np.fromfile(f'{PIT}/v2-{s}.s9', '<f4').reshape(-1, 18)[:, 15] for s in (104, 105, 106)]); D = D[o >= 2]; D = D[D.id.isin(t.id.unique())]; keep = (D.inplay & D.la.notna()).values * 1.
    B = np.array([-60, -40, -30, -20, -14, -8, -4, 0, 4, 8, 14, 20, 30, 40, 60]); lb = np.digitize(D.lift0.values, B); s_ = (D.sp.values - u.sp.mean()) / u.sp.std(); w = np.ones(len(t)); lt = np.digitize(t.lift0.values, B); st = (t.path.values - u.sp.mean()) / u.sp.std(); print('fair-core balls that count as in play: %.1f %%' % (100 * keep.mean())); print('by how far under (+) or over (-) the ball was struck: share counted, and points a SD of steeper swing')
    for b in range(len(B) + 1):
        k = lb == b; c = np.polyfit(s_[k], keep[k], 1); w[lt == b] = c[1] / np.clip(c[0] * st[lt == b] + c[1], .05, 1); print('   band to %4s: %5.1f %%  %+5.2f' % (B[b] if b < len(B) else 'on', 100 * c[1], 100 * c[0]))
    def perw(v):
        i, n = pd.factorize(t.id)[0], t.id.nunique(); k = np.isfinite(v); W = np.bincount(i[k], w[k], n); y = np.bincount(i[k], (w * v)[k], n) / np.maximum(W, 1e-9); U = u.loc[t.id.unique()]; X = np.column_stack([np.ones(n), U.sp, U.bat - 72]); return u.sp.std() * np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (W * y))[1]
    f = t.f5.values; print('\nlaunch a SD by fifth, all | exit speed at 20 to 40, 95+ in the air: as counted, then with the line taken out')
    for n, (T, F, C) in {'v2': (3.2, 0, 9), 'floor 3.5, 3.5': (3.5, 3.5, 1), 'floor 3.5, 4.5': (3.5, 4.5, 1), 'no floor 3.5, 3.5': (3.5, 3.5, 9)}.items():
        x = la + (T * (1 - np.minimum(C, F * np.clip(1 - e0 / t.top.values, 0, 1))) - 3.2) * p; V = [np.where(f == i, x, np.nan) for i in range(1, 6)] + [x, np.where((x >= 20) & (x <= 40), e0, np.nan), np.where((x >= 8) & (x <= 40), 100. * (e0 >= 95), np.nan)]; print('   %-20s' % n, ' '.join('%5.2f' % per(t, u, v) for v in V), '  ||  ', ' '.join('%5.2f' % perw(v) for v in V))
    print('\nA setting with the floor? every gate but 95+ in the air'); head(); lost = np.clip(1 - e0 / t.top.values, 0, 1); g = [k for k in GT if k != 'h95air']
    for T in (3.5, 3.8, 4.1, 4.4):
        for F in (3., 4., 5.): q = table(t, u, la + (T * (1 - np.minimum(1, F * lost)) - 3.2) * p); line('%.1f, %.1f' % (T, F), q); print('      out: ' + (', '.join(k for k in g if not GT[k][0] <= q[k] <= GT[k][1]) or 'none'))
