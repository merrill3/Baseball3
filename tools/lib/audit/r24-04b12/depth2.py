# Exit speed and bat speed by contact depth, by type and pooled, MLB (each less the hitter-season's mean), and our own depth loss beside it.   depth2.py [ARM:SEED]
from lib12 import *
def tell(A, name):
    A = sub(A, A['ip'] & A['comp'] & np.isfinite(A['ev'] + A['dep'])); E = [-20, 14, 18, 22, 26, 30, 34, 38, 42, 46, 90]; _, i = np.unique(A['hs'], return_inverse=True); n = np.bincount(i); c = lambda k: A[k] - (np.bincount(i, A[k]) / n)[i] + A[k].mean()
    for k, f in (('ev', 'exit speed'), ('bs', 'bat speed at the ball')):
        v = c(k); print(f'\n{name}: {f} by depth, inches in front, the hitter held\n%-14s' % '' + ' '.join('%8s' % f'{a}-{b}' for a, b in zip(E[:-1], E[1:])) + '     all'); B = [(A['dep'] >= a) & (A['dep'] < b) for a, b in zip(E[:-1], E[1:])]
        for t in list(range(8)) + [None]: m = A['t'] == t if t is not None else A['t'] >= 0; print('%-14s' % (NAME[t] if t is not None else 'every type') + ' '.join('%8.1f' % v[m & b].mean() if (m & b).sum() > 100 else '       .' for b in B) + '%8.1f' % v[m].mean())
    x = A['dep']; r = x - np.array([x[A['t'] == t].mean() for t in range(8)])[A['t']]; print('\nthe same by depth less the type\'s own mean: ' + ', '.join('%+d to %+d: ev %.1f bat %.1f eff %.1f' % (a, b, c('ev')[q].mean(), c('bs')[q].mean(), 100 * A['ef'][q].mean()) for a, b in ((-30, -12), (-12, -8), (-8, -4), (-4, 0), (0, 4), (4, 8), (8, 12), (12, 30)) for q in [(r >= a) & (r < b)]))
    X = [x, x ** 2, x ** 3]; TY = np.eye(8)[A['t']]; 
    for k in ('ev', 'bs', 'ef'):
        w = 100 if k == 'ef' else 1; raw = np.array([c(k)[A['t'] == t].mean() for t in range(8)]) * w; M = np.column_stack(X + [TY]); b = np.linalg.lstsq(M, c(k) * w, rcond=None)[0][3:]; print('%s by type less the mean: raw %s | at the same depth %s' % (k, ' '.join('%+.1f' % v for v in raw - raw.mean()), ' '.join('%+.1f' % v for v in b - b.mean())))
tell(mlb(), 'MLB')
for q in sys.argv[1:]: a, s = q.split(':'); tell(ours(a, [int(x) for x in s.split(',')]), 'ours, ' + a)
