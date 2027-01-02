# (1) The shift-out forms in a world built the packet's way: drift and ties worked out in the form's OWN rows (after757.py does this), not carried through from the 129 rows.
# (2) Unscored read: an error that adds sampling and pooled drift together (not "the larger of").
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from vlib import *
T = 30000; LV = Layout(True)


def world_lay(lay, rng, T, ties='mix'):
    dev = {k: v @ lay.L.T for k, v in DEV.items()}; Y = lay.Y; c = Y - Y.mean(0); sd = Y.std(0, ddof=1)
    tau = np.sqrt(np.maximum(0, sd ** 2 - lay.svar)); unit = c / np.maximum(np.sqrt((c ** 2).sum(0)), 1e-12)
    pick = lambda k: dev[k][rng.integers(0, len(dev[k]), T)]
    dd = tau * (rng.standard_normal((T, 3, 3)) @ unit) if ties == 'mix' else tau * rng.standard_normal((T, 3, lay.n))
    Yv = np.stack([pick(k) for k in YK], 1) + dd; J = pick('judged') + .25 * dd[:, 0] + .25 * dd[:, 1] + .5 * dd[:, 2]
    mo = np.stack([pick(YK[j]) for j in (0, 1, 2, 0)], 1); return J, Yv, mo, tau


def zt(lay, errf, J, Yv, mo, shift=None):
    e1, e2 = errf(lay, Yv, mo); d = mo.mean(1) - J
    return (d if shift is None else d + lay.t(shift)) / np.hypot(e1, e2)


def report(lay, errf, cap, pooled, J, Yv, mo):
    z = zt(lay, errf, J, Yv, mo); n, x = tally(lay, z); K0, Kn, K, j = find_k(lay, n, x, cap); al = lambda n, x, K: 100 * passes(n, x, K, cap).all(-1).mean()
    print('   rows past two of 100: %.1f | k a group %s pass %s | all six %.1f | after %d raises %s pass %s | all six %.1f | cap alone all %.1f' % (100 * (np.abs(z) > 2).mean(), dict(zip(GS, K0)), pc(passes(n, x, Kn, cap).mean(0)), al(n, x, Kn), j, K, pc(passes(n, x, K, cap).mean(0)), al(n, x, K), 100 * (x <= cap).all(1).mean()))
    zy = zyear(lay, pooled, Yv); ny, xy = tally(lay, zy); print('   a made year, all six at once: %.1f (by group %s)' % (al(ny, xy, K), pc(passes(ny, xy, K, cap).mean((0, 1)))))
    for wn, h in (('3/4 slope', slope_shift(.75)), ('D 1.0 mph high', level_shift(1.0)), ('D 0.5 mph high', level_shift(.5))):
        nw, xw = tally(lay, zt(lay, errf, J, Yv, mo, h)); f = 1 - passes(nw, xw, K, cap); print('   %-15s FAILS: by group %s | any group %.1f' % (wn, pc(f.mean(0)), 100 * f.any(1).mean()))
    return K


print('THE SHIFT-OUT FORMS, world built in the form\'s own rows (the packet\'s way)')
_, _, _, tl = world_lay(LV, np.random.default_rng(1), 10)
mine = np.sqrt(((TAU[:, None] * UNIT.T) @ LV.L.T.T.T).T.__pow__(2).sum(0)) if False else np.sqrt((((TAU * UNIT) @ LV.L.T) ** 2).sum(0))
print(' drift SD of the judged rows, mine (carried through from the 129 rows) against the packet\'s way (worked out in the form\'s rows): D rows less shift, root mean square %.3f against %.3f | C foul speeds less shift %.3f against %.3f | D level %.3f against %.3f | C level %.3f against %.3f'
      % (np.sqrt((mine[ID] ** 2).mean()), np.sqrt((tl[ID] ** 2).mean()), np.sqrt((mine[IC] ** 2).mean()), np.sqrt((tl[IC] ** 2).mean()), mine[NR], tl[NR], mine[NR + 1], tl[NR + 1]))
print(' level rows: judged sampling SD D %.3f, C %.3f; years\' SD D %.3f, C %.3f' % (LV.sJ[NR], LV.sJ[NR + 1], LV.Y[:, NR].std(ddof=1), LV.Y[:, NR + 1].std(ddof=1)))
for name, errf, cap, pooled in (('P+', err_P, 4, True), ('none past six, shift out', err_plan, 6, False), ('none past eight, shift out', err_plan, 8, False)):
    for seed in (11757, 22757):
        print(' ', name, '| seed', seed); J, Yv, mo, _ = world_lay(LV, np.random.default_rng(seed), T); K = report(LV, errf, cap, pooled, J, Yv, mo)
    zy = zyear(LV, pooled, LV.Y); ny, xy = tally(LV, zy)
    print('   real years failing with k %s:' % K, '; '.join('%s: %s' % (YK[a], ' '.join('%s (%d, %.1f)' % (GS[i], ny[a, i], xy[a, i]) for i in range(6) if ny[a, i] > K[i] or xy[a, i] > cap) or 'none') for a in range(3)))


# ---- unscored read ----
def err_Q(lay, Yv, mo):   # sampling and the family's pooled drift TOGETHER; the drift cut at 0 for the family, not row by row; JUDGED carries .375 of a year's drift
    t2 = np.maximum(0, lay.pool(Yv.var(-2, ddof=1) - lay.svar)); e1 = np.sqrt(lay.sJ ** 2 + .375 * t2); e2 = None
    if mo is not None:
        m2 = np.maximum(0, lay.pool(mo.var(-2, ddof=1) - lay.svar)); e2 = np.sqrt(lay.svar / 4 + m2 / 4)
    return e1, e2


print('\nUNSCORED READ: errors added together (sampling and pooled drift), rule unchanged (k past two, none past four)')
for wn, kw in (('packet\'s world', {}), ('drift untied', dict(ties='none')), ('pooled drift, untied', dict(tau=TAUP, ties='none'))):
    for lay, ln in ((BASE, 'rows as planned'), (LV, 'shift out')):
        J, Yv, mo = world(np.random.default_rng(77757), T, **kw); z = zmodel(lay, err_Q, J, Yv, mo); n, x = tally(lay, z); K0, Kn, K, j = find_k(lay, n, x, 4)
        print('  %s, %s: rows past two of 100 %.1f | k %s | all six %.1f | after %d raises %s: %.1f | cap alone by group %s all %.1f' % (wn, ln, 100 * (np.abs(z) > 2).mean(), dict(zip(GS, K0)), 100 * passes(n, x, Kn, 4).all(1).mean(), j, K, 100 * passes(n, x, K, 4).all(1).mean(), pc((x <= 4).mean(0)), 100 * (x <= 4).all(1).mean()))
        if lay is BASE:
            print('      rows past two by family:', ' | '.join('%s %.1f' % (fn, 100 * (np.abs(z[:, i]) > 2).mean()) for fn, i in lay.fam))
            nw, xw = tally(lay, zmodel(lay, err_Q, J, Yv, mo, level_shift(1.0))); print('      D 1.0 mph high FAILS any group %.1f; 3/4 slope FAILS any group %.1f' % (100 * (1 - passes(nw, xw, K, 4)).any(1).mean(), 100 * (1 - passes(*tally(lay, zmodel(lay, err_Q, J, Yv, mo, slope_shift(.75))), K, 4)).any(1).mean()))
