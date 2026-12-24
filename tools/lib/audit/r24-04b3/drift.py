# Part 6: the drift list, from each merge's judge seasons (build less head, paired by seed), beside MLB, with the running sum.   python3 drift.py     from the repo's root
import json, os, numpy as np
B = 'tools/lib/audit/'; ST = [('1, the sweeper', 'r24b2', range(149, 161)), ('3, arsenals', 'r24-03', range(161, 185)), ('4, pitch choice', 'r24-04', range(185, 209)), ('4b, zone % by count', 'r24-04b', range(209, 233)), ('4b5, aim, corners and counts', 'r24-04b5', range(233, 257)), ('4b8, swings by type', 'r24-04b8/build', range(281, 305))]
K = [('runs', 'league.runs', 3), ('walks %', 'league.bb_pct', 2), ('strikeouts %', 'league.k_pct', 2), ('home runs', 'league.hr', 3), ('BABIP', 'babip', 4), ("starters' innings", 'league.starter_ip_per_start', 2)]
# MLB, seasons 2022-26 where realera.js has them (runs, HR, innings a start); the rest years.py: walks and strikeouts without intentional walks, BABIP
M = {'runs': None, 'home runs': None, "starters' innings": None}
L = json.loads(os.popen("node -e \"console.log(JSON.stringify(require('./tools/lib/realera.js').league))\"").read()); g = lambda k, y: np.mean([L[str(x)][k] for x in y]); Y1, Y2 = range(2022, 2027), (2025, 2026)
mlb = {'runs': (g('runs', Y1), g('runs', Y2)), 'home runs': (g('hr', Y1), g('hr', Y2)), "starters' innings": (g('ipPerStart', Y1), g('ipPerStart', Y2)), 'walks %': (8.16, 8.40), 'strikeouts %': (22.77, 22.33), 'BABIP': (.2919, .2901)}
def v(d, a, s): return np.array([[json.load(open(f'{B}{d}/out/seasons/{a}-{i}.json'))['line'].get(k, np.nan) for _, k, _ in K] for i in s])
print('| Merge | Seasons a side | ' + ' | '.join(n for n, _, _ in K) + ' |\n|---' * 1 + '|---' * (len(K) + 1) + '|'); tot = np.zeros(6); var = np.zeros(6); first = None; prev = None
P = lambda t: print(t.replace('+nan ± nan', 'not saved').replace('nan', 'not saved'))
f = lambda x, d: f'{x:+.{d}f}'
for n, d, s in ST:
    h, b = v(d, 'jhead', s), v(d, 'jbuild', s); x = b - h; m, e = x.mean(0), x.std(0, ddof=1) / len(s) ** .5; tot += np.nan_to_num(m); var += np.nan_to_num(e) ** 2; first = h.mean(0) if first is None else first
    P(f'| before {n} | {len(s)} | ' + ' | '.join(f'{q:.{K[i][2]}f}' for i, q in enumerate(h.mean(0))) + ' |'); P(f'| **{n}** | | ' + ' | '.join(f(m[i], K[i][2]) + f' ± {e[i]:.{K[i][2]}f}' for i in range(6)) + ' |'); last = b.mean(0)
print('| after 4b8 | | ' + ' | '.join(f'{q:.{K[i][2]}f}' for i, q in enumerate(last)) + ' |'); print('| **Sum of the changes** | | ' + ' | '.join(f(tot[i], K[i][2]) + f' ± {var[i] ** .5:.{K[i][2]}f}' for i in range(6)) + ' |')
for j, t in ((0, 'MLB, the longer years'), (1, 'MLB 2025-26')): print(f'| {t} | | ' + ' | '.join(f'{mlb[n][j]:.{q}f}' for n, _, q in K) + ' |')
