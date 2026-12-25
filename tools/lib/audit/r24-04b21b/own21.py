# How far apart hitters are in misses high less low (4b14's gate B, 8 to 11 points; MLB 9.4 to 9.8), read on recorded games.   PIT=.. python3 own21.py ARM SEED,SEED ..
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path[:0] = [H + '/../r24-04b19']; from lib19 import *
for i in range(0, len(a), 2):
    o = []
    for s in a[i + 1].split(','):
        d = ours(a[i], [int(s)]); h = ((d.z - 1.6) / 1.9).values; w = d.whiff.values.astype(float) if 'whiff' in d else d.wh.values.astype(float); k = (h >= .5); g = pd.DataFrame(dict(id=d.id.values, k=k, w=w)).groupby(['id', 'k']).w.agg(['mean', 'size']).unstack(); g = g[(g['size'].min(axis=1) >= 150)]; p, n = g['mean'], g['size']
        x = 100 * (p[True] - p[False]); v = 1e4 * sum(p[c] * (1 - p[c]) / n[c] for c in (True, False)); o.append(np.sqrt(x.var() - v.mean()))
    print(a[i], 'high less low, hitters apart, chance out: ' + ' '.join('%.2f' % x for x in o) + '  mean %.2f' % np.mean(o))
