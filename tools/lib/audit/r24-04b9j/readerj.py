# The joint rule's reader: 4b9's (reader9.py) for every line it knows, then 493's and 494's lines and run value by type, from sumj.py's sums beside mlbj.json.   JSON on stdin as rule/lib.js says; NOOLD=1: the new lines alone
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); T = 'FF SI FC SL ST CU CH FS'.split(); RV = np.array([-.01, -.21, -.02, -.12, -.08, .22, .08, -.16]); M = json.load(open(H + '/mlbj.json')); F = lambda x: np.array(x, float)
MS, MB = {k: F(v) for k, v in M['swings'].items()}, {k: F(v) for k, v in M['balls'].items()}; USE = MS['n'].reshape(2, 8, 8).sum((0, 2)); USE = USE / USE.sum(); WT = MB['comp'] / MB['comp'].sum(); div = lambda a, b: a / np.maximum(b, 1e-9)
CELL = {'misses': ('miss', lambda s: s['n']), 'fouls': ('foul', lambda s: s['n'] - s['miss']), 'in play': ('play', lambda s: s['n']), 'side fouled': ('under', lambda s: s['sided'])}
PER = {'exit': ('ev', 'comp', 1), 'launch': ('la', 'n', 1), 'spread': (None, 'n', 1), 'ground': ('ground', 'n', 100), 'pop-ups': ('pop', 'n', 100), 'homers': ('hr', 'ip', 100), 'best launch': ('bestla', 'best', 1)}
def bytype(b, k): x, n, f = PER[k]; return np.sqrt(div(b['la2'], b['n']) - div(b['la'], b['n']) ** 2) if x is None else f * div(b[x], b[n])
rank = lambda v: np.argsort(np.argsort(v)); MT = {k: bytype(MB, k) for k in PER}; ME = MT['exit'] - MT['exit'] @ WT
def lines(w, J, S):                                                    # w: times each season counts; J: sums; S: seasons' own files
    o = {}; add = lambda q, k: np.tensordot(w, np.array([F(j[q][k]) for j in J]), 1); s = {k: add('swings', k) for k in MS}; b = {k: add('balls', k) for k in MB if k != 'ffslope'}
    for nm, (k, den) in CELL.items(): a, n, m = den(s), None, den(MS); z = (a > 60 * w.sum() / 2) & (m > 200); g = 100 * (div(s[k], a) - div(MS[k], m)); o['j ' + nm] = abs(g[z]) @ m[z] / m[z].sum()
    v, vm = 100 * div(s['miss'], s['n']), 100 * div(MS['miss'], MS['n']); o['j FF bottom in'] = v[5]
    for nm, k in (('off', 1), ('in', 2)): i = np.arange(8) * 8 + k; o['j high ' + nm] = (v[i] - vm[i]) @ s['n'][i] / s['n'][i].sum()
    for nm in ('top', 'bottom'): x = np.array([j['rise'][nm] for j in J]); c, e = w @ x[:, 0] / w.sum(), (w ** 2 @ x[:, 1] ** 2) ** .5 / w.sum(); o['j rise ' + nm] = c; o['j rise ' + nm + ', errors'] = c / e
    Y = {k: bytype(b, k) for k in PER}; e = Y['exit'] - Y['exit'] @ WT; o['j exit gap'] = abs(e - ME) @ WT; o['j order'] = np.corrcoef(rank(e), rank(ME))[0, 1]; o['j FF on top'] = e[0] - e[1:].max(); o['j FF over CH'] = e[0] - e[6]; o['j best FF launch'] = Y['best launch'][0]; o['j 110+'] = 100 * b['h110'].sum() / b['n'].sum(); o['j slope inside FF'] = w @ np.array([j['balls']['ffslope'][0] for j in J]) / w.sum(); o['j exit'] = b['ev'].sum() / b['comp'].sum(); o['j launch'] = b['la'].sum() / b['n'].sum(); o['j pop-ups'] = 100 * b['pop'].sum() / b['n'].sum(); o['j ground'] = 100 * b['ground'].sum() / b['n'].sum()
    for k in ('launch', 'homers', 'pop-ups', 'spread', 'best launch', 'ground'): o.update({f'j {k} {t}': Y[k][i] for i, t in enumerate(T)}); o[f'j {k} mean gap'] = abs(Y[k] - MT[k]) @ WT
    o.update({f'j exit {t}': e[i] for i, t in enumerate(T)}); r = w @ np.array([[j['types'][t]['rv100'] for t in T] for j in S]) / w.sum(); g = r - RV; g = g - g @ USE; o['j value mean'] = abs(g) @ USE; o['j value worst'] = abs(g).max(); o.update({f'j value {t}': g[i] for i, t in enumerate(T)}); return o
if __name__ == '__main__':
    raw = sys.stdin.read(); q = json.loads(raw); R = {} if os.environ.get('NOOLD') else json.loads(subprocess.run([sys.executable, H + '/../r24-04b9/reader9.py'], input=raw, text=True, capture_output=True, check=True).stdout)
    for a in ('head', 'build'):
        J, S = [[json.load(open(f"{q['dir']}/{q[a]}-{s}{x}")) for s in q['seeds']] for x in ('.sj.json', '.json')]
        for w in q['sets']:
            for k, v in lines(F(w), J, S).items(): R.setdefault(k, {}).setdefault(a, []).append(round(float(v), 4))
    print(json.dumps(R))
