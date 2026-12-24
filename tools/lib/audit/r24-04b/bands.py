# Gate 1's band and the new guards' widths, before any build season (fork.md 4 and 5).   python3 bands.py DIR   today's engine, 104-121 (arm head); writes bands.json
import sys, json, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0]); from target import *
d = sys.argv[1]; S = range(104, 122); J = [json.load(open(f'{d}/head-{s}.json'))['count'] for s in S]; Z = np.array([j['zone'] for j in J]); n, z = load(d, 'head', S)
today = pooled(n.sum(0), z.sum(0)); rng = np.random.default_rng(7); T = 200000; dev = Z - Z.mean(0); f = len(S) ** .5 / (len(S) - 1) ** .5
o = {'today': {'miss': float(miss(today)), 'by_count': (today - MLB).tolist()}, 'season_sd': Z.std(0, ddof=1).tolist()}
for m in (6, 12, 24):   # a build exactly on MLB's numbers: whole seasons' own deviations drawn (the counts move together), and MLB's intervals
    e = np.mean([dev[rng.integers(0, len(S), T // 10)] for _ in range(m)], 0) * f; e = e + rng.normal(size=e.shape) * SE; q = (WEIGHT * abs(e)).sum(1); o[f'on_target_{m}'] = {'mean': float(q.mean()), 'p99': float(np.percentile(q, 99))}
o['widest'] = min(.7, .8 * o['today']['miss'] / 2); o['gate1'] = float(np.ceil(o['on_target_12']['p99'] * 20 - 1e-9) / 20); o['crossed'] = o['gate1'] > o['widest']
for k, least in (('fps', .5), ('bb_sd', .2)): v = np.array([j[k] for j in J]); sd = v.std(ddof=1); o[k] = {'today': float(v.mean()), 'sd': float(sd), 'width': float(max(least, 3 * 2 ** .5 * sd / 6 ** .5))}
json.dump(o, open(__file__.rsplit('/', 1)[0] + '/bands.json', 'w'), indent=1); print(json.dumps(o, indent=1))
