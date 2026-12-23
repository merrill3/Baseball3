# Part 6: what holds still. Gathers the sorting of every number in parts 1 to 5. python3 -I part6.py  (reads out/*.json)
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import OUT, YEARS

def walk(o, path, found):
    if isinstance(o, dict):
        if isinstance(o.get('sort'), dict) and 'class' in o['sort']:
            found.append((path, o))
        for k, v in o.items():
            if k != 'sort': walk(v, path + [k], found)

def season_values(e):
    out = []
    for y in YEARS:
        c = e.get(str(y))
        if c is None: out.append(None); continue
        if 'est' not in c: c = c.get('obs') or c.get('lift') or c.get('logratio') or c.get('use')
        out.append(None if c is None else c.get('est'))
    return out

G = {'part 1: sizes': ('part1', 'sizes'), 'part 1: ownership': ('part1', 'own'), 'part 1: pairs (lift)': ('part1', 'pairs'), 'part 2: coefficients': ('part2', 'coef'),
     'part 3: rank shares': ('part3', None), 'part 4: cell ratios': ('part4', 'ratio'), 'part 4: side effect': ('part4', 'side'), 'part 4: count factors': ('part4', 'count'),
     'part 4: conditions': ('part4', 'conditions'), 'part 5: aim (recorded and fixed zone)': ('part5', 'cells'), 'checks: fastball drop': ('checks', 'fastball_drop')}
res, L = {}, ['Part 6: what holds still (2021-23 against 2024-26; fork.md 11). steady = within 2 standard errors (or under 0.5 points of use / 0.5 in).',
              'With this many numbers, about 1 in 20 that did not change will still be called moving by chance.', '',
              f"{'group':40s} {'numbers':>7s} {'steady':>7s} {'moving':>7s} {'2023':>5s} {'thin':>5s}"]
for name, (f, key) in G.items():
    o = json.load(open(f'{OUT}/{f}.json')); o = o if key is None else o[key]
    found = []; walk(o, [], found)
    cls = [e['sort']['class'] for _, e in found]
    res[name] = {'n': len(cls), **{c: cls.count(c) for c in ('steady', 'moving', 'step at 2023', 'too thin')},
                 'steps_at_2023': [{'key': ' '.join(p), 'by_season': season_values(e), **e['sort']} for p, e in found if e['sort']['class'] == 'step at 2023']}
    L.append(f"{name:40s} {len(cls):7d} {cls.count('steady'):7d} {cls.count('moving'):7d} {cls.count('step at 2023'):5d} {cls.count('too thin'):5d}")
L.append('\nThe step-at-2023 list, with each season 2021 to 2026. A step is measured; that the 2023 rules caused it is a hypothesis.')
for name, v in res.items():
    for s in v['steps_at_2023']:
        if name.startswith('part 5'): continue
        L.append(f"  {name} | {s['key']}: " + ', '.join('-' if x is None else f'{x:.2f}' for x in s['by_season']))
p5 = res['part 5: aim (recorded and fixed zone)']['steps_at_2023']
L.append(f'  part 5: {len(p5)} numbers, listed in part6.json')
o = json.load(open(f'{OUT}/part5.json'))['cells']
diff = [k for k in o if k.startswith('recorded|') for m in ('h_mean','h_sd','heart','shadow','chase','waste')
        if o[k][m]['sort']['class'] != o['fixed zone' + k[8:]][m]['sort']['class']]
res['aim_sorting_changed_by_fixed_zone'] = {'numbers': len(diff), 'of': 80 * 6}
L.append(f"\n2026's zone: the batter's zone as recorded changes definition in 2026. Using each batter's 2021-25 zone changes the sorting of {len(diff)} of the {80*6} height and zone numbers.")
with open(f'{OUT}/part6.json', 'w') as fh: json.dump(res, fh, separators=(',', ':'))
with open(f'{OUT}/part6.txt', 'w') as fh: fh.write('\n'.join(L) + '\n')
