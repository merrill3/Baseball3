# MLB's rates by place and by count, stored so that nothing later needs raw pitches, with each count's own error and weight.   python3 -I surface.py MLB.npz     (MLB.npz: r24-04b3/pack.py on the raw months, hashes checked)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from join import *
f = sys.argv[1]; r = lambda v, k=4: [None if np.isnan(x) else round(float(x), k) for x in v]; J = {}
D = {y: lib3.mlb(f, y) for y in ((2025,), (2025, 2026), (2024, 2025), (2024,))}
for d in D.values(): d['take'] = ~d['sw'] & ~d['hb']
J['c2526'], J['c25'] = r(b4.Calls(D[2025, 2026]).p), r(b4.Calls(D[2025,]).p)
U, S = lib3.tables(D[2025,], 'U')['U'], lib3.tables(D[2024, 2025], 'S')['S']; J['U'], J['S'] = [r(v) for v in U], [r(v) for v in S]
json.dump(J, open(H + '/surface.json', 'w')); X = surfaces(); M = {}
z = lambda d: np.bincount(d['c'], d['e'] <= 0, 12); n = lambda d: np.bincount(d['c'], minlength=12) * 1.
q = D[2025,]; M['zone'] = r(100 * z(q) / n(q)); M['zone_se'] = r(100 * np.sqrt(z(q) / n(q) * (1 - z(q) / n(q)) / n(q))); M['weight'] = r(n(q) / n(q).sum(), 5); q4 = D[2024,]; M['zone 2024'] = r(100 * z(q4) / n(q4))
t = sums(D[2025,], want(D[2025,], X)); s = sums(D[2024, 2025], want(D[2024, 2025], X))
for k, o in (('calls', t), ('in', s), ('off', s)): v = np.array(o[k]); p = v[:, 1] / v[:, 0]; M[k] = r(100 * p); M[k + ' n'] = v[:, 0].astype(int).tolist(); M[k + '_se'] = r(100 * np.sqrt(p * (1 - p) / v[:, 0]))
a, b = lib3.tables(D[2024,], 'S'), lib3.tables(D[2025,], 'S'); K, _ = keys(D[2024, 2025]); g = lib3.at(b, K, 'S') - lib3.at(a, K, 'S'); c = D[2024, 2025]['c']; iz = D[2024, 2025]['e'] <= 0
for k, m in (('in', iz), ('off', ~iz)): M[k + ' 2025 less 2024, like places'] = r(100 * np.bincount(c[m], g[m], 12) / np.bincount(c[m], minlength=12), 2)
json.dump(M, open(H + '/mlb.json', 'w'), indent=1)
print('its own test, the tables on the pitches they were made from (ours less theirs, points):'); 
for k, o in (('calls', t), ('in', s), ('off', s)): print(' ', k, miss(o[k]).round(2).tolist())
for g_, rg, k, sf in PLACE: 
    d = {'c2526': D[2025, 2026], 'c25': D[2025,], 's4': D[2024, 2025]}[sf]; v = sums(d, want(d, X))[g_]; print('  gate', g_, f'MLB {100 * v[1] / v[0]:.2f}, the surface {100 * v[2] / v[0]:.2f}, {v[0]:.0f} pitches')
for k in M: print(k, M[k])
