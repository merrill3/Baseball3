# Printed, not judged: do the moved spreads stretch hitters apart? Per season, hitters of 200 batters or more: the spread of misses a swing and of strikeouts, chance taken out; and what a standard deviation of Contact and of Barrel is worth (wOBA x 1,000).   SCR=.. python3 hitters9.py PIT_DIR SEEDS ARM [ARM ..]
#   Contact: minus the hitter's own factor on place (probe9.py's m, the smaller the better); Barrel: minus bat.square (.q9). An arm played before the .q9 was kept prints no Barrel.
from lib9 import *
WV = np.array([0, .7, .7, 0, .9, 1.25, 1.6, 2., 0, .9, 0]); dr, sd = sys.argv[1:3]; lo, hi = map(int, sd.split('-'))
def one(arm, s):
    x = np.fromfile(f'{dr}/{arm}-{s}.rec', RT); f = x['f']; b = x['bid'].astype(int); n = b.max() + 1; pa, sw, wh = (f & 8) > 0, (f & 1) > 0, (f & 2) > 0; h = x['gm'] % 2; N = np.bincount(b, pa, n); ok = N >= 200; o = []
    for base, y in ((sw, wh), (pa, x['evt'] == 3)): r = [np.bincount(b, base & y & (h == q), n)[ok] / np.maximum(1, np.bincount(b, base & (h == q), n)[ok]) for q in (0, 1)]; o.append(100 * max(0, np.cov(*r)[0, 1]) ** .5)
    w = np.fromfile(f'{dr}/{arm}-{s}.s9', '<f4').reshape(-1, 18)[:, 6]; g = f'{dr}/{arm}-{s}.q9'; sb = b[sw]; k = np.maximum(1, np.bincount(sb, minlength=n)); y = np.bincount(b[pa], 1000 * WV[np.minimum(x['evt'][pa], 10)], n) / np.maximum(N, 1)
    for v in (w, np.fromfile(g, '<f4') if os.path.exists(g) else None):
        if v is None: o.append(np.nan); continue
        r = -np.bincount(sb, v, n) / k; m = ok & (k > 50); c = N[m]; z = r[m] - np.average(r[m], weights=c); z /= np.sqrt(np.average(z ** 2, weights=c)); o.append((c * z * y[m]).sum() / (c * z * z).sum())
    return o
print('%-8s %s' % ('', '  '.join('%-22s' % k for k in ('spread of misses', 'spread of strikeouts', 'worth of Contact', 'worth of Barrel'))))
for a in sys.argv[3:]: R = np.array([one(a, s) for s in range(lo, hi + 1)]); print('%-8s %s' % (a, '  '.join('%6.2f (se %.2f)       ' % (m, e) for m, e in zip(R.mean(0), R.std(0, ddof=1) / len(R) ** .5))))
