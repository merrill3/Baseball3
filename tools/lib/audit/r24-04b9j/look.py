# Balls met far in front (over 42 inches): how many, how hard, how high, homers and worth by type, MLB 2024 to 2026 and ours; which loss takes the speed; what mending would give each type in homers and run value, by arithmetic.
#   SCR=.. python3 look.py ARM:SEED,SEED ..      (P3 is the one the sums are made on: the last arm)
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../r24-04b12')
from lib12 import *
RV = np.array([-.01, -.21, -.02, -.12, -.08, .22, .08, -.16]); W = lambda d: 100 * (1.67 * d['hr'] + .82 * (d['hit'] & ~d['hr']))   # runs x 100 a ball, an out 0; the same prices for both
row = lambda n, v, f='%7.1f': print('  %-44s' % n + ' '.join(f % x if np.isfinite(x) else '      .' for x in v)); by = lambda d, y, m=None: np.array([y[(d['t'] == t) & (True if m is None else m)].mean() for t in range(8)])
M = mlb(); M = sub(M, M['ip'] & M['comp'] & np.isfinite(M['ev'] + M['dep'] + M['la'])); A = {'MLB': M}
for q in sys.argv[1:]: a, s = q.split(':'); d = ours(a, [int(x) for x in s.split(',')]); d['seeds'] = np.full(len(d['t']), len(s.split(','))); A[a] = sub(d, d['ip'])
print('%-46s' % 'balls met over 42 inches in front' + ' '.join('%7s' % t for t in T)); FR = {n: d['dep'] > 42 for n, d in A.items()}
for n, d in A.items():
    f = FR[n]; print(n); row('share of balls in play, %', 100 * by(d, f)); row('exit speed', by(d, d['ev'], f)); row('   and of every other ball', by(d, d['ev'], ~f)); row('launch angle', by(d, d['la'], f)); row('under 5 degrees, %', 100 * by(d, d['la'] < 5, f)); row('25 to 50 degrees, %', 100 * by(d, (d['la'] >= 25) & (d['la'] < 50), f)); row('exit speed at 25 to 50', by(d, d['ev'], f & (d['la'] >= 25) & (d['la'] < 50))); row('exit speed under 5', by(d, d['ev'], f & (d['la'] < 5))); row('homers, %', 100 * by(d, d['hr'], f)); row('hits besides, %', 100 * by(d, d['hit'] & ~d['hr'], f)); row('worth, runs x 100', by(d, W(d), f)); row('   and of every other ball', by(d, W(d), ~f))
E_ = [-20, 26, 30, 34, 38, 42, 46, 90]
for nm, lo, hi in (('fly balls, 25 to 50 degrees', 25, 50), ('line drives, 10 to 25', 10, 25), ('grounders, under 5', -90, 5)):
    print('\n%s, every type: by inches in front   ' % nm + ' '.join('%11s' % f'{a} to {b}' for a, b in zip(E_[:-1], E_[1:])))
    for n, d in A.items():
        z = (d['la'] >= lo) & (d['la'] < hi); B = [z & (d['dep'] >= a) & (d['dep'] < b) for a, b in zip(E_[:-1], E_[1:])]; D_ = [(d['dep'] >= a) & (d['dep'] < b) for a, b in zip(E_[:-1], E_[1:])]; row(n + ': exit speed', [d['ev'][b].mean() for b in B], '%11.1f'); row('   homers, %', [100 * d['hr'][b].mean() for b in B], '%11.1f'); row('   share of the balls at that depth, %', [100 * b.sum() / q.sum() for b, q in zip(B, D_)], '%11.1f'); row('   share of all balls at that depth, %', [100 * q.mean() for q in D_], '%11.1f')
for n, d in A.items():
    if n == 'MLB': continue
    print('\n%s, front balls: share of the swing\'s most kept by each loss, %%' % n + ' ' * 3 + ' '.join('%7s' % t for t in T)); f = FR[n]; K = [('off centre', 'kOff'), ('along the bat', 'kBar'), ('timing', 'kTime'), ('place', 'kLoc'), ('depth', 'kDep')]
    for w, z in (('all', f), ('25 to 50 degrees', f & (d['la'] >= 25) & (d['la'] < 50)), ('25 to 50, but met at 30 to 34 inches', (d['dep'] > 30) & (d['dep'] <= 34) & (d['la'] >= 25) & (d['la'] < 50))):
        print('   ' + w)
        for k, v in K: row('   ' + k, 100 * by(d, d[v], z))
        row('   offset, inches (above 0: bat over the ball)', by(d, d['offq'], z), '%7.2f'); row('   launch without the offset\'s part', by(d, d['la'] - d['lift0'], z)); row('   efficiency (share of Savant\'s most)', 100 * by(d, d['ef'], z))
