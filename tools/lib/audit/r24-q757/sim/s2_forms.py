# Part 2: the architect's four forms, each with errors worked out afresh in every trial as the form itself would.
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from vlib import *
T = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
LV = Layout(True)
FORMS = [('P', BASE, err_P, 4, True), ('P+', LV, err_P, 4, True), ('none past six, shift out', LV, err_plan, 6, False), ('none past eight, shift out', LV, err_plan, 8, False),
         ('(for reference) the plan: row-by-row errors, none past four', BASE, err_plan, 4, False)]
WRONG = [('3/4 slope (A, B, D)', slope_shift(.75)), ('D 1.0 mph high', level_shift(1.0)), ('D 0.5 mph high', level_shift(.5)), ('1/2 slope', slope_shift(.5))]
OUT = {}


def ours():   # today's game as the packet printed it: value and error, as recorded
    v, e = [], []
    for ln in open('/home/user/Baseball3/tools/lib/audit/r24-07b2g13/out/ours.txt').read().splitlines()[1:]:
        f = ln.split('|'); a = f[3].split(); v.append(float(a[0])); e.append(float(a[1]))
    return np.array(v), np.array(e)


def today(lay, errf, cap):
    v, e = ours(); assert len(v) == NR
    e1, _ = errf(lay, lay.Y, None); vt = lay.t(v); res = []
    for tied in (True, False):   # the level rows' own error is not printed: bounds = rows fully tied (mean of errors) or untied (root of the sum of squares over n)
        et = np.empty(lay.n); et[:NR] = e
        if lay.n > NR:
            for r, i in ((NR, ID), (NR + 1, IC)):
                et[r] = e[i].mean() if tied else np.sqrt((e[i] ** 2).sum()) / len(i)
        h = np.hypot(et, e1); d1, d2 = vt - lay.J1, vt - lay.J2
        z = np.where((d1 * d2 <= 0) & (np.abs(d1 - d2) > 1e-9), 0, np.where(np.abs(d1) < np.abs(d2), d1, d2)) / h
        a = np.abs(z); res.append(' '.join('%s %d, %d (largest %.0f);' % (g, (a[i] > 2).sum(), (a[i] > 4).sum(), a[i].max()) for g, i in zip(GS, lay.gi)))
        if lay.n == NR:
            break
    return res


def run(name, lay, errf, cap, pooled, seed, kw, full, Kfix=None):
    rng = np.random.default_rng(seed); J, Yv, mo = world(rng, T, **kw)
    z = zmodel(lay, errf, J, Yv, mo); n, x = tally(lay, z); K0, Kn, K, j = find_k(lay, n, x, cap); al = lambda n, x, K: 100 * passes(n, x, K, cap).all(-1).mean()
    r = dict(K0=K0, K=K, past2=100 * (np.abs(z) > 2).mean(), all0=al(n, x, Kn), all=al(n, x, K), raises=j)
    print('   (a) rows past two of 100: %.1f (past four %.2f) | k a group %s pass %s | all six at once %.1f | after %d raises k %s pass %s | all six at once %.1f | the cap alone: %s all %.1f'
          % (r['past2'], 100 * (np.abs(z) > 4).mean(), dict(zip(GS, K0)), pc(passes(n, x, Kn, cap).mean(0)), r['all0'], j, dict(zip(GS, K)), pc(passes(n, x, K, cap).mean(0)), r['all'], pc((x <= cap).mean(0)), 100 * (x <= cap).all(1).mean()))
    if Kfix is not None:
        print('       with the first world\'s k %s: pass %s | all six at once %.1f' % (Kfix, pc(passes(n, x, Kfix, cap).mean(0)), al(n, x, Kfix))); r['allfix'] = al(n, x, Kfix)
    KK = K if Kfix is None else Kfix
    zy = zyear(lay, pooled, lay.t(Yv)); ny, xy = tally(lay, zy); r['made'] = al(ny, xy, KK)
    print('   (b) a made year against the other two, with k %s: by group %s | all six at once %.1f (with the unraised k %.1f)' % (KK, pc(passes(ny, xy, KK, cap).mean((0, 1))), r['made'], al(ny, xy, Kn)))
    for wn, h in WRONG:
        zw = zmodel(lay, errf, J, Yv, mo, h); nw, xw = tally(lay, zw); f = 1 - passes(nw, xw, KK, cap); r[wn] = 100 * f.any(1).mean()
        print('   (c) %-20s FAILS, of 100, with k %s: by group %s | any group %.1f | with the unraised k: by group %s any %.1f | rows past two, mean %s' % (wn, KK, pc(f.mean(0)), r[wn], pc(1 - passes(nw, xw, Kn, cap).mean(0)), 100 * (1 - passes(nw, xw, Kn, cap)).any(1).mean(), ' '.join('%.1f' % v for v in nw.mean(0))))
    if full:
        print('       rows past two of 100 in a right model, by family:', ' | '.join('%s %.1f' % (fn, 100 * (np.abs(z[:, i]) > 2).mean()) for fn, i in lay.fam))
    return r, z


for name, lay, errf, cap, pooled in FORMS:
    print('\n==== FORM:', name, '| rows a group', dict(zip(GS, lay.size)), '| none past', cap); rr = []
    for seed in (11757, 22757):
        print('  packet\'s world, seed', seed); r, z = run(name, lay, errf, cap, pooled, seed, {}, seed == 11757); rr.append(r)
    K = rr[0]['K']; Kn = [lay.size[i] if k is None else k for i, k in enumerate(rr[0]['K0'])]
    zy = zyear(lay, pooled, lay.Y); ny, xy = tally(lay, zy)
    print('  (b) MLB\'s REAL years against the other two, k', K)
    for a in range(3):
        fl = [i for i in range(6) if ny[a, i] > K[i] or xy[a, i] > cap]
        print('     ', YK[a], 'fails:', ' '.join('%s (%d past two, largest %.1f)' % (GS[i], ny[a, i], xy[a, i]) for i in fl) or 'none', '| all groups: ', ' '.join('%s %d, %.1f;' % (GS[i], ny[a, i], xy[a, i]) for i in range(6)),
              '| with the unraised k fails:', ''.join(GS[i] for i in range(6) if ny[a, i] > Kn[i] or xy[a, i] > cap) or 'none')
    td = today(lay, errf, cap)
    print('  (d) today\'s game, a read: rows past two, past four (largest) by group:', td[0], ('' if len(td) == 1 else '| level rows\' error taken untied: ' + td[1]))
    OUT[name] = dict(seeds=rr, real={YK[a]: [GS[i] for i in range(6) if ny[a, i] > K[i] or xy[a, i] > cap] for a in range(3)})
    print('  OTHER WORLDS (one seed each; k found afresh, and the first world\'s k beside)')
    for wn, kw in (('JUDGED tied to the years\' draws, seasons random years', dict(jtied=True, seasons='random')), ('drift untied between rows', dict(ties='none')), ('drift half common to the family', dict(ties='family')),
                   ('drift pooled size, packet\'s ties', dict(tau=TAUP)), ('drift pooled size, untied', dict(tau=TAUP, ties='none')), ('drift pooled size, half common to the family', dict(tau=TAUP, ties='family'))):
        print('  world:', wn); r, _ = run(name, lay, errf, cap, pooled, 33757, kw, wn.startswith('drift pooled size, untied'), Kfix=K); OUT[name][wn] = r
json.dump(OUT, open(os.path.dirname(os.path.abspath(__file__)) + '/o2_forms.json', 'w'), indent=1, default=lambda o: o.tolist() if hasattr(o, 'tolist') else float(o))
