# C: counts and swing length (c), missing exit speeds (d), own-mean choices on the binned curve (f), depth-residual speed, C4, fair/foul decomposition
import sys; sys.path.insert(0, "/tmp/claude-0/s/436410762147/scratchpad/v750/pay/"); from lib import *; from b1 import *
m0, o0 = mlb(), ours(); m = setup(prep(m0)); o = setup(prep(o0)); T = np.bincount(m.cell, minlength=144).astype(float); T /= T.sum()
def rw(q, y, f=None):  # reweighted mean of y by step; f: rows kept
    q = q if f is None else q[f]; out = np.full(NB, np.nan)
    for j in range(NB):
        g = q[q.bin == j]
        if not len(g): continue
        n = np.bincount(g.cell, minlength=144); w = (T / np.maximum(n, 1))[g.cell.values]; v = g[y].values.astype(float); k = ~np.isnan(v); out[j] = np.sum(w[k] * v[k]) / w[k].sum()
    return out
P = lambda a, f='%.1f': ' '.join(f % x for x in a)
print('steps: -8..-7 up to +7..+8 (16)')
print('== decomposition, all launches: foul of 100, fair mean, foul mean')
for t, q in (('MLB', m), ('ours', o)):
    q['foul'] = 100. * ~q.fair; print(t, 'foul of 100:', P(rw(q, 'foul'))); print(t, 'fair mean  :', P(rw(q, 'ev', q.fair))); print(t, 'foul mean  :', P(rw(q, 'ev', ~q.fair)))
o['glp'] = 100. * o.gl; print('ours glanced of 100:', P(rw(o, 'glp'))); print('ours foul mean as written:', P(rw(o, 'evw', ~o.fair))); print('ours line fouls mean:', P(rw(o, 'ev', ~o.fair & ~o.gl))); print('ours glanced mean paid:', P(rw(o, 'ev', o.gl)))
print('== (c) MLB: two strikes and swing length by step')
m['two'] = 100. * (m.st == 2); m['sld'] = m.sl - m.groupby('unit').sl.transform('mean'); m['short'] = m.sld < -.5
print('two strikes of 100, fair:', P(rw(m, 'two', m.fair))); print('two strikes of 100, foul:', P(rw(m, 'two', ~m.fair)))
print('swing length less own mean, ft, fair:', P(rw(m, 'sld', m.fair), '%+.2f')); print('swing length less own mean, ft, foul:', P(rw(m, 'sld', ~m.fair), '%+.2f'))
print('SD of swing length inside units %.2f ft; correlation with d %.2f; with depth %.2f' % (m.sld.std(), np.corrcoef(m.sld, m.d)[0, 1], np.corrcoef(m.sld, m.dep)[0, 1]))
for t, f in (('under two strikes', m.st < 2), ('two strikes', m.st == 2), ('short swings (0.5 ft under own mean)', m.short), ('not short', ~m.short)):
    print('foul mean ev, %s:' % t, P(rw(m, 'ev', ~m.fair & f))); print('   foul of 100:', P(rw(m[f].assign(foul=100. * ~m.fair[f]), 'foul'))); print('   all touched mean ev:', P(rw(m, 'ev', f)))
m['pop'] = 100. * (m.la >= 40); m['dn'] = 100. * (m.la < 0); print('MLB fouls launched 40 up of 100:', P(rw(m, 'pop', ~m.fair))); print('MLB fouls launched under 0 of 100:', P(rw(m, 'dn', ~m.fair)))
o['pop'] = 100. * (o.la >= 40); o['dn'] = 100. * (o.la < 0); print('ours fouls launched 40 up of 100:', P(rw(o, 'pop', ~o.fair))); print('ours fouls launched under 0 of 100:', P(rw(o, 'dn', ~o.fair)))
x = m[~m.fair]; print('MLB fouls exit speed: mean %.1f SD %.1f, 5th 25th 50th 75th 95th %s | share of exact most common value %.2f of 100' % (x.ev.mean(), x.ev.std(), P(np.percentile(x.ev, [5, 25, 50, 75, 95])), 100 * x.ev.round(1).value_counts().iloc[0] / len(x)))
x = o[~o.fair]; print('ours fouls exit speed paid: mean %.1f SD %.1f, 5th 25th 50th 75th 95th %s' % (x.ev.mean(), x.ev.std(), P(np.percentile(x.ev, [5, 25, 50, 75, 95]))))
S2 = {}
for t, f in (('MLB under two strikes', m.st < 2), ('MLB two strikes', m.st == 2), ('MLB not short swings', ~m.short)):
    S, E, SL = run(m[f].reset_index(drop=True), 'ev', T, True, draws=60); a, e = SL[(2, 4)]; print('%-24s 50th %s | 90th %s | mean %s' % (t, *[' '.join('%+.2f(%.2f)' % (a[i, p], e[i, p]) for p in range(3)) for i in (2, 4, 0)]))
