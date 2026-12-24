# Part 1: the 12 counts, MLB beside the engines; plain, then at like places (our pitches, MLB's rate at each one's place, type and count).   python3 counts12.py PACK.npz PIT_DIR ARM ...
# Errors: MLB over 12 lots of games; ours between seasons; a gap's from both.
from lib3 import *; from concurrent.futures import ProcessPoolExecutor
pk, pit, arms = sys.argv[1], sys.argv[2], sys.argv[3:]; SEEDS = [s for s in range(104, 110)]
def edge(d):                                                           # the umpire's edge on a side away from the corners: feet outside the zone's where a take is called a strike half the time
    lo = np.minimum(d['a'], d['bb_']); m = d['take'] & (lo < -.3) & (abs(d['e']) < .5); o = []
    for i in range(12):
        k = m & (d['c'] == i); x, y = d['e'][k].astype('f8'), d['cs'][k] * 1.; A, B = 0., 10.
        for _ in range(25):
            p = sg(A - B * x); w = p * (1 - p); g = np.array([(y - p).sum(), -((y - p) * x).sum()]); Hs = np.array([[w.sum(), -(w * x).sum()], [-(w * x).sum(), (w * x * x).sum()]]); A, B = np.array([A, B]) + np.linalg.solve(Hs + 1e-6 * np.eye(2), g)
        o.append(12 * A / B)
    return np.array(o)
def rows(d):
    c = d['c']; r = lambda v, m: 100 * np.bincount(c[m], v[m], 12) / np.maximum(1, np.bincount(c[m], minlength=12)); al = np.ones(len(c), bool); iz = d['e'] <= 0; ct = np.isin(d['o'], (3, 4)); ip = d['o'] == 4
    return {'zone %': r(iz, al), "umpire's edge, inches outside": edge(d), 'swings in the zone %': r(d['sw'], iz), 'swings off it %': r(d['sw'], ~iz), 'whiffs a swing %': r(d['o'] == 2, d['sw']), 'fouls a contact %': r(d['o'] == 3, ct), 'wOBA in play': 10 * r(d['w'], ip), 'strikes %': r((d['o'] != 0) & (d['o'] != 5), al), 'wOBA after': after(d), 'reached by, % of batters': 100 * np.bincount(c[np.unique(d['pa'] * 12 + c, return_index=True)[1]], minlength=12) / len(np.unique(d['pa']))}
def side(a):
    n, y = a; d = mlb(pk, y, True) if y else engine([f'{pit}/{n}-{s}.pit' for s in SEEDS]); g = np.unique(d['gm'], return_inverse=True)[1]; K = 6 if not y else 12; L = [rows({k: v[g % K == i] for k, v in d.items()}) for i in range(K)]; f = rows(d)
    return n, {k: (f[k], np.std([l[k] for l in L], 0, ddof=1) / K ** .5) for k in f}
def like(a):                                                           # our rate less MLB's at our own places, by count, each season against its own sixth of MLB's games
    M, Mu = mlb(pk, (2024, 2025)), mlb(pk, (2025,)); lot = lambda d, i: {k: v[np.unique(d['gm'], return_inverse=True)[1] % 6 == i] for k, v in d.items()}; full = {**tables(M, 'SWFC'), **tables(Mu, 'UH')}; R = []
    def gap(d, t):
        K = keys(d)[0]; c = d['c']; iz = d['e'] <= 0; ct = np.isin(d['o'], (3, 4)); o = {}
        for nm, p, m, y in (('swings in the zone', 'S', iz, d['sw']), ('swings off it', 'S', ~iz, d['sw']), ('called strikes on takes', 'U', d['take'], d['cs']), ('whiffs a swing', 'W', d['sw'], d['o'] == 2), ('fouls a contact', 'F', ct, d['o'] == 3), ('wOBA in play', 'C', d['o'] == 4, d['w'])):
            q = at(t, {p: (K[p][0][m], K[p][1][m])}, p); o[nm] = (1000 if p == 'C' else 100) * np.r_[np.bincount(c[m], y[m] - q, 12) / np.maximum(1, np.bincount(c[m], minlength=12)), (y[m] - q).mean()]
        return o
    X = [engine([f'{pit}/{a}-{s}.pit']) for s in SEEDS]; T6 = [{**tables(lot(M, i), 'SWFC'), **tables(lot(Mu, i), 'UH')} for i in range(6)]; G = [gap(d, full) for d in X]; G6 = [gap(d, t) for d, t in zip(X, T6)]
    return a, {k: (np.mean([g[k] for g in G], 0), np.std([g[k] for g in G6], 0, ddof=1) / 6 ** .5) for k in G[0]}
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as p:
        f1 = [p.submit(side, x) for x in [('MLB', (2024, 2025)), ('MLB 2025', (2025,)), ('MLB 2024', (2024,)), ('MLB 21-23', (2021, 2022, 2023))] + [(a, None) for a in arms]]; f2 = [p.submit(like, a) for a in arms]; X = dict(f.result() for f in f1); G = dict(f.result() for f in f2)
    print('1. Plain. MLB is 2024-25. Second line of each: the error'); H = ' ' * 26 + ''.join(f'{c:>8s}' for c in CNT)
    for k in X['MLB']:
        print('\n' + k + '\n' + H); D3 = 1 if k != "umpire's edge, inches outside" else 2
        for n in X: v, e = X[n][k]; print(f'{n:>26s}' + ''.join(f'{x:8.{D3}f}' for x in v) + '\n' + ' ' * 26 + ''.join(f'{x:8.{D3 + 1}f}' for x in e))
    print('\n2. At like places: ours less MLB at the same place, type and count (umpires 2025; the rest 2024-25)\n' + H + '     all')
    for a in arms:
        for k, (v, e) in G[a].items(): print(f'{a:>5s} {k:>20s}' + ''.join(f'{x:8.1f}' for x in v) + '\n' + ' ' * 21 + 'error' + ''.join(f'{x:8.2f}' for x in e))
