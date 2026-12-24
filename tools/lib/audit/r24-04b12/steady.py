# Is it steady? Exit speed of deep and front contact by year, MLB, four-seamers and changeups, and efficiency by type by year.
from lib12 import *
A = mlb(); A = sub(A, A['ip'] & A['comp'] & np.isfinite(A['ev'] + A['dep'] + A['la']))
for y in (2024, 2025, 2026):
    d = sub(A, A['y'] == y); print(y, 'efficiency x 100 by type', ' '.join('%.1f' % (100 * d['ef'][d['t'] == t].mean()) for t in range(8)), '| depth met', ' '.join('%.1f' % d['dep'][d['t'] == t].mean() for t in range(8)))
    for t in (0, 6): print('   %-13s' % NAME[t] + '; '.join('%s: deep (under 22 in) %.1f, middle %.1f, front (over 38) %.1f' % (n, *[d['ev'][(d['t'] == t) & (d['la'] >= a) & (d['la'] < b) & (d['dep'] >= p) & (d['dep'] < q)].mean() for p, q in ((-20, 22), (26, 34), (38, 90))]) for n, a, b in (('ground balls', -91, 10), ('flies', 25, 50))))
