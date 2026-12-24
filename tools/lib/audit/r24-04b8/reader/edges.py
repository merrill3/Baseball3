# Two-strike pitches near the edge: where MLB throws them and we don't (no model).   python3 edges.py MINE.npz PIT_DIR SEEDS ARM
import sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); from lib8 import rec, T
RB = 1.45 / 12; z = np.load(sys.argv[1]); m = np.isin(z['y'], (2024, 2025)) & z['ok'] & (z['t'] < 9) & (z['c'] % 3 == 2) & np.isfinite(z['px'] + z['z'] + z['top']); M = {k: z[k][m] for k in ('px', 'z', 'bot', 'top', 't', 'c', 'sl', 'tl', 'sw', 'cs')}; b, t = M['bot'] - RB, M['top'] + RB; M['z'] = 1.6 + 1.9 * (M['z'] - b) / (t - b); M['u'] = np.where(M['sl'], M['px'], -M['px'])
A = rec(sys.argv[2], sys.argv[4], [int(s) for s in sys.argv[3].split(',')]); q = A['s'] == 2; E = {k: A[k][q] for k in ('px', 'z', 'u', 't', 'c', 'sl', 'tl', 'sw', 'cs')}
def parts(d):
    a, lo, hi = abs(d['px']) - .83, 1.6 - d['z'], d['z'] - 3.5; v = np.maximum(lo, hi); e = np.maximum(a, v); s = (e > -.2) & (e < .3); two = s & (a > -.2) & (v > -.2); N = len(e) / 1000; f = lambda k: '%5.1f thrown %4.1f looking' % (k.sum() / N, (d['cs'] & k).sum() / N)
    return dict(edge=s, low=s & ~two & (lo == e), high=s & ~two & (hi == e), inside=s & ~two & (a == e) & (d['u'] > 0), outside=s & ~two & (a == e) & (d['u'] < 0), corners=two), f, N
(p, f, N), (P, F, N2) = parts(E), parts(M); print('two-strike pitches from 0.2 ft inside the edge to 0.3 off it, a 1,000: ours | MLB 2024-25')
for k in p: print(f'  {k:9s}', f(p[k]), '|', F(P[k]))
print('  by type, thrown there a 100 of the type, ours / MLB:', ' '.join('%s %.1f/%.1f' % (T[j], 100 * p['edge'][E['t'] == j].mean(), 100 * P['edge'][M['t'] == j].mean()) for j in range(8))); print('  by balls:', ' '.join('%d-2 %.1f/%.1f' % (b, 100 * p['edge'][E['c'] == 3 * b + 2].mean(), 100 * P['edge'][M['c'] == 3 * b + 2].mean()) for b in range(4)))
print('  called a 100 takes there:', '%.1f / %.1f' % (100 * E['cs'][p['edge'] & ~E['sw']].mean(), 100 * M['cs'][P['edge'] & ~M['sw']].mean()))
print('\nthe same edge pitches: % taken, % of takes called, ours | MLB; then what is owed to each, looking a 1,000 two-strike pitches')
for k in list(p)[1:]:
    a, b_ = p[k], P[k]; n0, n1 = a.sum() / N, b_.sum() / N2; t0, t1 = (~E['sw'][a]).mean(), (~M['sw'][b_]).mean(); c0, c1 = E['cs'][a & ~E['sw']].mean(), M['cs'][b_ & ~M['sw']].mean(); print(f'  {k:9s} {100 * t0:5.1f} {100 * c0:5.1f} | {100 * t1:5.1f} {100 * c1:5.1f}   thrown {(n1 - n0) * t0 * c0:+.1f}, takes {n1 * (t1 - t0) * (c0 + c1) / 2:+.1f}, calls {n1 * (c1 - c0) * (t0 + t1) / 2:+.1f}')
y = np.load(sys.argv[1])['y'][m]
for w in (2024, 2025): j = y == w; print(f'  MLB {w}: called a 100 edge takes', ' '.join('%s %.1f' % (k, 100 * M['cs'][P[k] & ~M['sw'] & j].mean()) for k in list(P)[1:]))
for nm, d, X in (('ours', E, p), ('MLB', M, P)): print(f'  {nm}: outside edge by batter and pitcher side, % taken / called:', ' '.join('%s %.1f/%.1f' % (n, 100 * (~d['sw'])[k].mean(), 100 * d['cs'][k & ~d['sw']].mean()) for n, k in (('LHB v RHP', X['outside'] & d['sl'] & ~d['tl']), ('LHB v LHP', X['outside'] & d['sl'] & d['tl']), ('RHB v RHP', X['outside'] & ~d['sl'] & ~d['tl']), ('RHB v LHP', X['outside'] & ~d['sl'] & d['tl']))))
