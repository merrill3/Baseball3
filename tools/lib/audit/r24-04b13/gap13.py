# The flies' gap (25 to 50 degrees) in hits in 1,000 flies, split by speed and launch into how many there are (share) and how often they fall in or leave (rate).   SCR=.. python3 gap13.py 'BIP-GLOB'
from lib13 import *; import glob; M = mlb('mlball'); X = pd.concat([bip(f) for f in sorted(glob.glob(sys.argv[1]))]); f = lambda d: d[(d.la >= 25) & (d.la <= 50)]; M, X = f(M), f(X); hit = lambda d, k: np.isin(d.k.values, k) * 1000.
print('%-24s share %% (MLB)     falls in (MLB)   homers (MLB)     | of the gap: by share, falling in, homers' % ''); T = np.zeros(3); m0 = hit(M, (1, 2, 3, 4)).mean()
for u, v in ((0, 60), (60, 75), (75, 90), (90, 100), (100, 105), (105, 130)):
    for a, b in ((25, 35), (35, 51)):
        z = lambda d: ((d.ev >= u) & (d.ev < v) & (d.la >= a) & (d.la < b)).values; A, B = z(M), z(X); sm, so = A.mean(), B.mean(); hm, ho, rm, ro = hit(M, (1, 2, 3))[A].mean(), hit(X, (1, 2, 3))[B].mean(), hit(M, 4)[A].mean(), hit(X, 4)[B].mean()
        p = np.array([(so - sm) * ((hm + rm + ho + ro) / 2 - m0), (ho - hm) * (so + sm) / 2, (ro - rm) * (so + sm) / 2]); T += p; print('%3d-%3d mph, %d-%d deg    %5.1f (%4.1f)   %6.0f (%4.0f)   %6.0f (%4.0f)      | %+6.1f %+6.1f %+6.1f' % (u, v, a, min(b, 50), 100 * so, 100 * sm, ho, hm, ro, rm, *p))
print('all: ours %.1f, MLB %.1f; by share %+.1f, falling in %+.1f, homers %+.1f' % (hit(X, (1, 2, 3, 4)).mean(), m0, *T))
