# Which side of the ball the bat met: fouls by launch angle (up: the bat passed under; down: over), and balls in play (launch angle, ground balls, pop-ups, exit speed) by band and type, over the plate. MLB measures a foul's launch angle too; ours keeps `off` (above 0: the bat over the ball).
#   side.py mlb ARM:SEEDS ..
from lib9b import *
A = {}
for q in sys.argv[1:]:
    if q == 'mlb': A['MLB'] = d = mlb(); d['uf'] = d['la'] > 30; d['of'] = d['la'] < 0; d['has'] = np.isfinite(d['la'])
    else: a, s = q.split(':'); d = ours(a, eval(f'range({s.replace("-", ",")}+1)')); d['grp'] = d['grp'] * 10000 + d['gm']; A[a] = d; d['uf'] = d['off'] < 0; d['of'] = d['off'] > 0; d['has'] = d['off'] != 0
m = A.get('MLB')
if m: print('MLB: fouls with a launch angle %.1f %%; in play %.1f %%; fouls between 0 and 30 degrees %.1f %%' % (100 * m['has'][m['foul']].mean(), 100 * m['has'][m['ip']].mean(), 100 * ((m['la'] >= 0) & (m['la'] <= 30))[m['foul'] & m['has']].mean()))
R = [('glancing fouls under the ball, % (MLB: launch angle over 30 against under 0)', lambda d: d['foul'] & (d['uf'] | d['of']), lambda d: 100. * d['uf']), ('launch angle in play', lambda d: d['ip'] & np.isfinite(d['la']), lambda d: d['la']), ('ground balls %', lambda d: d['ip'] & np.isfinite(d['la']), lambda d: 100. * (d['la'] < 10)), ('pop-ups %', lambda d: d['ip'] & np.isfinite(d['la']), lambda d: 100. * (d['la'] > 50)), ('exit speed in play', lambda d: d['ip'] & np.isfinite(d['ev']), lambda d: d['ev']), ('home runs a ball in play, %', lambda d: d['ip'], lambda d: 100. * d['hr'])]
for n, z, y in R:
    print('\n' + n); print('%-22s' % '' + ' '.join('%13s' % b for b in B))
    for f, t in FAM.items():
        for a, d in A.items(): w = z(d) & d['over'] & np.isin(d['t'], t); print('%-13s%-9s' % (f, a) + ' '.join('%6.1f (%4.1f)' % rate(np.where(w, y(d), 0), d['grp'], w & (d['k'] == k)) for k in range(8)))
