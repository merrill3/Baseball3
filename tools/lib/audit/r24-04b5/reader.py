# The shared judge's reader for step 4b5: every line that isn't a plain mean of seasons, on the pooled pitches of each set. Aim lines come from 4b2's own judge (nine.py), step 4's mix table from its own reader.
import subprocess, contextlib, io; from join import *; sys.path.insert(0, H + '/../r24-04b2'); import nine
raw = sys.stdin.read(); q = json.loads(raw); W = np.array(q['sets'], float); M = json.load(open(H + '/mlb.json')); r = {}; put = lambda i, a, v: r.setdefault(i, {}).__setitem__(a, [round(float(x), 4) for x in v]); wc = np.array(M['calls n'], float); ws = np.array(M['in n'] + M['off n'], float); wz = np.array(M['weight']); m = {}
for a in ('build', 'head'):
    J = [json.load(open(f"{q['dir']}/{q[a]}-{s}.sum.json")) for s in q['seeds']]; C = [json.load(open(f"{q['dir']}/{q[a]}-{s}.cells.json")) for s in q['seeds']]; pool = lambda k: np.tensordot(W, np.array([j[k] for j in J], float), 1)
    for g, *_ in PLACE: put(g, a, miss(pool(g)))
    c = miss(pool('calls')); s = np.concatenate([miss(pool('in')), miss(pool('off'))], 1); m[a] = (abs(c) @ wc / wc.sum(), abs(s) @ ws / ws.sum())
    for i, n in enumerate(CNT): put('3 ' + n, a, abs(c[:, i])); put('4 in ' + n, a, abs(s[:, i])); put('4 off ' + n, a, abs(s[:, 12 + i]))
    z = pool('zone'); z = 100 * z[:, 1] / z[:, 0]; put('5 mean', a, abs(z - np.array(M['zone'])) @ wz / wz.sum()); [put('5 ' + n, a, z[:, i]) for i, n in enumerate(CNT)]
    k = pool('looking'); put('r looking', a, 100 * k[:, 1] / k[:, 0]); k = pool('off two edges'); put('r off two', a, 100 * k[:, 1] / k[:, 0]); L = [c_['log'] for c_ in C]; put('g wild', a, W @ np.array([l['wp'] + l['pb'] for l in L], float) / (2 * (W @ np.array([l['games'] for l in L], float))))
for a in ('build', 'head'):
    for k, i in (('3 mean', 0), ('4 mean', 1)): put(k, a, 100 * m[a][i] / m['head'][i]); put('r ' + k + ', points', a, m[a][i])
NAME = {'place, mean miss, in': '6 place', 'height, mean miss, in': '6 height', 'chase + waste, mean miss, points': '6 chase+waste', 'ground balls, mean miss': '6 ground mean', 'ground balls, mean miss, six types': '6 ground mean six', 'no cell worse, place, in': '6 cells place', 'no cell worse, height, in': '6 cells height'} | {'zone % behind, ' + t: '6 behind ' + t for t in nine.T}
for t, i, v, h, lo, hi in nine.lines(q['dir'], q['build'], q['head'], q['seeds'], W):
    if t in (1, 2, 3, 5, 7, 8) and i in NAME: put(NAME[i], 'build', v); put(NAME[i], 'head', h)
r['g4 1 table'] = json.loads(subprocess.run([sys.executable, H + '/../r24-04/reader.py'], input=raw, text=True, capture_output=True, check=True).stdout)['1 table']; print(json.dumps(r))
