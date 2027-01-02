import numpy as np, pandas as pd, sys
sys.path.insert(0, '/tmp/claude-0/s/436410762147/scratchpad/v750/pay/')
from load import mlb, ours
CUT = [17.8, 24.0, 28.4, 32.9, 39.6]
def prep(q, need_ev=True, floor=50, base=None, meanmode='mean', minn=50, cap=10):
    """complete rows; d = bat speed less the unit's own mean (over `base` rows: None = the rows kept)."""
    k = q[['bs', 'dep', 'ins', 'mph', 'z']].notna().all(axis=1)
    if need_ev: k &= q.ev.notna() & q.la.notna()
    if floor: k &= q.bs >= floor
    q = q[k].reset_index(drop=True)
    b = q if base is None else q[base(q)]
    g = b.groupby('unit').bs
    if meanmode == 'mean': mu = g.mean()
    elif meanmode == 'median': mu = g.median()
    elif meanmode == 'top90':  # Savant-like competitive swings: the fastest 90 of 100 of the unit's swings
        mu = b[b.bs >= g.transform(lambda x: x.quantile(.1))].groupby('unit').bs.mean()
    n = g.size()
    q['mu'] = q.unit.map(mu); q['nu'] = q.unit.map(n).fillna(0); q['d'] = q.bs - q.mu
    q = q[(q.nu >= minn) & (q.d.abs() <= cap)].reset_index(drop=True)
    q['b'] = np.digitize(q.dep, CUT)
    return q
def demean(A, u, G):
    n = np.maximum(np.bincount(u, minlength=G), 1)
    return np.column_stack([v - (np.bincount(u, v, G) / n)[u] for v in A.T])
def pieces(d, k1=2, k2=4): return [np.minimum(d, k1), np.clip(d - k1, 0, k2 - k1), np.maximum(d - k2, 0)]
def controls(q, mode='session'):
    if mode == 'session':
        return [(q.b == j).values.astype(float) for j in (0, 1, 2, 4, 5)] + [q.ins.values, q.z.values, q.ins.values ** 2, q.z.values ** 2, (q.kind == 1).values.astype(float), (q.kind == 2).values.astype(float), q.mph.values]
    if mode == 'none': return []
    if mode == 'nodepth': return [q.ins.values, q.z.values, q.ins.values ** 2, q.z.values ** 2, (q.kind == 1).values.astype(float), (q.kind == 2).values.astype(float), q.mph.values]
    # 'bins': depth in 3-inch steps, pitch speed in 3-mph steps, a 5 by 5 grid of place, kind
    L = []
    for v, e in ((q.dep.values, np.arange(12, 49, 3)), (q.mph.values, np.arange(74, 101, 3))):
        c = np.digitize(v, e)
        for j in np.unique(c)[1:]: L.append((c == j).astype(float))
    c = np.digitize(q.ins.values, [-.6, -.2, .2, .6]) * 5 + np.digitize(q.z.values, [1.8, 2.3, 2.8, 3.3])
    for j in np.unique(c)[1:]: L.append((c == j).astype(float))
    return L + [(q.kind == 1).values.astype(float), (q.kind == 2).values.astype(float)]
def fit(q, y='ev', v='d', mode='session', cl='who', k1=2, k2=4, X0=None):
    """within-unit least squares of y on three pieces of v + controls; errors clustered on cl (MLB batter; ours season-fit spread if cl == 'y')."""
    X = np.column_stack((pieces(q[v].values, k1, k2) if X0 is None else X0) + controls(q, mode)); u = pd.factorize(q.unit)[0]; G = u.max() + 1
    A = demean(X, u, G); Y = demean(q[[y]].values.astype(float), u, G)[:, 0]
    b = np.linalg.lstsq(A, Y, rcond=None)[0]; npc = 3 if X0 is None else len(X0)
    if cl == 'y':
        B = np.array([np.linalg.lstsq(A[(q.y == s).values], Y[(q.y == s).values], rcond=None)[0][:npc] for s in sorted(q.y.unique())])
        return b[:npc], B.std(0, ddof=1) / np.sqrt(len(B))
    I = np.linalg.pinv(A.T @ A); e = Y - A @ b; c = pd.factorize(q[cl])[0]
    Sc = np.column_stack([np.bincount(c, A[:, j] * e) for j in range(A.shape[1])])
    return b[:npc], np.sqrt(np.diag(I @ (Sc.T @ Sc) @ I))[:npc]
def show(t, r, n=None): print('%-58s' % t, ' | '.join('%+.2f (%.2f)' % (a, b) for a, b in zip(*r)), '' if n is None else '| n %d' % n)
