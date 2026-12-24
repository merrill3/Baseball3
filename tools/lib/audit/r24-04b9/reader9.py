# The shared judge's reader for step 4b9: 4b8's (trial2/reader2.py) for every line it knows, its four average misses in points (its "today" was the engine 4b8 mended), then this step's gates from sum9.py's sums: misses by place, fouls and balls in play by type in the zone and off it, and by strikes.
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); raw = sys.stdin.read(); q = json.loads(raw); W = np.array(q['sets'], float); r = json.loads(subprocess.run([sys.executable, H + '/../r24-04b8/trial2/reader2.py'], input=raw, text=True, capture_output=True, check=True).stdout); N = json.load(open(H + '/noise9.json')); A = {}
for k in ('t1 mean', 't2 mean', 't3 mean', 'm mean'): r[k] = r['r ' + k + ', points']
put = lambda i, a, v: r.setdefault(i, {}).__setitem__(a, [round(float(x), 4) for x in v])
G = [('1 miss', 'place', 1, 2, 0, 'swings'), ('2 foul', 'type', 4, 5, 3, 'contacts'), ('2 play', 'type', 6, 7, 0, 'swings'), ('3 foul', 'strikes', 4, 5, 3, 'contacts'), ('3 play', 'strikes', 6, 7, 0, 'swings'), ('r9 foul', 'place', 4, 5, 3, 'contacts'), ('r9 miss', 'type', 1, 2, 0, 'swings')]
for a in ('head', 'build'):
    J = [json.load(open(f"{q['dir']}/{q[a]}-{s}.s9.json")) for s in q['seeds']]
    for g, k, x, y, n, w in G:
        v = np.tensordot(W, np.array([j[k] for j in J], float), 1); d = 100 * (v[..., x] - v[..., y]) / v[..., n]; w = np.array(N[k][w], float); A[g, a] = abs(d) @ w / w.sum(); put(g + ' mean', a, 100 * A[g, a] / A[g, 'head']); put('r ' + g + ' mean, points', a, A[g, a])
        for i, c in enumerate(N[k]['names']): put(f'{g} {c}', a, abs(d[:, i])); put(f'r {g} {c}, signed', a, d[:, i])
for t in ('SI', 'FC'): r['1 off ' + t] = r[f'r9 miss {t} off']   # the architect's guard
print(json.dumps(r))
