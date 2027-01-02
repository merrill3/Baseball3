# Extras: the real ruler's own allowance for D's level; other readings of P; E's hard balls in relative terms.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from vlib import *
T = 30000; LV = Layout(True); b = BASE
print('ON THE REAL RULER (MLB\'s three real years, no simulation): the error of D\'s level row and what a model all 1.0 mph high in D would read (model error = its sampling alone)')
for name, lay, errf, cap in (('P+', LV, err_P, 4), ('none past six / eight, shift out', LV, err_plan, 6)):
    e1, _ = errf(lay, lay.Y, None); e2 = np.sqrt(lay.svar[NR]) / 2; h = np.hypot(e1[NR], e2)
    print('  %s: MLB error %.3f, with the model\'s %.3f; 1.0 mph = %.1f errors, 0.5 mph = %.1f; the level may be off by %.2f mph before it is past four, %.2f past six, %.2f past eight' % (name, e1[NR], h, 1 / h, .5 / h, 4 * h, 6 * h, 8 * h))
e1, _ = err_P(b, b.Y, None); h = np.hypot(e1[ID], np.sqrt(b.svar[ID]) / 2); print('  P (no shift out): D rows past two if all 1.0 mph high: %d of 36, past four %d; if 0.5 high: %d, %d' % ((1 / h > 2).sum(), (1 / h > 4).sum(), (.5 / h > 2).sum(), (.5 / h > 4).sum()))
e1, _ = err_plan(b, b.Y, None); h = np.hypot(e1[ID], np.sqrt(b.svar[ID]) / 2); print('  the plan\'s row-by-row errors: D rows past two if all 1.0 mph high: %d of 36, past four %d; if 0.5 high: %d, %d' % ((1 / h > 2).sum(), (1 / h > 4).sum(), (.5 / h > 2).sum(), (.5 / h > 4).sum()))


def err_Praw(lay, Yv, mo):   # pooled years' SD with the sampling left in
    e1 = np.maximum(lay.sJ, np.sqrt(lay.pool(Yv.var(-2, ddof=1)) / 3)); e2 = np.maximum(np.sqrt(lay.svar) / 2, np.sqrt(lay.pool(mo.var(-2, ddof=1)) / 4)) if mo is not None else None; return e1, e2


def err_Pfam(lay, Yv, mo):   # sampling taken out, cut at 0 for the family and not row by row
    e1 = np.maximum(lay.sJ, np.sqrt(np.maximum(0, lay.pool(Yv.var(-2, ddof=1) - lay.svar)) / 3)); e2 = np.maximum(np.sqrt(lay.svar) / 2, np.sqrt(np.maximum(0, lay.pool(mo.var(-2, ddof=1) - lay.svar)) / 4)) if mo is not None else None; return e1, e2


print('\nOTHER READINGS OF P (unscored; packet\'s world, then drift untied): does any reach 9 in 10?')
for wn, kw in (('packet\'s world', {}), ('drift untied', dict(ties='none'))):
    J, Yv, mo = world(np.random.default_rng(88757), T, **kw)
    for en, ef in (('P as written', err_P), ('pooled years\' SD, sampling left in', err_Praw), ('sampling out, cut at 0 by family', err_Pfam)):
        for lay, ln in ((b, 'rows as planned'), (LV, 'shift out')):
            z = zmodel(lay, ef, J, Yv, mo); n, x = tally(lay, z); K0, Kn, K, j = find_k(lay, n, x, 4)
            print('  %s | %s, %s: rows past two of 100 %.1f | k %s | all six %.1f | after %d raises: %.1f | cap alone by group %s all %.1f' % (wn, en, ln, 100 * (np.abs(z) > 2).mean(), dict(zip(GS, K0)), 100 * passes(n, x, Kn, 4).all(1).mean(), j, 100 * passes(n, x, K, 4).all(1).mean(), pc((x <= 4).mean(0)), 100 * (x <= 4).all(1).mean()))
i = np.arange(107, 111)
print('\nE hard balls a game: years\' SD %s ; as a share of the level, of 100: %s (absolute largest/smallest %.1f, relative %.1f)' % (' '.join('%.3f' % v for v in SD3[i]), ' '.join('%.1f' % v for v in 100 * SD3[i] / PV['all'][i]), SD3[i].max() / SD3[i].min(), (SD3[i] / PV['all'][i]).max() / (SD3[i] / PV['all'][i]).min()))
i = IC
print('C foul speeds: years\' SD by launch class (rows) and 25th, 50th, 75th, 90th (columns):'); [print('   ', ' '.join('%.3f' % v for v in SD3[i][4 * r:4 * r + 4])) for r in range(4)]
print('   judged sampling SD the same way:'); [print('   ', ' '.join('%.3f' % v for v in b.sJ[i][4 * r:4 * r + 4])) for r in range(4)]
# simulation noise of a pass rate
print('\none standard error of a pass rate of 90 at T = %d: %.2f of 100; of 70: %.2f' % (T, 100 * np.sqrt(.9 * .1 / T), 100 * np.sqrt(.7 * .3 / T)))
