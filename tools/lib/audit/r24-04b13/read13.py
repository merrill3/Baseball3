# Seasons read: hits by kind (homers in) beside MLB and the gates, season by season and together.   SCR=.. python3 read13.py ARM SEED,SEED,..
from lib13 import *; import json
M = mlb('mlball'); A, SD = sys.argv[1], [int(x) for x in sys.argv[2].split(',')]; c = lambda d: np.digitize(d.la, [10, 25, 50.0001]); hk = lambda d: np.isin(d.k.values, (1, 2, 3, 4))
GT = dict(grounders=(None, 285), liners=(633, 653), flies=(244, 264), popups=(None, None), choppers=(None, 170), babip=(.287, .295), doubles=(1.538, 1.618), triples=(.117, .157), homers=(1.10, 1.18), runs=(4.35, 4.55), errors=(None, None))
def one(d, j=None):
    g, h, k = c(d), hk(d), d.k.values; o = {n: 1000 * h[g == i].mean() for i, n in enumerate(('grounders', 'liners', 'flies', 'popups'))}; o['choppers'] = 1000 * h[d.la.values < -20].mean(); o['babip'] = (h & (k != 4)).sum() / (k != 4).sum()
    if j: l = j['line']; o.update(babip=l['babip'], doubles=l['league.doubles'], triples=l['league.triples'], homers=l['league.hr'], runs=l['league.runs'], errors=l['league.errors'], ks=l['league.k_pct'])
    return o
m = one(M); R = [one(bip(f'{S}/pit/{A}-{s}.bip'), json.load(open(f'{S}/pit/{A}-{s}.json'))) for s in SD]
for k in R[0]:
    v = np.array([r[k] for r in R]); f = '%8.4f' if abs(v.mean()) < 10 and k != 'popups' else '%8.1f'; lo, hi = GT.get(k, (None, None)); x = v.mean(); print('%-10s' % k, f % x, '+-' + f % (v.std(ddof=1) / len(v) ** .5), ' MLB', f % m[k] if k in m else ' ' * 8, ' gate', lo, hi, 'OUT' if (lo is not None and x < lo) or (hi is not None and x > hi) else '', '|', ' '.join(f % q for q in v))