print('\nMLB, front balls: efficiency, all; at 25 to 50 degrees; the same met at 30 to 34'); [row('', 100 * by(M, M['ef'], z)) for z in (FR['MLB'], FR['MLB'] & (M['la'] >= 25) & (M['la'] < 50), (M['dep'] > 30) & (M['dep'] <= 34) & (M['la'] >= 25) & (M['la'] < 50))]
# what mending would give
n = list(A)[-1]; d = A[n]; J = [json.load(open(f'{PIT}/{n}-{x}.json'))['types'] for x in sys.argv[-1].split(':')[1].split(',')]; rv = np.array([np.mean([j[t]['rv100'] for j in J]) for t in T]); use = np.array([np.mean([j[t]['usage'] for j in J]) for t in T]); use = use / use.sum(); NP = np.array([sum(j[t]['n'] for j in J) for t in T]); ipr = np.bincount(d['t'], minlength=8) / NP; cen = lambda x: x - x @ use
print('\nWhat mending gives, on', n, '; balls in play a pitch, %:', (100 * ipr).round(1)); g0 = cen(rv) - cen(RV); say = lambda k, dv, dh=None: (row(k + ': run value moves', cen(dv), '%+7.2f'), row('   what is left, ours less MLB', g0 + cen(dv), '%+7.2f'), print('      average %.3f (now %.3f); sweepers and curves together closed %.0f %%' % (abs(g0 + cen(dv)) @ use, abs(g0) @ use, 100 * (1 - (g0 + cen(dv))[4:6].sum() / g0[4:6].sum()))), None if dh is None else (row('   homers a ball, points', dh, '%+7.2f'), print('      homers a team-game %+.3f' % (dh / 100 @ np.bincount(d['t'], minlength=8) / 4860 / len(J)))))
row('run value a 100 pitches', rv, '%+7.2f'); row('MLB', RV, '%+7.2f'); row('ours less MLB, each less its mean', g0, '%+7.2f'); row('   the same, means left in', rv - RV, '%+7.2f')
def swap(zo, zm):                                                       # our balls in zo made MLB's in zm (share and worth); and only their worth
    so, sm = by(d, zo), by(M, zm); wo, wm, r = by(d, W(d), zo), by(M, W(M), zm), np.nan_to_num(by(d, W(d), ~zo)); ho, hm, hr = [100 * x for x in (by(d, d['hr'], zo), by(M, M['hr'], zm), np.nan_to_num(by(d, d['hr'], ~zo)))]; al = by(d, W(d)); ha = 100 * by(d, d['hr']); return (ipr * (sm * wm + (1 - sm) * r - al), sm * hm + (1 - sm) * hr - ha), (ipr * so * (wm - wo), so * (hm - ho))
for k, zo, zm in (('over 42 in front', FR[n], FR['MLB']), ('38 to 42', (d['dep'] > 38) & (d['dep'] <= 42), (M['dep'] > 38) & (M['dep'] <= 42)), ('30 to 38', (d['dep'] > 30) & (d['dep'] <= 38), (M['dep'] > 30) & (M['dep'] <= 38)), ('under 30', d['dep'] <= 30, M['dep'] <= 30), ('every ball', d['t'] >= 0, M['t'] >= 0)):
    a, b = swap(zo, zm); say(k + ', share and worth MLB\'s', *a); say(k + ', worth only', *b)
fl = lambda x, lo, hi: (x['la'] >= lo) & (x['la'] < hi)
for k, lo, hi in (('front flies (25 to 50)', 25, 50), ('front, 10 to 25', 10, 25), ('front, under 10', -90, 10)): a, b = swap(FR[n] & fl(d, lo, hi), FR['MLB'] & fl(M, lo, hi)); say(k + ', worth only', *b)
for k, lo, hi in (('all flies (25 to 50)', 25, 50), ('all 10 to 25', 10, 25), ('all under 10', -90, 10), ('all over 50', 50, 91)): a, b = swap(fl(d, lo, hi), fl(M, lo, hi)); say(k + ', share and worth', *a); say(k + ', worth only', *b)
