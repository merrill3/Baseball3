# Every season line and gate of rule files on stored seasons, arms side by side, by the shared judge's own rule.js --trial; here the short table.   sh-free helper: python3 lines.py SEASON_DIR 104-109 ARM ...  (today first)
import sys, json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D, r = sys.argv[1:3]; a, b = map(int, r.split('-')); arms = sys.argv[3:]
R = [('walks %','line/league.bb_pct'),('strikeouts %','line/league.k_pct'),('runs','line/league.runs'),('home runs','line/league.hr'),('hit batters %','line/league.hbp_pct'),('BABIP','line/babip'),('first-pitch strikes','count/fps'),("starters' innings",'line/league.starter_ip_per_start'),('walk spread','count/bb_sd'),('whiffs','line/whiff')] + [('whiffs ' + t, f'types/{t}/whiff') for t in ('FF','SI','FC','SL','ST','CU','CH','FS')] + [('chase','types/all/chase'),('zone swing','types/all/zswing'),('zone %','types/all/zone')]
def g(j, p):
    for k in p.split('/'): j = j[k]
    return float(j)
def f(m, s, e): 
    for d in (D, H + '/../out/seasons', H + '/seasons'):
        if os.path.exists(f'{d}/{m}-{s}{e}'): return json.load(open(f'{d}/{m}-{s}{e}'))
    raise SystemExit(f'no {m}-{s}{e}')
X = {m: [f(m, s, '.json') for s in range(a, b + 1)] for m in arms}; print(f"{'':22s}" + ''.join(f'{m:>26s}' for m in arms))
for n, p in R:
    v = {m: np.array([g(j, p) for j in J]) for m, J in X.items()}; t = v[arms[0]]; print(f'{n:22s}' + ''.join(f'{x.mean():10.3f}' + (' ' * 16 if m == arms[0] else f' {(x - t).mean():+7.3f} ±{(x - t).std(ddof=1) / len(t) ** .5:.3f} ') for m, x in v.items()))
W = {'1':'called off two','2':'called off one','3':'called in corner','4':'swings off two','5':'swings off one','6':'swings in corner','7a':'chase','7b':'zone swing'}; print('gates: ours less MLB 2024-25 at the same places')
C = {m: [f(m, s, '.corner.json') for s in range(a, b + 1)] for m in arms}
for k, n in W.items(): print(f'{n:22s}' + ''.join('%10.2f' % (100 * (lambda q: (q[1] - q[2]) / q[0])(np.sum([j[k] for j in C[m]], 0))) + ' ' * 16 for m in arms))
