# The shared judge's reader: gate 1 (mean miss over the counts, on the POOLED pitches of each set of seasons) and step 4's gate 1 as a guard.
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from target import *
raw = sys.stdin.read(); q = json.loads(raw); W = np.array(q['sets'], float); r = {}
for arm in ('build', 'head'): n, z = load(q['dir'], q[arm], q['seeds']); r[arm] = [round(float(x), 4) for x in miss(pooled(W @ n, W @ z))]
four = json.loads(subprocess.run([sys.executable, H + '/../r24-04/reader.py'], input=raw, text=True, capture_output=True, check=True).stdout)['1 table']
print(json.dumps({'1 counts': r, 'g4 1 table': four}))