print('== (d) missing exit speeds, MLB (bat speed present)')
ma = setup(prep(m0, need_ev=False)); ma['miss'] = 100. * ma.ev.isna()
print('missing of 100, fair:', P(rw(ma, 'miss', ma.fair))); print('missing of 100, foul:', P(rw(ma, 'miss', ~ma.fair))); print('missing of 100, all :', P(rw(ma, 'miss')))
print('n with d from all swings incl. missing %d (exit speed missing %d)' % (len(ma), ma.ev.isna().sum()))
lo = np.nanpercentile(ma.ev[~ma.fair], 5); ma['ev0'] = ma.ev.fillna(0); ma['evs'] = ma.ev.fillna(lo)
S, E, SL = run(ma, 'ev0', T, True, draws=60); print('missing at the bottom: 25th %s\n   50th %s\n   75th %s\n   90th %s' % tuple(P(S[:, i]) for i in (1, 2, 3, 4)))
for k in ((2, 4), (0, 4)): a, e = SL[k]; print('  knots', k, ' ; '.join('%s: ' % n + ' '.join('%+.2f(%.2f)' % (a[i, p], e[i, p]) for p in range(3)) for i, n in ((1, '25th'), (2, '50th'), (3, '75th'), (4, '90th'), (5, '95th'))))
S, E, SL = run(ma, 'evs', T, True, draws=60); a, e = SL[(2, 4)]; print('missing as soft (%.0f mph): mean by step %s | three pieces %s' % (lo, P(S[:, 0]), ' '.join('%+.2f(%.2f)' % (a[0, p], e[0, p]) for p in range(3))))
air = lambda q: q[q.la.between(10, 25) | q.ev.isna()].reset_index(drop=True)
print('== (f) own mean choices, MLB all touched: 90th and 50th and mean pieces (knots 2,4 then 0,4)')
for nm, kw in (('all touched mean', {}), ('median', dict(meanmode='median')), ('fastest 90 of 100', dict(meanmode='top90')), ('fair only', dict(base=lambda q: q.fair)), ('under two strikes', dict(base=lambda q: q.st < 2)), ('no 50 floor', dict(floor=0)), ('100 balls a unit', dict(minn=100))):
    x = setup(prep(m0, **kw)); S, E, SL = run(x, 'ev', T, True, draws=40)
    for k in ((2, 4), (0, 4)): a, e = SL[k]; print('%-20s %s 90th %s | 50th %s | mean %s' % (nm, k, *[' '.join('%+.2f(%.2f)' % (a[i, p], e[i, p]) for p in range(3)) for i in (4, 2, 0)]))
print('== bat speed over own mean AND over the usual at that depth (1-inch means): pieces at 90th, 50th, mean')
for t, q, ml in (('MLB', m, True), ('ours', o, False)):
    k = np.clip(np.round(q.dep).astype(int), 10, 50); g = q.groupby(k).d.mean(); q2 = q.copy(); q2['d2'] = q.d - g.reindex(k).values; q2 = setup(q2, 'd2'); S, E, SL = run(q2, 'ev', T, ml, 'd2', draws=60)
    print(t, 'SD of d2 %.2f | 90th by step' % q2.d2.std(), P(S[:, 4]))
    for kk in ((2, 4), (0, 4)): a, e = SL[kk]; print('   knots', kk, '90th %s | 50th %s | mean %s' % tuple(' '.join('%+.2f(%.2f)' % (a[i, p], e[i, p]) for p in range(3)) for i in (4, 2, 0)))
print('== C4: depth of fast swings (bands 5 and 6 = past 32.9 in.)')
M1, O1 = prep(m0), prep(o0); r = np.random.default_rng(3)
for nm, A in (('10 to 25', lambda q: q[q.la.between(10, 25)]), ('all', lambda q: q)):
    for c in (2, 4):
        x = A(M1); x = x[x.d > c]; v = 100. * (x.b >= 4).values; w = x.who.values; nb = w.max() + 1; s1, s0 = np.bincount(w, v, nb), np.bincount(w, minlength=nb).astype(float); D = []
        for _ in range(300): cc = np.bincount(r.integers(0, nb, nb), minlength=nb); D.append((cc * s1).sum() / (cc * s0).sum())
        y = A(O1); y = y[y.d > c]; g = (100. * (y.b >= 4)).groupby(y.y).mean()
        print('%-9s past %+d: MLB %.1f (%.1f) mean depth %.1f, 25th 50th 75th 90th %s | ours %.1f (%.1f) mean depth %.1f, %s' % (nm, c, v.mean(), np.std(D), x.dep.mean(), P(np.percentile(x.dep, [25, 50, 75, 90])), 100. * (y.b >= 4).mean(), g.std(ddof=1) / 2, y.dep.mean(), P(np.percentile(y.dep, [25, 50, 75, 90]))))
print('depth mean by step (all touched, not reweighted): MLB', P([M1.dep[(M1.d > a) & (M1.d <= a + 1)].mean() for a in range(-8, 8)])); print('   ours', P([O1.dep[(O1.d > a) & (O1.d <= a + 1)].mean() for a in range(-8, 8)]))
print('depth SD by step: MLB', P([M1.dep[(M1.d > a) & (M1.d <= a + 1)].std() for a in range(-8, 8, 2)]), '| ours', P([O1.dep[(O1.d > a) & (O1.d <= a + 1)].std() for a in range(-8, 8, 2)]))
