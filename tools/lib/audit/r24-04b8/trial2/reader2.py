# The shared judge's reader for the second trial: the first trial's (reader8.py) for every line it knows, then misses a swing by strikes against MLB's at the same places, types and counts (sumw.py's sums).
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); raw = sys.stdin.read(); q = json.loads(raw); W = np.array(q['sets'], float); r = json.loads(subprocess.run([sys.executable, H + '/../reader8.py'], input=raw, text=True, capture_output=True, check=True).stdout); w = np.array(json.load(open(H + '/mlbw.json'))['swings'], float); A = {}
put = lambda i, a, v: r.setdefault(i, {}).__setitem__(a, [round(float(x), 4) for x in v])
for a in ('head', 'build'):
    J = [json.load(open(f"{q['dir']}/{q[a]}-{s}.w8.json")) for s in q['seeds']]; v = np.tensordot(W, np.array([j['strikes'] for j in J], float), 1); m = 100 * (v[..., 1] - v[..., 2]) / v[..., 0]; A[a] = abs(m) @ w / w.sum(); put('m mean', a, 100 * A[a] / A['head']); put('r m mean, points', a, A[a])
    for k in range(3): put(f'm {k}', a, abs(m[:, k])); put(f'r m {k}, signed', a, m[:, k])
    v = np.tensordot(W, np.array([j['counts'] for j in J], float), 1); m = 100 * (v[..., 1] - v[..., 2]) / v[..., 0]; [put(f'r m {b}-2, signed', a, m[:, 3 * b + 2]) for b in range(4)]
print(json.dumps(r))
