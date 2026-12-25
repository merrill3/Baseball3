# MLB's pop-ups and high flies kept in the park (40 degrees and up): hits by where they land and by how many of our fielders could stand under them with time to spare.   SCR=.. python3 pop13.py TOSS.bip[,..]   (toss of today's field, for hang and landing)
from lib13 import *
M = pd.read_pickle(S + '/mlb.pkl'); d = pd.concat([toss(x) for x in sys.argv[1].split(',')]); m = M.iloc[d.i]; d['mk'] = m.events.map(EV).fillna(0).astype(int).values; d['ds'] = m.hit_distance_sc.values; d = d[(d.la >= 40) & (d.mk != 4) & (d.k != 4) & d.ds.notna()]
P = dict(P=(0, 56), C=(0, -3), B1=(104, 33), B2=(148, 14), SS=(148, -13), B3=(104, -32), LF=(297, -31), CF=(340, 0), RF=(297, 31)); a = np.radians(d.sp.values); x, y = d.ds * np.sin(a), d.ds * np.cos(a); s = np.where(d.L > 0, 1, -1); T = []
for k, (r, w) in P.items(): w = np.radians(w + (0 if k in 'PC' else (-2 if k in ('LF', 'CF', 'RF') else 3) * s)); px, py = (r, w) if k in 'PC' else (r * np.sin(w), r * np.cos(w)); T.append(d.hang - .4 - np.maximum(0, np.hypot(x - px, y - py) - 4.4) / 25.2 - .63)
T = np.sort(np.array(T), 0)[::-1]; h = d.mk.between(1, 3).values
print('MLB hits in 1,000 by launch and landing feet'); LD = [0, 60, 120, 150, 180, 210, 240, 270, 300, 340, 400]
for lo, hi in ((40, 50), (50, 60), (60, 91)): z = ((d.la >= lo) & (d.la < hi)).values; c = cuts(d.ds.values, LD); print('%d-%d ' % (lo, hi), ' '.join('%4d-%d: %3.0f (%4d)' % (LD[i], LD[i + 1], 1000 * h[z & (c == i)].mean() if (z & (c == i)).any() else 0, (z & (c == i)).sum()) for i in range(10)))
print('\n50 and up: hits in 1,000 by the best fielder\'s time to spare (rows) and the second best\'s (columns), s'); z = (d.la >= 50).values; q = [-9, 0, .5, 1, 1.5, 2, 3, 9]
for i in range(7): print('%4.1f+ ' % q[i], ' '.join('%5.0f (%5d)' % ((1000 * h[w].mean() if w.sum() > 20 else np.nan), w.sum()) for j in range(7) for w in [z & (T[0] >= q[i]) & (T[0] < q[i + 1]) & (T[1] >= q[j]) & (T[1] < q[j + 1])]))
