# Every line of the old rule and the new ones, season by season, for one arm: signed where the old rule took the miss without its sign.   python3 read2.py DIR ARM SEED,SEED,.. OUT.json     (DIR: ARM-SEED.json with its .s8, .w8, .s9, .sj, .sum and .cells.json)
#   For MLB: ARM = M2024, SEEDS = 0,1,..,10 (mlbseason.py's sets). It only calls the steps' own readers (r24-04b9j/readerj.py) and reads plain paths.
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D, arm, S, out = sys.argv[1:5]; S = [int(s) for s in S.split(',')]; n = len(S); R = json.load(open(H + '/../r24-04b9j/rulej.json'))
q = json.dumps(dict(dir=os.path.abspath(D), head=arm, build=arm, seeds=S, sets=np.eye(n).tolist())); r = subprocess.run([sys.executable, H + '/../r24-04b9j/readerj.py'], input=q, text=True, capture_output=True, env=dict(os.environ, PYTHONWARNINGS='ignore'))
if r.returncode: sys.exit(r.stderr[-3000:])
X = {k: v['build'] for k, v in json.loads(r.stdout).items()}; J = [json.load(open(f'{D}/{arm}-{s}.json')) for s in S]
def at(j, p):
    for k in p.split('/'): j = j[int(k)] if isinstance(j, list) else (j or {}).get(k)
    return j
for l in R['lines']:
    if l.get('read') and l['read'] != 'reader': X[l['id']] = [at(j, l['read']) for j in J]
for k in ('league.doubles', 'league.triples', 'league.runs', 'babip'): X['n ' + k.replace('league.', '')] = [at(j, 'line/' + k) for j in J]
for k in ('grounders', 'liners', 'flies', 'popups', 'choppers'): X['n ' + k] = [at(j, 'land/' + k) for j in J]
C = [json.load(open(f'{D}/{arm}-{s}.sum.json')) for s in S]; CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]; m = lambda k: np.array([[100 * (v[1] - v[2]) / v[0] for v in c[k]] for c in C])
for k, nm in (('calls', '3 '), ('in', '4 in '), ('off', '4 off ')):
    for i, c in enumerate(CNT): X['s ' + nm + c] = [round(float(v), 4) for v in m(k)[:, i]]
json.dump({k: v for k, v in X.items()}, open(out, 'w')); print(arm, len(X), 'lines')
