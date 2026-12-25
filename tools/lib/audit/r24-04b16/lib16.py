# Step 4b16 (state.md 499): the shared reading. A player's rest by cell, split in two halves of games; covariances only from products
# of one half with the other (or one season with the next), so sampling noise drops out. SKILL = the rest over all cells at the
# league's shares; a HOLE = what is left in a cell after its own lean on skill.
import sys, os; sys.path.insert(0, os.environ['SKL'])
import numpy as np, pandas as pd
T = os.path.expanduser('~/b3-audit/t'); MLB = [2021, 2022, 2023, 2024, 2025, 2026]; OURS = [104, 105, 106]
AN = [f'{t} {h} {s}' for t in ('fast', 'slow') for h in ('high', 'mid', 'low') for s in ('in', 'out')]
BN = [f'{t} {h}' for t in ('fast 95+', 'fast <95', 'breaking', 'off-speed') for h in ('high', 'mid', 'low')]
CN = [f'{t} {h}' for t in ('fast', 'slow') for h in ('over', 'under', 'inside', 'outside')]
NAMES = {'A': AN, 'B': BN, 'C': CN}
def load(src, cols, yrs=None):
    L = []; a, b = map(int, yrs.split('-')) if yrs else (0, 9999)
    for y in (MLB if src == 'mlb' else OURS):
        if not a <= y <= b: continue
        d = pd.read_parquet(f'{T}/{"mlb" if src == "mlb" else "our"}{y}.parquet', columns=sorted(set(cols + ['half', 'swing'])))
        d['y'] = y; L.append(d)
    d = pd.concat(L, ignore_index=True)
    if src != 'mlb': # the three seasons are three leagues: ids kept apart
        for w in ('batter', 'pitcher'):
            if w in d: d[w] = d[w] + d.y * 1e5
    return d
def sums(d, who, cell, r, n, floor=400):
    """player-seasons with FLOOR swings: ids, seasons, S[i,half,cell] sums of r, N counts; the league's mean in a cell-season is taken out"""
    r = r - r.groupby([d.y, d[cell]]).transform('mean')
    k = d[[who, 'y', 'half']].copy(); k['c'] = d[cell].values; k['r'] = r.values
    ok = n[n >= floor].index; ix = pd.MultiIndex.from_frame(k[[who, 'y']]); k = k[ix.isin(ok)]
    ids = pd.MultiIndex.from_tuples(sorted(ok)); pos = ids.get_indexer(pd.MultiIndex.from_frame(k[[who, 'y']])); K = len(NAMES[cell])
    f = (pos * 2 + k.half.values) * K + k.c.values; m = len(ids) * 2 * K
    S = np.bincount(f, k.r.values, m).reshape(-1, 2, K); N = np.bincount(f, None, m).reshape(-1, 2, K).astype(float)
    return np.array([i[0] for i in ids]), np.array([i[1] for i in ids]), S, N
def contrib(S1, N1, S2, N2, k):
    """each row's products of cell means, side 1 x side 2, weighted by how well each is known"""
    g1, g2 = N1 / (N1 + k), N2 / (N2 + k); r1, r2 = S1 / np.maximum(N1, 1), S2 / np.maximum(N2, 1)
    r1 = r1 - (g1 * r1).sum(0) / g1.sum(0); r2 = r2 - (g2 * r2).sum(0) / g2.sum(0)
    return np.einsum('ia,ib->iab', g1 * r1, g2 * r2), np.einsum('ia,ib->iab', g1, g2)
def sym(M): return (M + np.swapaxes(M, -1, -2)) / 2
def within(S, N, k): return contrib(S[:, 0], N[:, 0], S[:, 1], N[:, 1], k)
def apart(ids, ys, S, N, k, lag=1):
    ix = {(a, b): i for i, (a, b) in enumerate(zip(ids, ys))}; P = [(ix[a, b], ix[a, b + lag]) for a, b in ix if (a, b + lag) in ix]
    i, j = map(np.array, zip(*P)); return i, j, contrib(S[i].sum(1), N[i].sum(1), S[j].sum(1), N[j].sum(1), k)
def split(C, q):
    """skill's spread, each cell's lean on it, and the holes' covariance"""
    v = q @ C @ q; b = C @ q / v; P = np.eye(len(q)) - np.outer(b, q); return v, b, P
def size(H, q): return np.sqrt(max(0, (q * np.diag(H)).sum()))
def boot(ids, num, den, R=200, seed=1):
    """covariance matrices with players drawn again"""
    u, inv = np.unique(ids, return_inverse=True); K = num.shape[1]; A = np.zeros((len(u), K * K)); B = A.copy()
    np.add.at(A, inv, num.reshape(-1, K * K)); np.add.at(B, inv, den.reshape(-1, K * K)); g = np.random.default_rng(seed)
    W = g.multinomial(len(u), np.ones(len(u)) / len(u), R).astype(float); return sym(((W @ A) / (W @ B)).reshape(R, K, K))
