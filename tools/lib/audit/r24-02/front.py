# The numbers steps 3, 4 and 4b would use, each with its seasons (2021-26 where steady, else 2024-26). python3 -I front.py (reads out/*.json)
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import OUT, T
J = {n: json.load(open(f'{OUT}/{n}.json')) for n in ('part1','part2','part3','part4','part5','checks')}
def pick(e):
    k = '2021-26' if e['sort']['class'] == 'steady' else '2024-26'
    return k, e[k]
def v(e, d=1, inner=None):
    k, c = pick(e)
    if inner: c = c[inner]
    return f"{c['est']:.{d}f}" + ('*' if k == '2021-26' else ''), k, c
def iv(c, d=1): return f"{c['est']:.{d}f} [{c['lo']:.{d}f}, {c['hi']:.{d}f}] n={c['n']}"
res, L = {}, ['Numbers to use. A star means all six seasons (the number held still); no star means 2024-26. Intervals: 95 % over pitchers.', '']

L.append('STEP 3. Pitches owned (mean at 3 %)')
for r in ('SP','RP'):
    k, c = pick(J['part1']['sizes'][f'{r}|3|mean'])
    dist = []
    for s in range(2, 8):
        dist.append(f"{s}: " + v(J['part1']['sizes'][f'{r}|3|{s}'])[0])
    L.append(f'  {r} {iv(c, 2)} ({k}); % with ' + ', '.join(dist))
L.append('  Ownership, % (role and hand)          FF     SI     FC     SL     ST     CU     CH     FS')
own = {}
for r in ('SP','RP'):
    for h in ('R','L'):
        row = []
        for t in T:
            e = J['part1']['own'][f'{r}|{h}|{t}|3']; s, k, c = v(e); row.append(f'{s:>6s}')
            own[f'{r}|{h}|{t}'] = {**c, 'seasons': k}
        L.append(f'    {r} {h} (n {J["part1"]["own"][f"{r}|{h}|FF|3"]["2024-26"]["n"]} in 2024-26)'.ljust(38) + ' '.join(row))
res['ownership'] = own
for r in ('SP','RP'):
    L.append(f'  {r} use of 1st..6th pitch, %: ' + ', '.join(v(J['part3'][f'{r}|all|{i}'])[0] for i in range(1, 7)))

L.append('  Shape (only the types where shape beat role and hand on 2026). Per 1 SD; SD and ride line in part2.txt (all-six scale).')
info = J['part2']['features']['all six (coefficient scale)']
L.append(f"    mean/SD: speed {info['mean'][0]:.1f}/{info['sd'][0]:.2f} mph, arm {info['mean'][1]:.1f}/{info['sd'][1]:.1f} deg, spin {info['mean'][2]:.0f}/{info['sd'][2]:.0f} rpm, ride-for-arm 0/{info['sd'][3]:.2f} in (ride = FF induced break - ({info['ride_line']['intercept_in']} + {info['ride_line']['slope_in_per_deg']} x arm angle))")
shape = {}
for kind, types in (('own', [t for t in T if J['part2']['oos'][f'fit 2024-25, read 2026|{t}|own|3']['better']]),
                    ('use', [t for t in T if J['part2']['oos'][f'fit 2024-25, read 2026|{t}|use|3']['better']])):
    for t in types:
        row = []
        for name in ('level','reliever','left','left reliever','speed','arm','spin','ride'):
            e = J['part2']['coef'].get(f'{t}|{kind}|{name}')
            if e is None: continue
            s, k, c = v(e, 2); row.append(f'{name} {s}'); shape[f'{t}|{kind}|{name}'] = {**c, 'seasons': k}
        g = J['part2']['oos'][f'fit 2024-25, read 2026|{t}|{kind}|3']
        L.append(f"    {kind} {t} ({'log odds' if kind == 'own' else 'log of share'}; loss -{g['pct_of_base_loss']} % on 2026): " + ', '.join(row))
res['shape'] = shape
L.append('  By role and hand only: owning FF, FC, CU, CH; use FC, SL, ST, CU, FS.')

counts = [f'{b}-{s}' for b in range(4) for s in range(3)]
L.append('\nSTEP 4. Use in the cell / the pitcher\'s own season use (a table; side + count added is not enough)')
L.append('             ' + ' '.join(f'{c:>6s}' for c in counts))
ratio = {}
for t in T:
    for s in ('same','opp'):
        row = []
        for c in counts:
            e = J['part4']['ratio'][f'{t}|{s}|{c}']; k, x = pick(e); r = math.exp(x['logratio']['est'])
            ratio[f'{t}|{s}|{c}'] = {'ratio': round(r, 3), 'lo': round(math.exp(x['logratio']['lo']), 3), 'hi': round(math.exp(x['logratio']['hi']), 3), 'n': x['logratio']['n'], 'seasons': k}
            row.append(f'{r:5.2f}' + ('*' if k == '2021-26' else ' '))
        L.append(f'  {t} {s:4s}     ' + ' '.join(row))
res['choice_ratio'] = ratio
L.append('  Then re-sum to 1 over the pitcher\'s arsenal. Cell n is 2,000 or more in every pooled cell (part4.json).')
L.append('  With side and count held, points of use (condition less base):')
for key, label in (('risp','runner in scoring position'), ('tto2','2nd time through (starters)'), ('tto3','3rd+ time (starters)'), ('again','same type as the pitch before')):
    row = []
    for t in T + ['fastballs (FF SI FC)']:
        e = J['part4']['conditions'].get(f'{key}|{t}')
        if e: row.append(f"{t.split()[0]} {v(e)[0]}")
    L.append(f'    {label}: ' + ', '.join(row))
e = J['checks']['fastball_drop']['runner in scoring position, side and count held (against bases empty)']; k, c = pick(e)
L.append(f"    fastballs with a runner in scoring position against bases empty (spec.md 52's measure): {iv(c, 2)} ({k})")

L.append('\nSTEP 4b. Aim: x inches to the arm side / spread; height in the zone (0-1) / spread; shares heart-shadow-chase-waste %. Zone as recorded.')
aim = {}
for t in T:
    for s in ('same','opp'):
        for g in ('ahead','even','behind','two strikes','3-0'):
            e = J['part5']['cells'][f'recorded|{t}|{s}|{g}']
            cellv = {}
            for m in ('x_mean','x_sd','h_mean','h_sd','heart','shadow','chase','waste'):
                k, c = pick(e[m]); cellv[m] = {**c, 'seasons': k}
            aim[f'{t}|{s}|{g}'] = cellv
            f = lambda m, d: f"{cellv[m]['est']:.{d}f}" + ('*' if cellv[m]['seasons'] == '2021-26' else '')
            L.append(f"  {t} {s:4s} {g:11s} x {f('x_mean',1)}/{f('x_sd',1)}  h {f('h_mean',2)}/{f('h_sd',2)}  {f('heart',0)}-{f('shadow',0)}-{f('chase',0)}-{f('waste',0)}  n {cellv['x_mean']['n']}" + ('  THIN' if cellv['x_mean']['n'] < 500 else ''))
res['aim'] = aim
with open(f'{OUT}/front.json', 'w') as fh: json.dump(res, fh, separators=(',', ':'))
with open(f'{OUT}/front.txt', 'w') as fh: fh.write('\n'.join(L) + '\n')
