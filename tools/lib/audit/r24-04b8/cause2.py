# The cause, part two: 1. where sinkers go wrong; 2. would misreads that go both ways do it (CPU.swing.lookCloser false)? 3. one lean a type against a lean and a blur a type: the best each can do.   python3 cause2.py PIT_DIR SEEDS
from lib8 import *; from scipy.optimize import least_squares
d = rec(sys.argv[1], 'today', [int(x) for x in sys.argv[2].split(',')], True); w = want8(d); arm = np.where(d['tl'], d['px'], -d['px']); same = d['sl'] == d['tl']; y = d['sw'] * 1.; two = d['s'] == 2
print('1. ours less MLB (pitches a 1,000 of the type): his arm side or glove side, low or high, by same or other side'); 
for t in (0, 1, 6):
    for nm, r in (('off', d['off']), ('in', d['zone'])): print('  ', T[t], f'{nm:4s}', '   '.join('%s %+5.1f (%3.0f)' % (n, 100 * (y - w)[k].mean(), 1000 * k.sum() / (d['t'] == t).sum()) for n, q in (('arm low', (arm > 0) & (d['z'] < 2.55)), ('arm high', (arm > 0) & (d['z'] >= 2.55)), ('glove low', (arm <= 0) & (d['z'] < 2.55)), ('glove high', (arm <= 0) & (d['z'] >= 2.55)), ('same side', same), ('other side', ~same)) for k in [r & (d['t'] == t) & q]))
HX = np.array([-7, -15, 3, 6, 16, 8, -14, -9.]); VZ = np.array([16, 8, 8, 1, 0, -10, 6, 2.]); m = np.where(d['tl'], -1, 1); dx = m * (-7 - HX[d['t']]) / 12; dz = (16 - VZ[d['t']]) / 12; mv = (abs(d['sx'] - d['px']) > 1e-4) | (abs(d['sz'] - d['z']) > 1e-4)
free = edge(d['px'] + dx, d['z'], 0) < edge(d['px'], d['z'], 0) - .01; R = np.array([mv[free & (d['t'] == t)].mean() if t else 0 for t in range(8)]); print('\n2. share of pitches misread', row(100 * R, '%5.0f')); r = R[d['t']]; s0 = swing(d)
def lev(f):
    lo, hi = -.6, .6
    for _ in range(14): k = (lo + hi) / 2; lo, hi = (k, hi) if f(k).mean() < s0.mean() else (lo, k)
    return f(k)
both = lev(lambda k: (1 - r) * swing(d, d['px'], d['z'], add=k) + r * swing(d, d['px'] + dx, d['z'] + dz, add=k))
for n, q in cells(d): print(f'   {n:16s} today', row(bytype(d, s0 - w, q)), ' | misreads both ways', row(bytype(d, both - w, q)))
print('\n3. the best by arithmetic (each count\'s level left as it is; misses over their own size, six numbers a type at most)'); C = [(d['t'] == t) & q for t in range(8) for q in (d['off'] & ~two, d['zone'] & ~two, d['off'] & two, d['zone'] & two)]
def go(kind):
    out = []
    for t in range(8):
        k = np.where(d['t'] == t)[0][::3]; e = {a: d[a][k] for a in ('sx', 'sz', 'o', 'nsd', 'line', 'tk')}; W, q2, o = w[k], two[k], d['off'][k]; M = [o & ~q2, ~o & ~q2, o & q2, ~o & q2]; nn = np.sqrt([x.mean() for x in M]); E = d['line'][k] - edge(e['sx'], e['sz']) - e['o'] + .097
        def f(v): L = v[0] + (v[2] * q2 if kind == 3 or (kind == 4 and t == 1) else 0); p = (1 - e['tk']) * Phi((E + L) / (e['nsd'] * (np.exp(v[1]) if kind > 1 else 1))); return np.array([100 * (p - W)[x].mean() for x in M]) * nn
        v = least_squares(f, np.zeros(3), diff_step=.01, method='trf', max_nfev=25).x; out.append((v, f(v) / nn, nn ** 2))
    V = np.array([x[0] for x in out]); G = np.array([x[1] for x in out]); N = np.array([x[2] for x in out]) * np.bincount(d['t'], minlength=8)[:, None]; agg = lambda i, j: abs((G[:, i] * N[:, i] + G[:, j] * N[:, j]) / (N[:, i] + N[:, j]))
    return V, G, N, agg
for kind, nm in ((1, 'a lean'), (2, 'a lean and a blur'), (4, 'a lean and a blur, and for sinkers another lean with two strikes'), (3, 'a lean, a blur and a two-strike lean, every type')):
    V, G, N, agg = go(kind); a, b = agg(0, 2), agg(1, 3); print(f'  {nm}: average miss off the zone %.2f, in it %.2f' % (a @ (N[:, 0] + N[:, 2]) / (N[:, 0] + N[:, 2]).sum(), b @ (N[:, 1] + N[:, 3]) / (N[:, 1] + N[:, 3]).sum())); print('      lean, ft  ', row(V[:, 0], '%+6.3f')); kind > 1 and print('      blur x    ', row(np.exp(V[:, 1]), '%6.2f')); kind > 2 and print('      two strikes', row(V[:, 2], '%+5.3f'))
    for i, n in enumerate(('off, before two', 'in, before two', 'off, two', 'in, two')): print(f'      {n:16s}', row(G[:, i]))
