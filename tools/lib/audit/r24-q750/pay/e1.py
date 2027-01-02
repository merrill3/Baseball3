# E: noise in measured bat speed. (1) a true straight line on MLB's swings; (2) ours, hold-back on and undone, with noise added to bs; (3) ceiling ratio by step
import sys; sys.path.insert(0, "/tmp/claude-0/s/436410762147/scratchpad/v750/pay/"); from lib import *; from b1 import *
m0, o0 = mlb(), ours(); M1 = prep(m0); O1 = prep(o0); m = setup(M1.copy()); T = np.bincount(m.cell, minlength=144).astype(float); T /= T.sum(); r = np.random.default_rng(11)
P = lambda a, f='%.2f': ' '.join(f % x for x in a)
def noise(n, kind):
    if kind[0] == 'g': return r.normal(0, kind[1], n)
    return np.where(r.random(n) < kind[2], r.normal(0, kind[3], n), r.normal(0, kind[1], n))  # mixture: mostly kind[1], a share kind[2] of SD kind[3]
KINDS = (('g', 0.0), ('g', 1.0), ('g', 1.5), ('g', 2.0), ('mix', 1.0, .05, 5.0))
nm = lambda k: 'none' if k[1] == 0 else 'SD %.1f' % k[1] if k[0] == 'g' else 'SD %.1f with %d of 100 at SD %.0f' % (k[1], 100 * k[2], k[3])
print('== (1) true straight line 1.00 an mph on MLB swings: three pieces read back (plain within-unit fit, nothing held; the hitter mean re-estimated from the noisy sample)')
u = M1.unit.values; sd = M1.d.std()
for k in KINDS:
    v = k[1] ** 2 if k[0] == 'g' else (1 - k[2]) * k[1] ** 2 + k[2] * k[3] ** 2
    t = M1.d.values * np.sqrt(max(1 - v / sd ** 2, 0)); R = []
    for rep in range(5):
        bs = M1.mu.values + t + noise(len(t), k); q = pd.DataFrame(dict(bs=bs, unit=u, y=M1.y.values, who=M1.who.values, ev=t + r.normal(0, 10, len(t)))); q['d'] = q.bs - q.groupby('unit').bs.transform('mean'); q = q[q.d.abs() <= 10]
        R.append([fit(q, mode='none', k1=a, k2=b)[0] for a, b in ((2, 4), (0, 4), (3, 5))])
    R = np.mean(R, 0); print('noise %-32s knots 2,4: %s | 0,4: %s | 3,5: %s | share of variance that is noise %.2f' % (nm(k), P(R[0]), P(R[1]), P(R[2]), v / sd ** 2))
print('== (2) ours with noise added to bs (own mean re-estimated): three-piece line through the steps, knots 2,4, at the 90th | 50th | mean; then 0,4 at the 90th')
paid = O1.bs - .9 * 1.4 * np.log1p(np.exp((O1.dv - 2.1) / 1.4)); O1['evn'] = O1.ev * (.2242 * .9 * O1.mph + 1.2242 * O1.bs) / (.2242 * .9 * O1.mph + 1.2242 * paid)
for k in KINDS:
    q = O1.copy(); q['bs'] = q.bs + noise(len(q), k); q['d'] = q.bs - q.groupby('unit').bs.transform('mean'); q = setup(q[q.d.abs() <= 10].reset_index(drop=True))
    for y, t in (('ev', 'hold-back on '), ('evn', 'hold-back off')):
        S, E, SL = run(q, y, T, False); a, e = SL[(2, 4)]; b, eb = SL[(0, 4)]
        print('%s noise %-30s 90th %s | 50th %s | mean %s || 0,4 90th %s | 90th at steps -4,0,+4,+7: %s' % (t, nm(k), *[' '.join('%+.2f(%.2f)' % (a[i, p], e[i, p]) for p in range(3)) for i in (4, 2, 0)], ' '.join('%+.2f' % b[4, p] for p in range(3)), P(S[[4, 8, 12, 15], 4], '%.1f')))
S, E, SL = run(m, 'ev', T, True, draws=60); a, e = SL[(2, 4)]; b, eb = SL[(0, 4)]
print('MLB all touched                                   90th %s | 50th %s | mean %s || 0,4 90th %s | 90th at steps -4,0,+4,+7: %s' % (*[' '.join('%+.2f(%.2f)' % (a[i, p], e[i, p]) for p in range(3)) for i in (4, 2, 0)], ' '.join('%+.2f' % b[4, p] for p in range(3)), P(S[[4, 8, 12, 15], 4], '%.1f')))
print('== (3) exit speed as a share of the swing\'s most (1.23 bat + .2116 pitch), of 100: 75th, 90th, 95th, 99th by step, reweighted; and squared up (80 up) of 100')
for t, q, ml in (('MLB', m, True), ('ours paid', setup(O1.copy()), False), ('MLB fair', m[m.fair].reset_index(drop=True), True), ('ours fair', setup(O1[O1.fair].reset_index(drop=True)), False)):
    q['ratio'] = 100 * q.ev / (1.23 * q.bs + .2116 * q.mph); q['sq'] = 100. * (q.ratio >= 80)
    C = Curve(q, 'ratio', T); B = []
    for j, (x, cell, who, d) in enumerate(C.B):
        n = np.bincount(cell, minlength=144); w = (T / np.maximum(n, 1))[cell]; B.append(wq(x, w, (75, 90, 95, 99)) + [np.sum(w * (x >= 80)) / w.sum() * 100])
    B = np.array(B)
    for i, l in enumerate(('75th', '90th', '95th', '99th', 'squared up')): print('%-10s %-10s' % (t, l), P(B[:, i], '%.1f'))
print('== all launches, the session\'s regression with depth held finer (my bins) and not at all: MLB all touched, fair, foul; ours')
for t, q, cl in (('MLB all', M1, 'who'), ('MLB fair', M1[M1.fair].reset_index(drop=True), 'who'), ('MLB foul', M1[~M1.fair].reset_index(drop=True), 'who'), ('ours all', O1, 'y')):
    for md in ('session', 'bins', 'nodepth'): show('%s, %s' % (t, md), fit(q, mode=md, cl=cl))
x = M1[(M1.dep < 12) | (M1.dep >= 48)]; print('MLB balls outside 12 to 48 inches: %.1f of 100; their mean d %.2f; foul of 100 %.1f; mean ev %.1f' % (100 * len(x) / len(M1), x.d.mean(), 100 * (~x.fair).mean(), x.ev.mean()))
x = O1[(O1.dep < 12) | (O1.dep >= 48)]; print('ours outside 12 to 48 inches: %.1f of 100; mean d %.2f; foul of 100 %.1f' % (100 * len(x) / len(O1), x.d.mean(), 100 * (~x.fair).mean()))
