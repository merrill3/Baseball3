# Part 2, more: the three large parts cut into the pieces a step would move, for the prices.   python3 pieces.py PACK.npz PIT_DIR ARM YEARS     (chain; the piece alone, then with MLB's other parts in place)
# Errors: six pairs of a season and a sixth of MLB's games.
from lib3 import *; from concurrent.futures import ProcessPoolExecutor
pk, pit, arm = sys.argv[1:4]; Y = [int(x) for x in sys.argv[4].split(',')]; lg = lambda p: np.log(np.clip(p, 1e-9, 1 - 1e-9) / (1 - np.clip(p, 1e-9, 1 - 1e-9)))
def shift(p, target, g, n, N):                                         # our rates moved on the log odds, one number a group, until each group's mean is the target's
    x = lg(p); T_ = np.bincount(g, n * target, N) / np.maximum(np.bincount(g, n, N), 1e-9); a = np.zeros(N)
    for _ in range(40): q = sg(x + a[g]); a += np.clip((T_ - np.bincount(g, n * q, N) / np.maximum(np.bincount(g, n, N), 1e-9)) / np.maximum(np.bincount(g, n * q * (1 - q), N) / np.maximum(np.bincount(g, n, N), 1e-9), 1e-4), -1, 1)
    return sg(x + a[g])
def job(k):
    M = mlb(pk, Y); M = M if k == 6 else {a: v[np.unique(M['gm'], return_inverse=True)[1] % 6 == k] for a, v in M.items()}; E = engine([f'{pit}/{arm}-{s}.pit' for s in (range(104, 110) if k == 6 else [104 + k])])
    # each pitch set by its cells; region: in the zone or off it, near two edges or not
    def side(d): cc, K, n = cells(d); return cc, K, n
    tm, te = tables(M), tables(E); i, j = keys(M)[0]['U']; tk = M['take']; U0 = fit(np.zeros(tk.sum(), int), j[tk], M['cs'][tk].astype('f8'), (1, keys_n['U'][1])); o = {}
    def code(d, cc, K): return None
    ce, Ke, ne = side(E); cm, Km, nm = side(M)
    # region of each cell, read back from the distance level (0-2 in the zone, 3-6 off it) and the umpire's fine cells (off two edges)
    reg = lambda K: (K['S'][0] % 7 >= 3).astype(int); g3 = lambda K: (K['S'][0] // 7) % 3
    def sums(c, n, r): N = np.bincount(c, n, 12); m = lambda v: np.bincount(c, n * v, 12) / N; tk, ct = 1 - r['S'], r['S'] * (1 - r['W']); h = m(tk * r['H']); x = m(ct * (1 - r['F'])); return chain(m(tk * (1 - r['H']) * (1 - r['U'])), m(tk * (1 - r['H']) * r['U']) + m(r['S'] * r['W']), m(ct * r['F']), x, h, m(ct * (1 - r['F']) * r['C']) / x)
    rate = lambda t, K: {p: at(t, K, p) for p in 'USWFCH'}; ours, mlbs = rate(te, Ke), rate(tm, Ke); b = sums(ce, ne, ours); G = lambda f, c, K: f(c, K)
    def rew(gE, gM, N): a, t = np.bincount(gE, ne, N) / ne.sum(), np.bincount(gM, nm, N) / nm.sum(); ca, ct_ = np.bincount(ce, ne, 12) / ne.sum(), np.bincount(cm, nm, 12) / nm.sum(); return ne * (t[gE] / ct_[ce]) / np.maximum(a[gE] / ca[ce], 1e-12)
    z = rew(ce * 2 + reg(Ke), cm * 2 + reg(Km), 24); zt = rew((ce * 2 + reg(Ke)) * 3 + g3(Ke), (cm * 2 + reg(Km)) * 3 + g3(Km), 72); d7 = rew((ce * 7 + Ke['S'][0] % 7) * 3 + g3(Ke), (cm * 7 + Km['S'][0] % 7) * 3 + g3(Km), 252)
    o['P: zone % by count only'] = sums(ce, z, ours) - b; o['P: and by type group'] = sums(ce, zt, ours) - b; o['P: and how far from the edge'] = sums(ce, d7, ours) - b; o['P: everything (corners, height, side too)'] = sums(cm, nm, rate(te, Km)) - b
    u0 = sg(U0[0][0] + U0[1][Ke['U'][1]]); uc = shift(ours['U'], mlbs['U'], ce, ne * (1 - ours['S']), 12); us = shift(ours['U'], u0, np.zeros(len(ce), int), ne * (1 - ours['S']), 1)
    o['U: one zone for all counts, size alone'] = sums(ce, ne, {**ours, 'U': us}) - b; o['U: one zone for all counts, MLB\'s shape (size and corners)'] = sums(ce, ne, {**ours, 'U': u0}) - b; o['U: by count too'] = sums(ce, ne, {**ours, 'U': mlbs['U']}) - b; o['   so by count alone adds'] = o['U: by count too'] - o['U: one zone for all counts, MLB\'s shape (size and corners)']
    gs = np.zeros(len(ce), int) + reg(Ke); s0 = shift(ours['S'], mlbs['S'], gs, ne, 2); s1 = shift(ours['S'], mlbs['S'], ce * 2 + reg(Ke), ne, 24)
    o['S: how often in and off the zone, all counts alike'] = sums(ce, ne, {**ours, 'S': s0}) - b; o['S: how often in and off the zone, by count'] = sums(ce, ne, {**ours, 'S': s1}) - b; o['S: everything (corners, types, heights too)'] = sums(ce, ne, {**ours, 'S': mlbs['S']}) - b
    two = ce % 3 == 2; o['S: MLB\'s, with two strikes only'] = sums(ce, ne, {**ours, 'S': np.where(two, mlbs['S'], ours['S'])}) - b; o['S: MLB\'s, before two strikes only'] = sums(ce, ne, {**ours, 'S': np.where(two, ours['S'], mlbs['S'])}) - b
    o['U by count + S by count (4b6 and 4b7 together)'] = sums(ce, ne, {**ours, 'U': mlbs['U'], 'S': mlbs['S']}) - b; o['zone % by count + U + S'] = sums(ce, z, {**ours, 'U': mlbs['U'], 'S': mlbs['S']}) - b
    return o
_d = {k: v[:10] for k, v in mlb(pk, (2025,)).items()}; keys_n = keys(_d)[1]
if __name__ == '__main__':
    with ProcessPoolExecutor(2) as p: J = [f.result() for f in [p.submit(job, k) for k in (6, 0, 1, 2, 3, 4, 5)]]
    print(f"{arm}, MLB {Y}: the change in walks, strikeouts, first-pitch strikes, wOBA x1000")
    for k in J[0]: e = np.std([x[k] for x in J[1:]], 0, ddof=1) / 6 ** .5; print(f'  {k:62s}' + ''.join(f'{x:+8.2f} ±{y:4.2f}' for x, y in zip(J[0][k], e)))
