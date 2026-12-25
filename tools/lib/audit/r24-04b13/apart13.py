# Each launch band's gap to MLB, in hits (and doubles) a 1,000 of ITS balls, taken apart: the balls (ours priced at MLB's own rate for a ball of that speed, launch and direction, less MLB's rate) and the field (the rest). And the shares' part of the whole.
#   SCR=.. python3 apart13.py FILE.bip,FILE.bip      direction: toward the batter's pull side, six cuts; speed 5 mph; launch 5 degrees
from lib13 import *
M = mlb('mlb'); U = pd.concat([bip(x) for x in sys.argv[1].split(',')]); PB = [-90, -25, -10, 5, 20, 32, 90]; LA = list(range(-40, 65, 5))
def cell(d, dr=True): return (np.clip((d.ev - 40) // 5, 0, 14).astype(int) * 23 + np.digitize(d.la, LA)).values * 6 + (cuts(d.pull, PB) if dr else 0)
def price(y, dr):                                                       # MLB's mean by cell, thin cells drawn to the cell without direction, then to its launch
    c0, c = cell(M, False), cell(M); n = 15 * 23 * 6; la = np.digitize(M.la, LA); m2 = np.bincount(la, y, 23) / np.maximum(1, np.bincount(la, minlength=23)); N0 = np.bincount(c0, minlength=n); b0 = (np.bincount(c0, y, n) + 20 * m2[np.arange(n) // 6 % 23]) / (N0 + 20)
    if not dr: return b0
    N = np.bincount(c, minlength=n); return (np.bincount(c, y, n) + 20 * b0[np.arange(n) // 6 * 6]) / (N + 20)
for nm, f in (('hits', lambda k: (k >= 1) & (k <= 4)), ('doubles', lambda k: k == 2), ('hits, homers out', lambda k: (k >= 1) & (k <= 3))):
    ym, yu = f(M.k.values) * 1., f(U.k.values) * 1.; p1, p0 = price(ym, True), price(ym, False); a1, a0 = p1[cell(U)], p0[cell(U, False)]; print('\n%s in 1,000 of the band' % nm); print('%-12s %6s %6s | %6s %6s %6s | %6s %6s %6s' % ('', 'share', 'MLB', 'MLB', 'ours', 'gap', 'speed', 'direct', 'field'))
    for B, lab in ((CL, CN), (LB, ['%d to %d' % x for x in zip(LB, LB[1:])])):
        m, u = cuts(M.la, B), cuts(U.la, B)
        for i, l in enumerate(lab): a, b = m == i, u == i; g = ym[a].mean(); print('%-12s %6.2f %6.2f | %6.0f %6.0f %+6.0f | %+6.0f %+6.0f %+6.0f' % (l, 100 * b.mean(), 100 * a.mean(), 1000 * g, 1000 * yu[b].mean(), 1000 * (yu[b].mean() - g), 1000 * (a0[b].mean() - g), 1000 * (a1[b] - a0[b]).mean(), 1000 * (yu[b] - a1[b]).mean()))
    print('all: MLB %.1f ours %.1f; the balls %+.1f (without direction %+.1f), the field %+.1f' % (1000 * ym.mean(), 1000 * yu.mean(), 1000 * (a1.mean() - ym.mean()), 1000 * (a0.mean() - ym.mean()), 1000 * (yu - a1).mean()))
print('\ntoward the pull side, share of the kind %: past 25 the other way, to -10, to 5, to 20, to 32, past'); 
for i, l in enumerate(CN):
    for n, d in (('MLB', M), ('ours', U)): z = cuts(d.la, CL) == i; print('%-10s %-5s' % (l, n), np.round(100 * np.bincount(cuts(d.pull[z], PB), minlength=6) / z.sum(), 1), 'exit speed sd %.1f, 10 %% %.0f, 50 %% %.0f, 90 %% %.0f' % (d.ev[z].std(), *np.percentile(d.ev[z], (10, 50, 90))))
print('\nMLB by runners on, doubles and hits in 1,000: ');  e = M.on_1b.isna() & M.on_2b.isna() & M.on_3b.isna()
for n, d, e in (('MLB', M, e), ('ours', U, U.on == 0)):
    for i, l in enumerate(CN): z = cuts(d.la, CL) == i; print('%-5s %-10s empty: 2B %3.0f 3B %3.0f hits %3.0f | runners on: 2B %3.0f 3B %3.0f hits %3.0f' % (n, l, *[1000 * f(d.k[z & q]).mean() for q in (e, ~e) for f in (lambda k: k == 2, lambda k: k == 3, lambda k: (k > 0) & (k < 5))]))
