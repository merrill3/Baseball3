# Why homers rose more than rehearsed: v2's and w1's balls through ONE table of homers by exit speed, launch and pull; what the balls say, and what is left to chance.   SCR=.. PIT=.. python3 homers22.py ARM ARM
import sys; from lib13 import *; from scipy.ndimage import gaussian_filter as gf; A = sys.argv[1:] if len(sys.argv) > 2 else ['v2', 'w1']; D = {a: [bip(f'{S}/pit/{a}-{s}.bip') for s in (104, 105, 106)] for a in A}; al = pd.concat(D[A[0]] + D[A[1]]); print(al[['sp', 'pull', 'L']].describe().loc[['mean', 'std', 'min', 'max']].round(1).to_string())
E_, L_, P_ = np.r_[0, np.arange(80, 122, 2), 200], np.r_[-91, np.arange(10, 56, 3), 91], np.r_[-400, -30, -15, 0, 15, 30, 400]
h = lambda d, w=None: np.histogramdd(np.column_stack([d.ev, d.la, d.pull]), [E_, L_, P_], weights=w)[0]
N, K = h(al), h(al, (al.k == 4) * 1.); T3 = gf(K, (.6, .6, 0)) / np.maximum(gf(N, (.6, .6, 0)), 1e-9); n2, k2 = N.sum(2), K.sum(2); T2 = gf(k2, .6) / np.maximum(gf(n2, .6), 1e-9)
for a in A:
    for s, d in zip((104, 105, 106), D[a]): H3 = h(d); print('%s %d: balls %d; homers a team-game: played %.3f; by speed and launch %.3f; and pull %.3f' % (a, s, len(d), (d.k == 4).sum() / 4860, (H3.sum(2) * T2).sum() / 4860, (H3 * T3).sum() / 4860))
