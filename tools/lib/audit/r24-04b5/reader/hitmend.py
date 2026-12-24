# Whose fault is the side: where the pitches go, or the chance that one hits? MLB's own chance by side is put on our pitches, and ours on MLB's; then the smallest mend, two numbers.   python3 -I hitmend.py LIBDIR MLB.npz SEASONS_DIR SEEDS
import sys; sys.path.insert(0, sys.argv[1]); from lib import *
seeds = [int(x) for x in sys.argv[4].split(',')]; S = {a: eng(sys.argv[3], a, seeds) for a in ('today', 'point')}; S['MLB'] = mlb(sys.argv[2], range(2021, 2027))
for d in S.values(): d['same'] = d['sl'] == d['tl']; d['in'] = d['u'] - HW; d['q'] = d['tk'] | d['hb']; d['n'] = len(d['c'])
def ours(d, z=None): z = d['z'] if z is None else z; return 1 / (1 + np.exp(-(-10 + 3.52 * (d['in'] + HW) + 1. * (z < 1) + 2.44 * (z >= 3)))) * (d['in'] > 0)
def X(d, m): i = d['in'][m] + HW; z = d['z'][m]; return np.column_stack([np.ones(m.sum()), i, z < 1, z >= 3])
def logit(x, y):
    b = np.zeros(x.shape[1]); b[0] = -5
    for _ in range(40): p = 1 / (1 + np.exp(-x @ b)); g = x.T @ (y - p); Hs = (x * (p * (1 - p))[:, None]).T @ x; b += np.clip(np.linalg.solve(Hs, g), -2, 2)
    return b
M = S['MLB']; B = {}
for s in (True, False): m = M['q'] & (M['in'] > 0) & (M['same'] == s); B[s] = logit(X(M, m).astype(float), M['hb'][m]); print('MLB chance to hit on a pitch not swung at,', 'same side ' if s else 'other side', 'base %.2f, a foot %.2f, low %.2f, high %.2f' % tuple(B[s]))
def theirs(d):
    p = np.zeros(d['n'])
    for s in (True, False): m = (d['in'] > 0) & (d['same'] == s); p[m] = 1 / (1 + np.exp(-(X(d, m).astype(float) @ B[s])))
    return p
PA = lambda d, m: (m & d['pa']).sum(); r = lambda d, p, m: 100 * p[m & d['q']].sum() / PA(d, m)
print('\nhit batters, % of batters faced: same side, other side, all')
for n, d in S.items():
    for w, p in (('as played', d['hb'] * 1.), ("our chance", ours(d)), ("MLB's chance by side", theirs(d))): print(f'  {n:6s}{w:22s}', '%.2f  %.2f  %.2f' % (r(d, p, d['same']), r(d, p, ~d['same']), r(d, p, d['same'] | True)))
d = S['point']; o = ours(d); sh = lambda a: np.where(o > 0, 1 / (1 + (1 - o) / np.maximum(o, 1e-12) * np.exp(-a)), 0)
def bis(s, want):
    lo, hi = -3., 3.
    for _ in range(40):
        k = (lo + hi) / 2
        if r(d, sh(k), d['same'] == s) < want: lo = k
        else: hi = k
    return lo
a, b = bis(True, r(M, M['hb'] * 1., M['same'])), bis(False, r(M, M['hb'] * 1., ~M['same'])); p = np.where(d['same'], sh(a), sh(b)); print(f'\nthe mend on the point: base {a:+.2f} on the same side, {b:+.2f} on the other: all %.2f' % r(d, p, d['same'] | True))
q = np.searchsorted(np.quantile(d['sd'], [1 / 3, 2 / 3]), d['sd']); print('  by Command, sharp to wild: as played', ' / '.join('%.2f' % r(d, d['hb'] * 1., q == k) for k in range(3)), '  mended', ' / '.join('%.2f' % r(d, p, q == k) for k in range(3)), '  today', ' / '.join('%.2f' % r(S['today'], S['today']['hb'] * 1., np.searchsorted(np.quantile(S['today']['sd'], [1 / 3, 2 / 3]), S['today']['sd']) == k) for k in range(3)))
f = lambda d, p, t, s: 1000 * (p * d['q'])[(d['t'] == t) & (d['same'] == s)].sum() / ((d['t'] == t) & (d['same'] == s)).sum(); w = np.array([[((M['t'] == t) & (M['same'] == s)).sum() for s in (True, False)] for t in range(8)], float); mm = np.array([[f(M, M['hb'] * 1., t, s) for s in (True, False)] for t in range(8)])
for n, dd, pp in (('today', S['today'], S['today']['hb'] * 1.), ('point', d, d['hb'] * 1.), ('point, mended', d, p)): v = np.array([[f(dd, pp, t, s) for s in (True, False)] for t in range(8)]); print(f'  miss over the 16 cells of type and side, hits a 1,000 pitches, {n:14s} %.2f' % ((abs(v - mm) * w).sum() / w.sum()), '  sinkers same side %.1f (MLB %.1f)' % (v[1][0], mm[1][0]))
u = lambda d, m: 1000 * (d['in'][m] > .77).mean(); print('\npitches 1.6 ft or more inside of the middle, a 1,000: same side, other side;', '  '.join('%s %.1f %.1f' % (n, u(x, x['same']), u(x, ~x['same'])) for n, x in S.items()))
