# The checks before any new number (fork.md). python3 -I checks.py WORK_DIR
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
d = load(sys.argv[1])
res, L = {}, ['Checks against this repository\'s earlier numbers (2024-26, the earlier definitions)']

# 1. sizes: the earlier role is "a pitched first inning in half of the games" (r24b/arsenal-sizes.py)
r = d[d.y >= 2024]
g = r.groupby(['y','pitcher']).game_pk.nunique(); s = r[r.inning == 1].groupby(['y','pitcher']).game_pk.nunique()
q = qualified(r)
early = (s.reindex(q.index).fillna(0) / g.reindex(q.index) >= 0.5)
for name, m in (('SP', early), ('RP', ~early)):
    for cut in (0.03, 0.05):
        k = (q.loc[m, T] >= cut).sum(axis=1)
        res[f'size_{name}_{int(cut*100)}'] = {'mean': round(float(k.mean()), 3), 'n': int(len(k))}
        L.append(f'  {name} at {int(cut*100)} %: {k.mean():.2f} pitches, n={len(k)}')
L.append('  earlier: starters 4.91, relievers 3.88 (state 443). The earlier script itself, run on the same files, gives 4.91 and 3.88; here the screwball (SC) is left out as the packet says, which is the whole 0.01 for relievers.')
# 2. changeups and sinkers by side (r24b/mix.py: every pitch)
for t, want in (('CH', (4.4, 15.5)), ('SI', (21.8, 11.6))):
    a = [100 * (r[r.side == k].t == T.index(t)).mean() for k in (0, 1)]
    res[f'side_{t}'] = {'same': round(a[0], 2), 'opp': round(a[1], 2), 'n': [int((r.side == k).sum()) for k in (0, 1)]}
    L.append(f'  {t}: same side {a[0]:.1f}, opposite {a[1]:.1f} (earlier {want[0]} and {want[1]})')

# 3. the fastball drop with runners on: X3's two numbers again, then with side held too
B = Boot(d.pitcher.unique())
bf = d.groupby(['y','pitcher']).pa.sum()
eligible = bf[bf >= 250].index
e = d[pd.MultiIndex.from_frame(d[['y','pitcher']]).isin(eligible)].copy()
e['fb'] = (e.t <= 2).astype(np.int8)
def drop(mask_on, mask_base, side):
    """within pitcher and cell, fastball share with the condition less the base, weighted n1*n0/(n1+n0), in points."""
    keys = ['y','pitcher','balls','strikes'] + (['side'] if side else [])
    a = e[mask_on].groupby(keys).fb.agg(['size','sum']); b = e[mask_base].groupby(keys).fb.agg(['size','sum'])
    j = a.join(b, how='inner', lsuffix='1', rsuffix='0')
    w = j['size1'] * j['size0'] / (j['size1'] + j['size0'])
    v = pd.DataFrame({'num': w * (j['sum1'] / j['size1'] - j['sum0'] / j['size0']), 'den': w, 'n': j['size1']}).groupby(['y','pitcher']).sum()
    ys = v.index.get_level_values(0).values; ps = v.index.get_level_values(1).values
    def boot(years):
        S = B.sums(ps, ys, v.values, years); return ratio(S, 0, 1)
    n = lambda years: int(v.values[np.isin(ys, years), 2].sum())
    return number(boot, n, 'use', scale=100)
empty = e.on == 0
rows = {'any runner on, count held (ledger G-STRETCH)': drop(e.on == 1, empty, False),
        'runner in scoring position, count held (spec.md 52)': drop(e.risp == 1, empty, False),
        'runner on first only, count held': drop((e.on == 1) & (e.risp == 0), empty, False),
        'any runner on, side and count held': drop(e.on == 1, empty, True),
        'runner in scoring position, side and count held (against bases empty)': drop(e.risp == 1, empty, True),
        'runner in scoring position, side and count held (against no runner in scoring position)': drop(e.risp == 1, e.risp == 0, True),
        'runner on first only, side and count held': drop((e.on == 1) & (e.risp == 0), empty, True)}
res['fastball_drop'] = rows
L.append('\nFastball (FF SI FC) share, points; within pitcher-season of 250+ batters faced; condition less bases empty')
for k, v in rows.items():
    L.append(f'  {k}')
    L.append('     ' + ' | '.join(f'{y} {fmt(v[y], 2)}' for y in ('2025','2024-26','2021-23','2021-26')) + f"  -> {v['sort']['class']}")
save('checks', res, '\n'.join(L) + '\n')
