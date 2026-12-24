# Is a high or rising pitch hit up because the bat passes under it, or because the swing's own plane differs? The launch angle of the best-hit tenth (exit speed, within each hitter-season for MLB; within a season for ours) by type and band: a ball met squarely leaves along the plane.   plane.py ARM:SEEDS ..
from lib9b import *
def best(d, key):
    ip = d['ip'] & np.isfinite(d['la'] + d['ev']) & d['over']; d = sub(d, ip); key = key[ip]; o = np.lexsort((d['ev'], key)); k = key[o]; _, s, n = np.unique(k, return_index=True, return_counts=True); r = np.empty(len(o)); r[o] = (np.arange(len(o)) - np.repeat(s, n) + .5) / np.repeat(n, n); nn = np.empty(len(o)); nn[o] = np.repeat(n, n); return sub(d, (r > .9) & (nn >= 40))
A = {'MLB': (lambda d: best(d, d['bid'].astype(np.int64) * 10 + d['y'] - 2020))(mlb())}
for q in sys.argv[1:]: a, s = q.split(':'); d = ours(a, eval(f'range({s.replace("-", ",")}+1)')); d['grp'] = d['grp'] * 10000 + d['gm']; A[a] = best(d, d['bid'].astype(np.int64) * 1000 + d['grp'] // 10000)
print('launch angle of the best-hit tenth; spread (sd) at the end\n%-22s' % '' + ' '.join('%13s' % b for b in B) + '     all    sd')
for f, t in FAM.items():
    for n, d in A.items(): z = np.isin(d['t'], t); print('%-13s%-9s' % (f, n) + ' '.join('%6.1f (%4.1f)' % rate(d['la'], d['grp'], z & (d['k'] == k)) for k in range(8)) + ' %7.1f %5.1f' % (d['la'][z].mean(), d['la'][z].std()))
