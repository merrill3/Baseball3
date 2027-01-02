# Part 1: the packet's form (k past two, none past four; errors row by row) with my own simulation, two seeds, and the attacks on its construction.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from vlib import *
T = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
b = BASE; CAP = 4


def block(seed, full, **kw):
    rng = np.random.default_rng(seed); J, Yv, mo = world(rng, T, **kw)
    z = zmodel(b, err_plan, J, Yv, mo); n, x = tally(b, z)
    tau = kw.get('tau', None); tau = TAU if tau is None else tau
    zk = (mo.mean(1) - J) / np.sqrt(b.sJ ** 2 + .375 * tau ** 2 + b.svar / 4 + (tau ** 2 / 4 if kw.get('mdrift') else 0)); nk, xk = tally(b, zk)
    K0, Kn, K, j = find_k(b, n, x, CAP)
    print('  rows past two of 100: %.1f, past three %.2f, past four %.3f | errors known: %.1f, %.2f, %.3f' % tuple(100 * (np.abs(v) > c).mean() for v in (z, zk) for c in (2, 3, 4)))
    print('  k a group (None = no k reaches 9 in 10):', dict(zip(GS, K0)), '| pass at that k (cap alone where None):', pc(passes(n, x, Kn, CAP).mean(0)), '| all six at once %.1f' % (100 * passes(n, x, Kn, CAP).all(1).mean()),
          '| after %d raises %s: %.1f | the cap of four alone, by group %s, all %.1f' % (j, K, 100 * passes(n, x, K, CAP).all(1).mean(), pc((x <= CAP).mean(0)), 100 * (x <= CAP).all(1).mean()))
    print('  errors known: k a group', dict(zip(GS, find_k(b, nk, xk, CAP)[0])), '| all at once with the k above %.1f' % (100 * passes(nk, xk, Kn, CAP).all(1).mean()))
    if full:
        print('  pass of 100 by k, none past four | A B C D E F | errors known')
        for k in range(0, 11):
            print('   k=%2d' % k, pc(passes(n, x, [k] * 6, CAP).mean(0)), '|', pc(passes(nk, xk, [k] * 6, CAP).mean(0)))
        print('  rows past two in a right model, mean a group:', *('%s %.1f' % v for v in zip(GS, n.mean(0))))
        zy = zyear(b, False, Yv); ny, xy = tally(b, zy)
        print('  a made year of MLB\'s kind against the other two: passes, k a group:', pc(passes(ny, xy, Kn, CAP).mean((0, 1))), 'all six %.1f' % (100 * passes(ny, xy, Kn, CAP).all(-1).mean()), '| raised k:', pc(passes(ny, xy, K, CAP).mean((0, 1))), 'all six %.1f' % (100 * passes(ny, xy, K, CAP).all(-1).mean()))
        for fr in (.5, .75):
            h = zmodel(b, err_plan, J, Yv, mo, slope_shift(fr)); nh, xh = tally(b, h)
            print('  a model with %.2f of the slope by step PASSES, k a group:' % fr, pc(passes(nh, xh, Kn, CAP).mean(0)), '| rows past two, mean', *('%s %.1f' % v for v in zip(GS, nh.mean(0))))
    return Kn


print('PACKET\'S CONSTRUCTION, my code, T = %d a seed' % T)
for seed in (11757, 22757):
    print(' seed', seed); Kn = block(seed, True)
print('\nMLB\'S REAL YEARS, each against the other two, as the rule would (no chance in it)')
zy = zyear(b, False, b.Y); ny, xy = tally(b, zy)
for a in range(3):
    print('  ', YK[a], *('%s %d past two, largest %.1f%s;' % (GS[i], ny[a, i], xy[a, i], '' if (ny[a, i] <= Kn[i] and xy[a, i] <= CAP) else ' FAILS') for i in range(6)))
print('\nATTACKS ON THE CONSTRUCTION (one seed each, same T)')
V = [('the model\'s four seasons each a random year (packet: 2024 twice, 2025, 2026)', dict(seasons='random')),
     ('JUDGED\'s sampling tied to the years\' own draws (it shares their games; packet: drawn apart)', dict(jtied=True)),
     ('both of those', dict(jtied=True, seasons='random')),
     ('drift with NO ties between rows (packet: one mix of three year vectors)', dict(ties='none')),
     ('drift half common to the family, half the row\'s own', dict(ties='family')),
     ('drift of the family\'s pooled size in every row, packet\'s ties', dict(tau=TAUP)),
     ('drift of the family\'s pooled size, no ties', dict(tau=TAUP, ties='none')),
     ('the model\'s seasons drift as MLB\'s years do (a "real four-season" model), packet\'s ties', dict(mdrift=True)),
     ('drift .8 of the packet\'s (if cutting negatives to 0 made it too large)', dict(tau=.8 * TAU)),
     ('drift 1.25 of the packet\'s', dict(tau=1.25 * TAU))]
for nm, kw in V:
    print(' ', nm); block(33757, False, **kw)
# is the drift sized right? work the drift out again from made years and compare with what went in
rng = np.random.default_rng(44757)
for nm, kw in (('packet\'s world', {}), ('pooled drift, no ties', dict(tau=TAUP, ties='none'))):
    J, Yv, mo = world(rng, 20000, **kw); t2 = np.maximum(0, Yv.var(1, ddof=1) - b.svar); tin = (TAU if not kw else TAUP) ** 2
    print('\n drift worked out again from made years over the drift put in (variance; 1 = cutting at 0 adds nothing),', nm)
    print('  ', ' | '.join('%s %.2f' % (n, t2[:, i].mean() / max(tin[i].mean(), 1e-30)) for n, i in FAM))
    raw = (Yv.var(1, ddof=1) - b.svar)
    print('   not cut at 0:', ' | '.join('%s %.2f' % (n, raw[:, i].mean() / max(tin[i].mean(), 1e-30)) for n, i in FAM))
