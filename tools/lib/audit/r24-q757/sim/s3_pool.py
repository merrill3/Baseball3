# Part 4: is pooling honest? Drift inside a family; a right model's rows past two under P, by family and by row.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from vlib import *
T = 30000; b = BASE
names = b.names


def stats(t2, i):   # t2 (..., rows): drift variance row by row. Largest over the family's mean; largest over smallest SD (0 -> inf)
    v = t2[..., i]; m = v.mean(-1)
    return v.max(-1) / np.maximum(m, 1e-300), np.sqrt(v.max(-1) / np.maximum(v.min(-1), 1e-300))


print('FAMILY | rows | drift SD smallest, largest (row names of both) | largest/smallest | largest/pooled | chance of a largest-over-mean this big if every row truly had the pooled drift: drift untied, half common, packet\'s ties')
obs2 = TAU ** 2; sims = {}
for ties in ('none', 'family', 'mix'):
    rng = np.random.default_rng(55757); _, Yv, _ = world(rng, T, tau=TAUP, ties=ties); sims[ties] = np.maximum(0, Yv.var(1, ddof=1) - b.svar)
for n, i in FAM:
    if len(i) < 2:
        print('%-24s  1 | alone: nothing to pool, its error stays a two-year-spread number (drift %.3f, judged sampling %.3f)' % (n, TAU[i][0], b.sJ[i][0])); continue
    t = TAU[i]; c, r = stats(obs2, i); ps = []
    for ties in ('none', 'family', 'mix'):
        cs, _ = stats(sims[ties], i); ps.append((cs >= c).mean())
    nz = t[t > 0]
    print('%-24s %2d | %.3f (%s), %.3f (%s) | %s | %.2f | %.2f %.2f %.2f' % (n, len(i), t.min(), names[i[t.argmin()]], t.max(), names[i[t.argmax()]],
          ('%.1f' % (t.max() / t.min())) if t.min() > 0 else 'smallest is 0 (%d rows at 0); over the smallest above 0: %.1f' % ((t == 0).sum(), t.max() / nz.min()), t.max() / TAUP[i][0], *ps))
# the same question with the raw years' SD (no sampling taken out), largest over smallest
print('\nyears\' SD itself, largest over smallest, by family:', ' | '.join('%s %.1f' % (n, SD3[i].max() / SD3[i].min()) for n, i in FAM if len(i) > 1))
print('drift over judged sampling SD (how much of the error the drift is), median by family:', ' | '.join('%s %.1f' % (n, np.median(TAU[i] / b.sJ[i])) for n, i in FAM))

# a right model under P: rows past two and past four, family by family, in three worlds
print('\nA RIGHT MODEL UNDER P: rows past two of 100 (two-sided normal would give 4.6) and past four of 100 (normal .006), by family')
res = {}
for wn, kw in (('packet\'s world (each row its own drift, one mix)', {}), ('each row its own drift, untied', dict(ties='none')), ('pooled drift in every row, untied (pooling exactly true)', dict(tau=TAUP, ties='none')), ('pooled drift in every row, packet\'s ties', dict(tau=TAUP))):
    rng = np.random.default_rng(66757); J, Yv, mo = world(rng, T, **kw); z = np.abs(zmodel(b, err_P, J, Yv, mo)); res[wn] = z
    tk = kw.get('tau', TAU); zk = np.abs((mo.mean(1) - J) / np.sqrt(b.sJ ** 2 + .375 * tk ** 2 + b.svar / 4))
    e1, e2 = err_P(b, Yv, mo); ratio = np.sqrt((e1 ** 2 + e2 ** 2).mean(0) / (b.sJ ** 2 + .375 * tk ** 2 + b.svar / 4))
    print(' ', wn, '| all rows %.1f' % (100 * (z > 2).mean()))
    print('    past two:', ' | '.join('%s %.1f' % (n, 100 * (z[:, i] > 2).mean()) for n, i in FAM))
    print('    past four:', ' | '.join('%s %.2f' % (n, 100 * (z[:, i] > 4).mean()) for n, i in FAM))
    print('    P\'s error over the true error (root mean square; 1 = sized right), by family:', ' | '.join('%s %.2f' % (n, np.sqrt((ratio[i] ** 2).mean())) for n, i in FAM))
z = res['packet\'s world (each row its own drift, one mix)']
p2 = (z > 2).mean(0); p4 = (z > 4).mean(0)
print('\nrows a right model has past two over 12 of 100 under P, packet\'s world (row: past two, past four of 100; its own drift over its family\'s pooled drift; drift over judged sampling):')
for j in np.argsort(-p2):
    if p2[j] > .12:
        print('   %-40s %5.1f %5.2f | %.2f | %.1f' % (names[j], 100 * p2[j], 100 * p4[j], TAU[j] / max(TAUP[j], 1e-30), TAU[j] / b.sJ[j]))
print('rows whose own drift is over 1.5 of the pooled: %d of %d; their share of all rows past four in a right model under P: %.0f of 100' % ((TAU > 1.5 * TAUP).sum(), NR, 100 * p4[TAU > 1.5 * TAUP].sum() / p4.sum()))
print('the rows standing alone (families of one): their share of all rows past four: %.0f of 100' % (100 * p4[[54, 127, 128]].sum() / p4.sum()))
for g, i in zip(GS, b.gi):
    print('   group %s: chance of any row past four %.1f of 100; of that, from rows alone %.1f, from rows with drift over 1.5 of pooled %.1f' % (g, 100 * (z[:, i] > 4).any(1).mean(), 100 * (z[:, [j for j in i if j in (54, 127, 128)]] > 4).any(1).mean() if any(j in (54, 127, 128) for j in i) else 0, 100 * (z[:, [j for j in i if TAU[j] > 1.5 * TAUP[j]]] > 4).any(1).mean() if any(TAU[j] > 1.5 * TAUP[j] for j in i) else 0))

# the real years under P: which rows are past two
zy = zyear(b, True, b.Y)
for a in range(3):
    print('real year', YK[a], 'against the other two under P, rows past two:', '; '.join('%s %+.1f' % (names[j], zy[a, j]) for j in np.flatnonzero(np.abs(zy[a]) > 2)))
