# The shared judge's reader for step 4b8: 4b5's reader for every line it knows (its two average misses in points, since "today" is now the engine 4b5 mended), then swings by type, strikeouts looking and swinging, the spread of hitters and what Discipline and Command are worth.
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; raw = sys.stdin.read(); q = json.loads(raw); W = np.array(q['sets'], float); r = json.loads(subprocess.run([sys.executable, H + '/../r24-04b5/reader.py'], input=raw, text=True, capture_output=True, check=True).stdout); N = json.load(open(H + '/noise8.json')); M = {}
for k in ('3 mean', '4 mean'): r[k] = r['r ' + k + ', points']
put = lambda i, a, v: r.setdefault(i, {}).__setitem__(a, [round(float(x), 4) for x in v])
for a in ('build', 'head'):
    J = [json.load(open(f"{q['dir']}/{q[a]}-{s}.s8.json")) for s in q['seeds']]; pool = lambda k: np.tensordot(W, np.array([j[k] for j in J], float), 1); mean = lambda f: W @ np.array([f(j) for j in J]) / W.sum(1)
    for i, k in (('t1', 'off'), ('t2', 'in'), ('t3', 'off2'), ('r in two', 'in2')):
        v = pool(k); m = 100 * (v[..., 1] - v[..., 2]) / v[..., 0]; n = np.array(N[k + ' n'], float); M[i, a] = abs(m) @ n / n.sum(); [put(f'{i} {t}', a, abs(m[:, j]) if i[0] == 't' else m[:, j]) for j, t in enumerate(T)]; [put(f'r {i} {t}, signed', a, m[:, j]) for j, t in enumerate(T) if i[0] == 't']
    put('t3 sinkers', a, r['t3 SI'][a]); k = pool('k'); put('k looking', a, 100 * k[:, 1] / k[:, 0]); put('k swinging', a, 100 * k[:, 2] / k[:, 0]); put('k together', a, 100 * (k[:, 1] + k[:, 2]) / k[:, 0]); put('s chase', a, mean(lambda j: j['spread']['chase sd'])); put('s K', a, mean(lambda j: j['spread']['K sd'])); M['D', a] = -mean(lambda j: j['worth']['Discipline']); put('r Discipline', a, M['D', a]); put('r Command', a, mean(lambda j: j['worth']['Command']))
for a in ('build', 'head'):
    for i in ('t1', 't2', 't3'): put(i + ' mean', a, 100 * M[i, a] / M[i, 'head']); put(f'r {i} mean, points', a, M[i, a])
    put('w Discipline', a, M['D', a] - M['D', 'head'])
print(json.dumps(r))
