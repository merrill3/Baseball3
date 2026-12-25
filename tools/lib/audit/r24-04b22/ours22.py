# Our recorded balls in play (v2's 104-106) read as uppershape.py reads MLB's, with the launch redone by arithmetic: the tilt and its fade.   PIT=.. from ours22 import *   or   python3 ours22.py [ARM SEEDS]
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../r24-04b19', H + '/../r24arch']
from lib19 import *; from uppershape import fit
MLB = dict(f1=.72, f2=1.85, f3=2.75, f4=3.31, f5=3.49, lm=2.50, neg=-3.33, pop=1.15, evair=.95, evlow=-1.30, evpop=1.61, h95air=2.69, hr=1.05)
def balls(arm='v2', seeds=(104, 105, 106)):
    d = ours(arm, seeds); u = d.groupby('id').agg(sp=('sp', 'first'), bat=('bat', 'mean')); t = d[d.inplay & d.la.notna()].copy(); n = t.groupby('id').la.transform('size'); t = t[n >= 150].copy()
    t['q'] = t.ev / (1.23 * t.bat + .2116 * t.v); t['u'] = t.offq / t.core0; t['f5'] = np.ceil(5 * t.q.groupby(t.id).rank(pct=True)); u = u.loc[t.id.unique()]; u['bat'] = u.bat.astype(float); return t, u
def per(t, u, v, err=False):   # one SD of Swing Path, bat speed held, hitters weighted by balls
    i = pd.factorize(t.id)[0]; k = np.isfinite(v); w = np.bincount(i[k], minlength=i.max() + 1); y = np.bincount(i[k], v[k], minlength=i.max() + 1) / np.maximum(w, 1); U = u.loc[t.id.unique()]; X = np.column_stack([np.ones(len(U)), U.sp, U.bat - 72]); W = w * 1.; B = np.linalg.inv(X.T @ (X * W[:, None])); b = B @ (X.T @ (W * y)); s = u.sp.std()
    if not err: return s * b[1]
    r = (y - X @ b) * W; Z = X * r[:, None]; return s * b[1], s * np.sqrt((B @ (Z.T @ Z) @ B)[1, 1])
def table(t, u, la, ev=None, err=False):
    e = t.ev.values if ev is None else ev; f = t.f5.values if ev is None else np.ceil(5 * pd.Series(e / (1.23 * t.bat + .2116 * t.v).values).groupby(t.id.values).rank(pct=True).values); N = np.nan; p = lambda v: per(t, u, v, err); W = np.where
    o = {f'f{i}': p(W(f == i, la, N)) for i in range(1, 6)}; o.update(lm=p(la), neg=p(100. * (la < 0)), pop=p(100. * (la >= 50)), evair=p(W((la >= 20) & (la <= 40), e, N)), evlow=p(W(la < 0, e, N)), evpop=p(W(la >= 50, e, N)), h95air=p(W((la >= 8) & (la <= 40), 100. * (e >= 95), N))); return o
def line(n, o): print('%-30s' % n + ' '.join(('%7.2f' % v) if np.isscalar(v) else '%6.2f(%.2f)' % v for v in o.values()))
def head(): print('%-30s' % '' + ' '.join('%7s' % k for k in list(MLB)[:-1])); line('MLB', {k: MLB[k] for k in list(MLB)[:-1]})
if __name__ == '__main__':
    A = sys.argv[1] if len(sys.argv) > 1 else 'v2'; t, u = balls(A, [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else (104, 105, 106)); la = t.la.values; print('%d hitter seasons, %d balls; SD of Swing Path %.3f, r with bat speed %.2f' % (len(u), len(t), u.sp.std(), np.corrcoef(u.sp, u.bat)[0, 1])); head(); line(A, table(t, u, la)); line('  (error)', {k: v[1] for k, v in table(t, u, la, err=True).items()})
    L = json.load(open(f'{H}/../r24-04b19/arms/v2.json')) if A == 'v2' else None
    print('\nWhere the degrees come from, a SD: the ball struck under or over %.2f, its height %.2f; the rest (path, depth, slow swings) %.2f' % (per(t, u, t.lift0.values), per(t, u, 4.04 * (t.z.values - 2.55)), per(t, u, la - t.lift0.values - 4.04 * (t.z.values - 2.55))))
    if L: K = L['SWING.depthLA']; kn = lambda x: np.interp(x, K['at'], K['deg']); print('   contact depth %.2f (from pathDepth alone %.2f)' % (per(t, u, np.nan_to_num(kn(t.dep.values))), per(t, u, np.nan_to_num(kn(t.dep.values) - kn(t.dep.values - .5 * t.path.values)))))
    print('By fifth, the ball struck under or over:', ' '.join('%.2f' % per(t, u, np.where(t.f5 == i, t.lift0, np.nan)) for i in range(1, 6)))
    print('\nWhat a badly met ball is, by fifth: share off centre (|u|) mean, over .5; loss off centre, along the bat, by timing'); [print('   met %d: %.2f, %.0f %%; %.1f %.1f %.1f %%; launch %.1f (sd %.1f), under 0 %.0f %%, 50 on %.0f %%' % (i, x.u.abs().mean(), 100 * (x.u.abs() > .5).mean(), *[100 * (1 - x[c].mean()) for c in ('kOff', 'kBar', 'kTime')], x.la.mean(), x.la.std(), 100 * (x.la < 0).mean(), 100 * (x.la >= 50).mean())) for i, x in t.groupby('f5')]
    a = np.minimum(1, t.u.abs().values); print('\nBy arithmetic: launch + (tilt x (1 - fade x share) - 3.2) x path'); head()
    for T in (3.2, 3.6): 
        for F in (0, .5, .8, 1, 1.3): line('tilt %.1f, fade %.1f' % (T, F), table(t, u, la + (T * np.maximum(0, 1 - F * a) - 3.2) * t.path.values))
