import sys; sys.path.insert(0, "/tmp/claude-0/s/436410762147/scratchpad/v750/pay/"); from lib import *; from b1 import *
m0, o0 = mlb(), ours(); M1 = prep(m0); O1 = prep(o0); m = setup(M1.copy()); o = setup(O1.copy()); T = np.bincount(m.cell, minlength=144).astype(float); T /= T.sum()
P = lambda a, f='%.1f': ' '.join(f % x for x in a)
for nm, lo, hi in (('10 to 25', 10, 25), ('0 to 35', 0, 35), ('under 10', -99, 9.99), ('25 up', 25.01, 99)):
    for t, q, ml in (('MLB', m, True), ('ours', o, False)):
        x = q[q.la.between(lo, hi)].reset_index(drop=True); Tx = np.bincount(m.cell[m.la.between(lo, hi)], minlength=144).astype(float); Tx /= Tx.sum(); S, E, SL = run(x, 'ev', Tx, ml, draws=60)
        a, e = SL[(2, 4)]; print('%-9s %-5s mean %s | 50th %s | 75th %s | 90th %s' % (nm, t, *[' '.join('%+.2f(%.2f)' % (a[i, p], e[i, p]) for p in range(3)) for i in (0, 2, 3, 4)]))
        print('      mean by step', P(S[:, 0]), '\n      90th by step', P(S[:, 4]), '\n      foul of 100', P([100 * (~x.fair)[x.bin == j].mean() for j in range(16)], '%.0f'))
