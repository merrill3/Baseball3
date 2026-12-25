# Our own balls given MLB's directions, then tossed: each ball keeps its speed, launch and batter's side and takes the direction of one of MLB's balls of nearly the same launch, speed and side.   SCR=.. python3 dirs2.py make 'BIP-GLOB' OUT.f32 | read OWN_TOSS MLB_TOSS
from lib13 import *; import glob
if sys.argv[1] == 'make':
    from scipy.spatial import cKDTree; X = pd.concat([bip(f) for f in sorted(glob.glob(sys.argv[2]))]); M = mlb('mlb'); r = np.random.default_rng(13); q = X[['ev', 'la', 'sp', 'L']].values.astype('<f4').copy()
    for s in (0, 1):
        a, b = (X.L.values > 0) == bool(s), (M.L.values > 0) == bool(s); T = cKDTree(np.c_[M.la[b] / 3, M.ev[b] / 4]); _, i = T.query(np.c_[X.la[a] / 3, X.ev[a] / 4], k=20); q[a, 2] = M.sp.values[b][i[np.arange(a.sum()), r.integers(0, 20, a.sum())]]
    q.tofile(sys.argv[3]); print(len(q), 'balls; mean direction moved %.1f' % np.abs(q[:, 2] - X.sp.values).mean())
else:
    LW = {1: .47, 2: .77, 3: 1.04, 4: 1.40}; R = []
    for f in sys.argv[2:4]:
        d = toss(f); k = d.k.values; g = np.digitize(d.la, [10, 25, 50.0001]); h = np.isin(k, (1, 2, 3, 4)); v = np.select([k == j for j in LW], list(LW.values()), -.27); o = {n: 1000 * h[g == i].mean() for i, n in enumerate(('grounders', 'liners', 'flies', 'pop-ups'))}; o['BABIP'] = (h & (k != 4)).sum() / (k != 4).sum(); n = 25.85
        o |= {t: n * (k == j).mean() for t, j in (('doubles', 2), ('triples', 3), ('homers', 4))}; o['runs (linear)'] = n * v.mean(); R.append(o)
    for t in R[0]: print('%-14s our directions %8.3f   MLB\'s %8.3f   step %+.3f' % (t, R[0][t], R[1][t], R[1][t] - R[0][t]))
