# A fitted variant cell by cell (misses, fouls of contact: ours less MLB, over the plate), and rise and speed inside a pitcher (points of misses an inch, a mph) against MLB's.   look.py ARM:SEEDS THIN FIT.json VARIANT ..
from fit import *
d = load(sys.argv[1], float(sys.argv[2])); J = json.load(open(sys.argv[3])); UN = under(); print(len(d['t']))
def own(d, m, t, k):
    z = d['over'] & (d['t'] == t); _, i = np.unique(d['pid'][z].astype(np.int64) * 100 + d['grp'][z] % 100, return_inverse=True); n = np.bincount(i); D = lambda v: v - (np.bincount(i, v) / n)[i]; R = np.column_stack([D(d['ivb'][z]), D(d['spd'][z])]); q = np.isin(d['k'][z], k); h = d['h'][z][q]; u = d['u'][z][q]; X = np.column_stack([R[q], np.eye(3)[d['s'][z][q]], h, h * h, u, u * u]); return np.linalg.lstsq(X, 100 * m[z][q], rcond=None)[0][:2]
for v in sys.argv[4:]:
    p = J[v]; n, g1, g2, g3, m, f = gaps(d, p); n, g1, g2, g3 = [x[:64].reshape(8, 8) for x in (n, g1, g2, g3)]; print('\n' + v + ': misses' + ' ' * 34 + '| fouls of contact' + ' ' * 38 + '| under share')
    for t in range(8): f_ = lambda a: ' '.join('%+5.0f' % a[t, k] if n[t, k] > 40 else '    .' for k in range(8)); print(T[t], f_(g1), '|', f_(g2), '|', ' '.join('%3.0f' % g3[t, k] if n[t, k] > 40 else '  .' for k in range(8)))
    for t in (0, 1, 6): print('  inside a pitcher,', T[t], ' '.join('%s %+.2f an inch, %+.2f a mph;' % (l, *own(d, m, t, k)) for l, k in (('top in', [2]), ('mid up', [3]), ('mid low', [4]), ('bottom in', [5]))))
