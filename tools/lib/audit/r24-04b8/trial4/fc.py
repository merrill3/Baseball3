# Cutters, arm by arm beside MLB: zone % ahead, even and behind in the count, hit batters, use, run value, whiffs; and the same seeds' difference to the third trial's point or today.   python3 fc.py SEEDS ARM ...     SEEDS as 104-127; the third trial's point is `p3`
import sys, os, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); a, b = map(int, sys.argv[1].split('-')); S = range(a, b + 1); bb, ss = np.divmod(np.arange(12), 3); G = (('ahead', ss > bb), ('even', ss == bb), ('behind', bb > ss)); M = np.array(json.load(open(H + '/mlbfc.json'))['n, zone, hit by count'])
def f(arm, s, e): d, n = (H + '/../trial3/out/seasons', 's3' if s < 116 else 'point') if arm == 'p3' else (H + '/out/seasons', arm); p = f'{d}/{n}-{s}{e}.json'; return json.load(open(p)) if os.path.exists(p) else None
print('MLB 2024-25'.ljust(12), ' '.join(f'{k} {100 * M[1, m].sum() / M[0, m].sum():.2f}' for k, m in G), f'| hit a 1,000 {1000 * M[2].sum() / M[0].sum():.2f} | whiffs 22.92, use SP 8.04 RP 7.65, run value -0.085')
B = {}
for arm in sys.argv[2:]:
    beh = np.array([[c['beh'][2]['n'], c['beh'][2]['zone']] for c in (f(arm, s, '.cells') for s in S)], float); v = 100 * beh[:, 1] / beh[:, 0]; B[arm] = v; J = [f(arm, s, '') for s in S]; g = lambda k, i='FC': np.mean([j['types'][i][k] for j in J]); C = [f(arm, s, '.fc') for s in S]
    t = f"behind {100 * beh[:, 1].sum() / beh[:, 0].sum():.2f} (one season's spread {v.std(ddof=1):.2f})"
    if all(C): C = np.array(C).sum(0); t = ' '.join(f'{k} {100 * C[1, m].sum() / C[0, m].sum():.2f}' for k, m in G) + f' | hit a 1,000 {1000 * C[2].sum() / C[0].sum():.2f}'
    print(arm.ljust(12), t, f"| whiffs {g('whiff'):.2f}, use SP {g('usage', 'FC|SP'):.2f} RP {g('usage', 'FC|RP'):.2f}, run value {g('rv100'):.3f}, zone % in all {g('zone'):.2f}, league walks {np.mean([j['line']['league.bb_pct'] for j in J]) if 'league.bb_pct' in J[0]['line'] else float('nan'):.3f}")
    for k in B:
        if k != arm: d = v - B[k]; print(f"{'':12s}   behind, less {k}, same seeds: {d.mean():+.2f} (standard error {d.std(ddof=1) / len(d) ** .5:.2f})")
