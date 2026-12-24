# MLB's spread of walk rates between pitchers of 100 batters or more in a season, chance taken out as rule/count.js does (variance less the mean of p(1-p)/n).   python3 -I walkspread.py AUDIT_DIR MLB.npz
import sys; sys.path[:0] = [sys.argv[1] + '/r24-04b5/reader']; from lib import *
z = np.load(sys.argv[2])
for y in range(2021, 2027):
    e = (z['y'] == y) & (z['evt'] > 0) & ~z['trunc'] & ~z['ibb']; n = np.bincount(z['pid'][e]); w = np.bincount(z['pid'][e], z['evt'][e] == 1, len(n)); m = n >= 100; p = w[m] / n[m]; print(y, m.sum(), 'pitchers, plain sd %.2f, chance out %.2f' % (100 * p.std(), 100 * max(0, p.var() - (p * (1 - p) / n[m]).mean()) ** .5))
