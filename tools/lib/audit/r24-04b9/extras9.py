# Printed, not judged (the brief and the architect's ruling 5): by pitch type, balls in play beside MLB's; sliders' misses at like places; hit batters; who swings with two strikes.   SCR=.. python3 extras9.py PIT_DIR SEEDS HEAD BUILD
from lib9 import *
dr, sd, *arms = sys.argv[1:]; lo, hi = map(int, sd.split('-')); SD = range(lo, hi + 1); J = {a: [json.load(open(f'{H}/out/seasons/{a}-{s}.json')) for s in SD] for a in arms}; mean = lambda a, k: np.array([np.mean([q['types'][t][k] for q in J[a]]) for t in T]); row = lambda n, v, d=2: print('%-34s' % n, ' '.join('%7s' % ('' if x != x else f'%.{d}f' % x) for x in v)); D = {a: eng(dr, a, list(SD), swings=False) for a in arms}
z, q = np.load(S + '/mine.npz'), np.load(S + '/mlbx.npz'); m = np.isin(z['y'], (2024, 2025)) & z['ok'] & (z['t'] < 8); ip = m & z['ip']; GB = [34.21, 57.03, 40.24, 43.49, 35.6, 47.47, 51.18, 54.85]
print('%-34s' % '', ' '.join('%7s' % t for t in T))
row('ground balls %, MLB', GB); [row('  ' + a, mean(a, 'ground')) for a in arms]
for k, n, d in (('la', 'mean launch angle', 2), ('popup', 'pop-ups %', 2)): print(n); [row('  ' + a, mean(a, k), d) for a in arms]
def bip(f): return [f(t) for t in range(8)]
row('exit speed, MLB', bip(lambda t: (lambda v: v[np.isfinite(v) & (v > 0)].mean())(q['ev'][ip & (z['t'] == t)]))); [row('  ' + a, mean(a, 'ev')) for a in arms]
for n, ev in (('home runs % of balls in play', (7,)), ('hits % of balls in play', (4, 5, 6, 7))): row(n + ', MLB', bip(lambda t: 100 * np.isin(q['evt'][ip & (z['t'] == t)], ev).mean())); [row('  ' + a, bip(lambda t: 100 * np.isin(D[a]['evt'][D[a]['ip'] & (D[a]['t'] == t)], ev).mean())) for a in arms]
print('runs a 100 pitches, for the hitters'); [row('  ' + a, mean(a, 'rv100')) for a in arms]
print('\nhit batters, a 1,000 pitches:', ', '.join('%s %.2f' % (a, 1000 * D[a]['hb'].mean()) for a in arms), '| MLB %.2f' % (1000 * q['hbp'][m].mean()))
print('sliders missed a swing, less MLB\'s at like places and counts, points:')
for a in arms:
    d = eng(dr, a, list(SD)); d = sub(d, d['t'] == 3); g = 100 * (d['wh'] - want9(d)[0]); P = places(d); print('  %-7s all %+.2f |' % (a, g.mean()), ', '.join('%s %+.1f' % (k, g[v].mean()) for k, v in P.items() if v.sum() > 1000))
print('swings with two strikes off the zone, %, by thirds of hitters (fewest chases before two strikes first):')
for a in arms:
    x = D[a]; off = x['e'] > 0; b = x['bid'].astype(int) + 100000 * (x['grp'] - lo); u, b = np.unique(b, return_inverse=True); n = lambda k: np.bincount(b, k, len(u)).astype(float); e = off & (x['s'] < 2); w = off & (x['s'] == 2); ok = n(e) >= 200; r = n(e & x['sw'])[ok] / n(e)[ok]; o = np.argsort(r); print('  %-7s' % a, ', '.join('%.1f' % (100 * n(w & x['sw'])[ok][c].sum() / n(w)[ok][c].sum()) for c in np.array_split(o, 3)))
