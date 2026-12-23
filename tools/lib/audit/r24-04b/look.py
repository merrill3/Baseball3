# Today's engine and the build side by side with paired differences (95 %).   python3 look.py DIR SEEDS HEAD BUILD
import sys, json, numpy as np
d, sd, h, b = sys.argv[1:5]; x, y = map(int, sd.split('-')); A, B = ([json.load(open(f'{d}/{a}-{s}.json')) for s in range(x, y + 1)] for a in (h, b)); C = [f'{i}-{j}' for i in range(4) for j in range(3)]
T975 = {5: 2.571, 11: 2.201, 23: 2.069}[len(A) - 1]
def row(n, f, dg=2): u, v = (np.array([f(j) for j in a], float) for a in (A, B)); e = v - u; print(f'{n:34s} {u.mean():8.{dg}f} {v.mean():8.{dg}f}  {e.mean():+.{dg}f} +- {T975 * e.std(ddof=1) / len(e) ** .5:.{dg}f}')
L = lambda k: lambda j: j['line'][k]
print('line, today, build, paired difference'); [row(k, L(k), g) for k, g in (('league.runs', 2), ('league.hr', 3), ('league.k_pct', 2), ('league.bb_pct', 2), ('league.obp', 4), ('whiff', 2), ('babip', 4), ('league.pitches_per_pa', 3), ('league.starter_ip_per_start', 2))]
for r in ('SP', 'RP'): row('K % ' + r, lambda j: j['arsenal'][r]['k_pct'])
row('relievers\' four-seamers', lambda j: j['types']['FF|RP']['usage'])
for k in ('fps', 'bb_sd', 'fps_sd', 'zone_sd'): row(k, lambda j: j['count'][k])
for k in ('zone', 'swing', 'chase', 'zswing', 'cstake'): row('all: ' + k, lambda j: j['types']['all'][k])
for t in ('FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'): row(f'zone %, {t}', lambda j: j['types'][t]['zone'])
for s in ('same', 'opp'): row('zone %, batter ' + s, lambda j: j['types']['all|' + s]['zone'])
row('platoon edge, wOBA opp less same', lambda j: j['types']['all|opp']['woba'] - j['types']['all|same']['woba'], 4)
for k in ('zone', 'swing', 'chase', 'cstake'): [row(f'{k} at {c}', lambda j: j['count'][k][i]) for i, c in enumerate(C)]
