# When a pitcher throws harder, is the contact harder? MLB: the same pitcher from one season to the next, and across pitchers; ours, across pitchers. Four-seamer speed against exit speed (four-seamers, every pitch), each ball less its hitter's own usual.   velo.py [ARM:SEEDS]
from lib12 import *
def tab(A):
    b = sub(A, A['ip'] & np.isfinite(A['ev'])); _, i = np.unique(b['hs'], return_inverse=True); r = b['ev'] - (np.bincount(i, b['ev']) / np.bincount(i))[i]; out = {}
    for n, f in (('four-seamers', b['t'] == 0), ('fastballs', b['t'] <= 1), ('off-speed', b['t'] >= 3), ('every pitch', b['t'] >= 0)): u, k = np.unique(b['ps'][f], return_inverse=True); out[n] = {q: (x / m, m) for q, x, m in zip(u, np.bincount(k, r[f]), np.bincount(k))}
    f = A['t'] == 0; u, k = np.unique(A['ps'][f], return_inverse=True); n = np.bincount(k); v = {q: x / m for q, x, m in zip(u, np.bincount(k, A['spd'][f]), n) if m >= 100}; return out, v
def wls(x, y, w): x = x - x @ w / w.sum(); y = y - y @ w / w.sum(); b = (w * x) @ y / ((w * x) @ x); e = y - b * x; return b, (((w * x * e) ** 2).sum()) ** .5 / ((w * x) @ x), len(x)
O, V = tab(mlb()); print('mph of exit speed for a mph more on the four-seamer (standard error, pitchers)')
for n, o in O.items():
    k = [q for q in V if q in o and q + 1 in V and q + 1 in o and min(o[q][1], o[q + 1][1]) >= 40]; print('MLB, the same pitcher a year later, %-13s %+.3f (%.3f) %d' % ((n,) + wls(np.array([V[q + 1] - V[q] for q in k]), np.array([o[q + 1][0] - o[q][0] for q in k]), np.array([1 / (1 / o[q][1] + 1 / o[q + 1][1]) for q in k]))))
for nm, (O, V) in [('MLB', (O, V))] + [(q, tab(ours(q.split(':')[0], [int(x) for x in q.split(':')[1].split(',')]))) for q in sys.argv[1:]]:
    for n, o in O.items(): k = [q for q in V if q in o and o[q][1] >= 40]; print('%s, across pitchers, %-13s %+.3f (%.3f) %d' % ((nm, n) + wls(np.array([V[q] for q in k]), np.array([o[q][0] for q in k]), np.array([o[q][1] * 1. for q in k]))))
