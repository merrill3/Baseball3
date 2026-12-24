# The season lines the report quotes, by arm, with the paired standard error against today.   python3 lines.py 104-109 ARM ...
import sys, json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); a, b = map(int, sys.argv[1].split('-')); R = [('runs', 'line/league.runs'), ('HR', 'line/league.hr'), ('K %', 'line/league.k_pct'), ('BB %', 'line/league.bb_pct'), ('HBP %', 'line/league.hbp_pct'), ('BABIP', 'line/babip'), ('first-pitch strikes', 'count/fps'), ('starters\' innings', 'line/league.starter_ip_per_start'), ('walk spread', 'count/bb_sd'), ('whiffs', 'line/whiff'), ('whiffs FF', 'types/FF/whiff'), ('whiffs ST', 'types/ST/whiff'), ('chase', 'types/all/chase'), ('zone swing', 'types/all/zswing'), ('zone %', 'types/all/zone')]
def g(j, p):
    for k in p.split('/'): j = j[k]
    return j
X = {m: [json.load(open(f'{H}/out/seasons/{m}-{s}.json')) for s in range(a, b + 1)] for m in ['today'] + sys.argv[2:]}
for n, p in R:
    v = {m: np.array([g(j, p) for j in J]) for m, J in X.items()}; t = v['today']; print(f'{n:20s} today {t.mean():8.4f}  ' + '  '.join(f'{m} {x.mean():8.4f} ({(x - t).mean():+.4f} ± {(x - t).std(ddof=1) / len(t) ** .5:.4f})' for m, x in v.items() if m != 'today'))
