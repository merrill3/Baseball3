# Parts 1 (arsenals) and 3 (rank). python3 -I parts13.py WORK_DIR
import sys, os, itertools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
d = load(sys.argv[1], ['y','pitcher','t','start','hand'])
q = qualified(d); B = Boot(d.pitcher.unique())
ys = q.index.get_level_values(0).values; ps = q.index.get_level_values(1).values
sh = q[T].values; role = q.role.values; hand = q.hand.values
ROLES = {'SP': role == 0, 'RP': role == 1}
HANDS = {'all': np.ones(len(q), bool), 'R': hand == 0, 'L': hand == 1}

def mean_of(mask, val, unit=None, scale=1, digits=3):
    """mean of val over the pitcher-seasons in mask."""
    v = np.column_stack([np.where(mask, val, 0), mask.astype(float)])
    def boot(y):
        S = B.sums(ps, ys, v, y); return ratio(S, 0, 1)
    n = lambda y: int((mask & np.isin(ys, y)).sum())
    out = number(boot, n, unit, scale, digits)
    for k in SETS:
        if out[k]['n'] < 30: out[k]['thin'] = True
    return out

P1 = {'sizes': {}, 'own': {}, 'pairs': {}}
for cut in (3, 5):
    has = sh >= cut / 100; k = has.sum(axis=1)
    for r, rm in ROLES.items():
        P1['sizes'][f'{r}|{cut}|mean'] = mean_of(rm, k.astype(float))
        for s in range(1, 9):
            P1['sizes'][f'{r}|{cut}|{s}'] = mean_of(rm, (k == s).astype(float), None, 100, 2)
        for h, hm in HANDS.items():
            for i, t in enumerate(T):
                P1['own'][f'{r}|{h}|{t}|{cut}'] = mean_of(rm & hm, has[:, i].astype(float), None, 100, 2)
        # pairs: observed share owning both, against the product of the two shares
        for i, j in itertools.combinations(range(8), 2):
            v = np.column_stack([rm & has[:, i] & has[:, j], rm & has[:, i], rm & has[:, j], rm]).astype(float)
            S = {k_: B.sums(ps, ys, v, y) for k_, y in SETS.items()}
            with np.errstate(all='ignore'):
                obs = {k_: x[:, 0] / x[:, 3] for k_, x in S.items()}
                exp = {k_: x[:, 1] * x[:, 2] / x[:, 3] ** 2 for k_, x in S.items()}
                lift = {k_: obs[k_] / exp[k_] for k_ in SETS}
            n = {k_: int((rm & np.isin(ys, y)).sum()) for k_, y in SETS.items()}
            P1['pairs'][f'{r}|{T[i]}+{T[j]}|{cut}'] = {
                **{k_: {'obs': cell(obs[k_], n[k_], 100, 2), 'indep': round(float(exp[k_][0] * 100), 2), 'lift': cell(lift[k_], n[k_], 1, 2)} for k_ in SETS},
                'sort': steady(lift)}

def txt1():
    L = ['Part 1: arsenals. Pitcher-seasons of 300+ pitches; owns = 3 % or more (5 % beside). Role by outing. Shares in %, [95 % over pitchers].']
    for cut in (3, 5):
        L.append(f'\nSizes at {cut} % (mean; then % with 1..7 pitches)')
        for r in ROLES:
            m = P1['sizes'][f'{r}|{cut}|mean']
            L.append(f"  {r}: " + ' | '.join(f"{k} {fmt(m[k], 2)}" for k in ('2024-26','2021-23','2021-26')) + f"  -> {m['sort']['class']}")
            for k in ('2024-26','2021-26'):
                L.append(f"     {k}: " + ', '.join(f"{s}: {P1['sizes'][f'{r}|{cut}|{s}'][k]['est']:.1f}" for s in range(1, 8)))
    for cut in (3, 5):
        L.append(f'\nOwnership at {cut} %: 2024-26 | 2021-23 | sort')
        for r in ROLES:
            for h in HANDS:
                L.append(f'  {r} {h}')
                for t in T:
                    c = P1['own'][f'{r}|{h}|{t}|{cut}']
                    L.append(f"    {t}: {fmt(c['2024-26'])} | {fmt(c['2021-23'])} -> {c['sort']['class']}")
    L.append('\nPairs owned together at 3 %, 2024-26: observed % / independence % / lift [95 %]; only lifts whose interval leaves 1 out')
    for r in ROLES:
        L.append(f'  {r}')
        for i, j in itertools.combinations(range(8), 2):
            c = P1['pairs'][f'{r}|{T[i]}+{T[j]}|3']; x = c['2024-26']; l = x['lift']
            if l['lo'] is not None and (l['lo'] > 1 or l['hi'] < 1):
                L.append(f"    {T[i]}+{T[j]}: {x['obs']['est']:.1f} / {x['indep']:.1f} / {l['est']:.2f} [{l['lo']:.2f}, {l['hi']:.2f}] n={l['n']} -> {c['sort']['class']}")
    return '\n'.join(L) + '\n'

# part 3: use of the 1st..6th pitch
srt = -np.sort(-sh, axis=1)
P3 = {}
size3 = (sh >= 0.03).sum(axis=1)
for r, rm in ROLES.items():
    for k in range(6):
        P3[f'{r}|all|{k+1}'] = mean_of(rm, srt[:, k], 'use', 100, 2)
    for s in range(2, 7):
        for k in range(s):
            P3[f'{r}|{s}|{k+1}'] = mean_of(rm & (size3 == s), srt[:, k], 'use', 100, 2)
L = ['Part 3: mean use of a pitcher\'s 1st to 6th most used pitch, % (zero where not thrown).']
for r in ROLES:
    for k in ('2024-26','2021-23','2021-26'):
        L.append(f"  {r} {k}: " + ', '.join(f"{P3[f'{r}|all|{i}'][k]['est']:.1f}" for i in range(1, 7)) + f"   n={P3[f'{r}|all|1'][k]['n']}")
    L.append(f"  {r} 2024-26 intervals: " + '; '.join(f"#{i} {fmt(P3[f'{r}|all|{i}']['2024-26'])}" for i in range(1, 7)))
    L.append(f"  {r} sort: " + ', '.join(f"#{i} {P3[f'{r}|all|{i}']['sort']['class']}" for i in range(1, 7)))
    L.append(f'  {r} by arsenal size at 3 % (2024-26):')
    for s in range(2, 7):
        L.append(f"     {s} pitches (n={P3[f'{r}|{s}|1']['2024-26']['n']}): " + ', '.join(f"{P3[f'{r}|{s}|{i}']['2024-26']['est']:.1f}" for i in range(1, s + 1))
                 + ('  THIN' if P3[f'{r}|{s}|1']['2024-26'].get('thin') else ''))
save('part1', P1, txt1()); save('part3', P3, '\n'.join(L) + '\n')
