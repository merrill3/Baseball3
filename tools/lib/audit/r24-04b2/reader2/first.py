# Question 3 (and 5b): arms against each other on seasons 104 to 109, paired by season, 95 %.   python3 first.py DIR ARM ...   (the first arm is the base)
import sys, json, numpy as np
D, arms = sys.argv[1], sys.argv[2:]; J = {a: [(json.load(open(f'{D}/{a}-{s}.json')), json.load(open(f'{D}/{a}-{s}.cells.json'))) for s in range(104, 110)] for a in arms}
F = {'walks %': lambda j, c: j['line']['league.bb_pct'], 'K %': lambda j, c: j['line']['league.k_pct'], 'runs': lambda j, c: j['line']['league.runs'], 'HR': lambda j, c: j['line']['league.hr'], 'hit batters %': lambda j, c: j['line']['league.hbp_pct'], 'BABIP x1000': lambda j, c: 1000 * j['line']['babip'], 'whiffs a swing %': lambda j, c: j['line']['whiff'], 'zone %': lambda j, c: 100 * sum(x['zone'] for x in c['cnt']) / sum(x['n'] for x in c['cnt']), 'chase %': lambda j, c: j['types']['all']['chase'], 'zone swing %': lambda j, c: j['types']['all']['zswing'], 'waste, % of pitches': lambda j, c: 100 * sum(x['waste'] for x in c['cnt']) / sum(x['n'] for x in c['cnt']), 'zone % at three balls': lambda j, c: 100 * sum(x['zone'] for x in c['cnt'][9:]) / sum(x['n'] for x in c['cnt'][9:])}
print(f"{'':22s}" + ''.join(f'{a:>18s}' for a in arms))
for n, f in F.items():
    try: V = {a: np.array([f(*q) for q in J[a]]) for a in arms}
    except KeyError as e: print(n, 'missing', e); continue
    b = V[arms[0]]; print(f'{n:22s}' + f'{b.mean():18.2f}' + ''.join(f"{V[a].mean():7.2f} {(V[a]-b).mean():+5.2f}±{2.57*(V[a]-b).std(ddof=1)/6**.5:4.2f}" for a in arms[1:]))
