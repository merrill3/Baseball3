# The shared judge's reader: the gates as ours less MLB's at the same places, points, on the pooled pitches of each set of seasons; step 4b's two reader lines as guards.
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); G = ['1', '2', '3', '4', '5', '6', '7a', '7b']; raw = sys.stdin.read(); q = json.loads(raw); W = np.array(q['sets'], float); r = {g: {} for g in G}
for arm in ('build', 'head'):
    J = [json.load(open(f"{q['dir']}/{q[arm]}-{s}.corner.json")) for s in q['seeds']]
    for g in G: X = W @ np.array([j[g] for j in J], float); r[g][arm] = [round(float(x), 4) for x in 100 * (X[:, 1] - X[:, 2]) / X[:, 0]]
b = json.loads(subprocess.run([sys.executable, H + '/../r24-04b/reader.py'], input=raw, text=True, capture_output=True, check=True).stdout); r['g4b 1 counts'] = b['1 counts']; r['g4 1 table'] = b['g4 1 table']; print(json.dumps(r))
