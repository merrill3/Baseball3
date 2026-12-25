# The two ball levers against MLB where nothing was fitted (the architect, Dec 24, 2026).   SCR=.. python3 levers.py ARM:SEEDS
#   3: how far launch angle spreads at the same cleanness of contact (efficiency less the swing's most; MLB has no measured offset), by type. In shares of the core every type spreads alike there; in inches a type with a wider core spreads more.
#   4: exit speed by inches in front, fly balls and grounders apart, by type.
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../r24-04b12'); from lib12 import *
A = {'MLB': mlb()}; [A.__setitem__(q.split(':')[0], ours(q.split(':')[0], [int(x) for x in q.split(':')[1].split(',')])) for q in sys.argv[1:]]
A = {n: sub(d, d['ip'] & d['comp'] & np.isfinite(d['ev'] + d['la'] + d['dep'])) for n, d in A.items()}; r = lambda n, v, f='%7.1f': print('  %-34s' % n + ' '.join(f % x if np.isfinite(x) else '      .' for x in v))
print('3. launch angle, spread (sd) inside a type, by efficiency (each side cut at its own fifths)\n' + ' ' * 36 + ' '.join('%7s' % t for t in T) + '   |  CU, ST over FF')
for n, d in A.items():
    Q = np.quantile(d['ef'], [.2, .4, .6, .8]); g = np.digitize(d['ef'], Q)
    for k, w in enumerate(('worst fifth', 'second', 'middle', 'fourth', 'cleanest fifth')): v = [d['la'][(d['t'] == t) & (g == k)].std() for t in range(8)]; r(f'{n}: {w}', v); print(' ' * 100 + '%.2f %.2f' % (v[5] / v[0], v[4] / v[0]))
    p = [100 * (d['la'][(d['t'] == t) & (g == 0)] > 50).mean() for t in range(8)]; r(f'{n}: over 50 in the worst fifth, %', p)
for n, d in A.items():
    if 'offq' not in d: continue
    o = abs(d['offq']); c = d['core']; print('  %s: spread of the offset in play, inches, then in shares of the core' % n); r('', [d['offq'][d['t'] == t].std() for t in range(8)], '%7.2f'); r('', [(d['offq'] / c)[d['t'] == t].std() for t in range(8)], '%7.2f')
E_ = [26, 30, 34, 38, 42, 46]; print('\n4. exit speed by inches in front')
for w, lo, hi in (('fly balls, 25 to 50 degrees', 25, 50), ('grounders, under 5', -90, 5)):
    print(' ', w)
    for n, d in A.items():
        z = (d['la'] >= lo) & (d['la'] < hi); g = np.digitize(d['dep'], E_)
        for t in (0, 1, 3, 4, 5, 6): r(f'{n} {T[t]}: <26 30 34 38 42 46 >46', [d['ev'][z & (d['t'] == t) & (g == k)].mean() if (z & (d['t'] == t) & (g == k)).sum() > 40 else np.nan for k in range(7)])
        r(f'{n} every type', [d['ev'][z & (g == k)].mean() for k in range(7)])
