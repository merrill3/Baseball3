# Point 4: did the fault only move? Run values by part; hitters in thirds; starters and relievers; strikes.   SCR=SCRATCH python3 p4.py SEEDS(305-316) rv|groups
from com import *; import json, joblib; a, z = map(int, sys.argv[1].split('-')); SD = list(range(a, z + 1)); D = {'MLB': mlb([2024, 2025]), 'head': eng('head', SD), 'point': eng('point', SD)}; RV = json.load(open(H + '/../../r21f-targets.json'))['rv']['2025']; CN = [f'{b}-{s}' for b in range(4) for s in range(3)]; PT = ['balls', 'called', 'hit by', 'miss', 'foul', 'in play']
def part(d): foul = d['sw'] & ~d['wh'] & ~d['ip']; return np.select([d['hb'], d['cs'], ~d['sw'], d['wh'], foul], [2, 1, 0, 3, 4], 5)
def val(d):
    R = np.array([[RV[c].get(k, RV[c]['O'] if k == 'E' else 0) for k in ('B', 'C', 'H', 'S', 'F', 'O', '1B', '2B', '3B', 'HR', 'E')] for c in CN]); p = part(d); e = d['evt']; k = np.where(p < 5, p, np.select([e == 4, e == 5, e == 6, e == 7, e == 9], [6, 7, 8, 9, 10], 5)); return R[d['c'], k] * 100
if sys.argv[2] == 'rv':
    for d in D.values(): d['part'], d['rv'] = part(d), val(d)
    print('runs a 100 pitches, one table for all (MLB 2025\'s by count): MLB 24-25 / today / the point'); show = lambda f: ' '.join('%s %+.2f/%+.2f/%+.2f' % ((T[k],) + tuple(f(d, d['t'] == k) for d in D.values())) for k in range(8)); print('  all   ', show(lambda d, m: d['rv'][m].mean()))
    for n, q in (('on it', lambda d: ~d['off']), ('off it', lambda d: d['off'])): print(f'  {n:7s}', show(lambda d, m: (d['rv'] * q(d))[m].mean()))
    for i, n in enumerate(PT): print(f'  {n:7s}', show(lambda d, m: (d['rv'] * (d['part'] == i))[m].mean()))
    print('average miss from MLB, by use, today %.3f, the point %.3f' % tuple((lambda n: sum(n[k] * abs(D[a_]['rv'][D[a_]['t'] == k].mean() - D['MLB']['rv'][D['MLB']['t'] == k].mean()) for k in range(8)) / n.sum())(np.bincount(D[a_]['t'], minlength=8)) for a_ in ('head', 'point')))
    print('MLB by year, four-seamers and sinkers, sliders'); 
    for y in range(2021, 2027): d = mlb([y]); v = val(d); print('  ', y, ' '.join('%s %+.2f' % (T[k], v[d['t'] == k].mean()) for k in range(8)))
    print('season to season se of the point', ' '.join('%s %.2f' % (T[k], np.std([D['point']['rv'][(D['point']['t'] == k) & (D['point']['seed'] == s)].mean() for s in SD], ddof=1) / len(SD) ** .5) for k in range(8)))
    print('four-seamers in play: share of pitches, runs a ball in play, homers a 100, MLB / today / point |', ' | '.join('%.2f %+.2f %.2f' % (100 * (d['part'][m] == 5).mean(), d['rv'][m & (d['part'] == 5)].mean(), 100 * (d['evt'][m & (d['part'] == 5)] == 7).mean()) for d in D.values() for m in [d['t'] == 0])); sys.exit()
ms = joblib.load(S + '/m-sw-1-0-all.joblib'); mw = joblib.load(S + '/m-wh-1-0-all.joblib')
for k, d in D.items():
    d['rs'] = d['sw'] - ms.predict_proba(X(d, 1))[:, 1]; d['rw'] = np.zeros(len(d['t'])); q = d['sw']; d['rw'][q] = d['wh'][q] - mw.predict_proba(X(sub(d, q), 1))[:, 1]
    g = d['gm'] if k == 'MLB' else d['gm'].astype('i8') + 5000 * d['seed']; odd = g % 2 == 1; i = np.unique(d['bid'], return_inverse=True)[1]; pa = d['evt'] > 0; n = np.bincount(i, pa & odd); kr = np.bincount(i, (d['evt'] == 3) & odd) / np.maximum(n, 1); wt = np.array([0, .7, .7, 0, .9, 1.25, 1.6, 2., 0, .9, 0])[d['evt']]; wo = np.bincount(i, wt * odd) / np.maximum(n, 1); ok = n >= 100
    for nm, x in (('K', kr), ('W', wo)): o = np.argsort(x[ok]); cum = np.cumsum(n[ok][o]) / n[ok].sum(); th = np.full(len(n), 9); th[np.flatnonzero(ok)[o]] = np.minimum(2, (cum * 3).astype(int)); d[nm] = np.where(odd, 9, th[i])
two = lambda d: d['s'] == 2; G = [('all', lambda d: d['t'] < 9)] + [(f'strikeouts, {n} third', lambda d, j=j: d['K'] == j) for j, n in enumerate(('lowest', 'middle', 'highest'))] + [(f'wOBA, {n} third', lambda d, j=j: d['W'] == j) for j, n in enumerate(('lowest', 'middle', 'highest'))] + [('starters', lambda d: d['sp'] == 1), ('relievers', lambda d: d['sp'] == 0), ('same hand', lambda d: d['same']), ('opposite', lambda d: ~d['same'])] + [(f'{s} strikes', lambda d, s=s: d['s'] == s) for s in range(3)] + [(f'{b} balls', lambda d, b=b: d['b'] == b) for b in range(4)]
print('ours less MLB\'s own such group, at like places, points: today -> the point (se of the point)'); av = {}
for nm, col, reg in (('swings off the zone', 'rs', lambda d: d['off']), ('swings in it', 'rs', lambda d: ~d['off']), ('misses a swing', 'rw', lambda d: d['sw'])):
    print('\n' + nm + ' ' * 6 + '  '.join('%-15s' % t for t in T) + 'average miss')
    for g, q in G:
        R = {k: np.array([100 * d[col][m & (d['t'] == t)].mean() for t in range(8)]) for k, d in D.items() for m in [q(d) & reg(d)]}; p = D['point']; m = q(p) & reg(p); w = np.bincount(p['t'][m], minlength=8); h, o = R['head'] - R['MLB'], R['point'] - R['MLB']; se = np.array([100 * p[col][m & (p['t'] == t)].std() / max(1, w[t]) ** .5 for t in range(8)]); dm = D['MLB']; mm = q(dm) & reg(dm); se = np.hypot(se, [100 * dm[col][mm & (dm['t'] == t)].std() / max(1, (mm & (dm['t'] == t)).sum()) ** .5 for t in range(8)])
        print(f'  {g:26s}' + '  '.join('%+5.1f>%+5.1f(%.1f)' % x + ('!' if abs(x[1]) > abs(x[0]) + 1 and abs(x[1]) - abs(x[0]) > 2 * x[2] else ' ') for x in zip(h, o, se)), ' %.2f > %.2f' % ((abs(h) * w).sum() / w.sum(), (abs(o) * w).sum() / w.sum()))
