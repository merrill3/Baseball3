# R2.4a's measuring pass: the changeup's hanger by arm, paired by season, its two tenths apart, and who throws it (fork.md section 3).
# python3 tenths.py DIR SEED,SEED,... H,B,A5,...
import json, sys
import numpy as np
d, seeds, names = sys.argv[1], sys.argv[2].split(','), sys.argv[3].split(',')
J = {n: [json.load(open(f'{d}/{n}-{s}.json')) for s in seeds] for n in names}
assert all(j['align'] == 0 for v in J.values() for j in v)
def read(j):
    lo, hi, o = j['ch'][0], j['ch'][9], {}
    o['hanger'] = j['hanger']['CH']
    for w, D in (('hung', lo), ('sharp', hi)):
        n = D['n']; o[w + ' runs'] = 100 * D['v'] / n
        for k, nm in (('B', 'balls %'), ('C', 'called %'), ('S', 'whiffs %'), ('F', 'fouls %')):
            o[f'{w} {nm}'] = 100 * D['res'].get(k, [0, 0])[0] / n
        ip = [v for k, v in D['res'].items() if k not in 'BCSFH' or k == 'HR']; m = sum(v[0] for v in ip)
        o[w + ' in play %'] = 100 * m / n; o[w + ' runs in play'] = 100 * sum(v[1] for v in ip) / n; o[w + ' chase %'] = 100 * D['ozsw'] / D['oz']; o[w + ' 95+ %'] = 100 * D['hard'] / n
        o[w + ' inches'] = D['d'] / n
    U = [u for u in j['units'] if u['t'] == 'CH']; N = sum(u['n'] for u in U); w = lambda k: sum(u['n'] * u[k] for u in U) / N
    Q = [u for u in U if u['n'] >= 200]
    o.update({'units 200+': len(Q), 'whiffs a swing %': 100 * sum(u['wh'] for u in U) / sum(u['sw'] for u in U), 'mean Mastery z': w('mz'), 'mean seam in': w('seam'), 'mean ivb': w('ivb'), 'mean hb': w('hb'),
              'SD ivb, pitches': np.sqrt(sum(u['n'] * (u['ivb'] - w('ivb')) ** 2 for u in U) / N), 'share %': j['line']['mix']['CH'], 'spread': float(np.std([100 * u['wh'] / u['sw'] for u in Q if u['sw'] >= 50]))})
    return o
R = {n: [read(j) for j in v] for n, v in J.items()}
a = lambda n, k: np.array([r[k] for r in R[n]]); f = lambda v: f'{v.mean():.3f} +- {v.std(ddof=1) / len(v) ** .5:.3f}'
print(f'{len(seeds)} seasons. The changeup\'s hanger, runs per 100 | arm | build less arm | arm less head')
for n in names: print(f"  {n}: {f(a(n, 'hanger'))} | {f(a('B', 'hanger') - a(n, 'hanger')) if n != 'B' else '-'} | {f(a(n, 'hanger') - a('H', 'hanger')) if n != 'H' else '-'}")
print('each read: ' + ' | '.join(['head'] + [n + ' less head' for n in names if n != 'H']))
for k in R['H'][0]:
    if k != 'hanger': print(f"  {k}: {a('H', k).mean():.3f} | " + ' | '.join(f(a(n, k) - a('H', k)) for n in names if n != 'H'))
