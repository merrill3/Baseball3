# MLB's numbers for step 4b8 that no stored file has: strikeouts looking and swinging as shares of batters without bunts and intentional walks, 2021 to 2026, and how far apart hitters are (chase, strikeouts; chance taken out by halves).
#   python3 -I mlb8.py AUDIT_DIR SITE_PACKAGES MLB.npz
import sys, json; A = sys.argv[1]; sys.path[:0] = [A + '/r24-04b5/reader', A + '/r24-04b8']; sys.path.append(sys.argv[2]); from lib import *; from spread import spread
z = np.load(sys.argv[3]); O = {}
for y in range(2021, 2027):
    m = z['y'] == y; k = z['gm'][m].astype('i8') * 1000 + z['ab'][m]; bt = np.unique(k[z['bunt'][m]]); e = (z['evt'][m] > 0) & ~z['trunc'][m] & ~z['ibb'][m] & ~np.isin(k, bt); K = e & (z['evt'][m] == 3); L = K & (z['o'][m] == 2); d = mlb(sys.argv[3], [y]); d['pa'] = d['pa'] & ~d['ibb'] & ~d['trunc']
    O[y] = dict(batters=int(e.sum()), looking=round(100 * L.sum() / e.sum(), 3), swinging=round(100 * (K & ~L).sum() / e.sum(), 3), together=round(100 * K.sum() / e.sum(), 3), **spread(d)); print(y, O[y])
f = lambda k, ys: round(sum(O[y][k] for y in ys) / len(ys), 3); O['2024-25'] = {k: f(k, (2024, 2025)) for k in O[2024]}; print('2024-25', O['2024-25']); json.dump(O, open(A + '/r24-04b8/mlb8.json', 'w'), indent=1)
