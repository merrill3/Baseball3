# Writes this step's three rule files from 4b8's build rule: rule.json (both layers), rule-w.json (misses alone), rule-f.json (fouls alone).   python3 mkrule9.py     from the repo's root
#   Changed in the old lines: the four averages read as % of the engine before 4b8 become points (half of that engine's, on 4b8's judge seeds); run values by type and hit batters are printed (the brief). "Today" is 4b8's engine everywhere.
import json, os
H = os.path.dirname(os.path.abspath(__file__)); O = json.load(open(H + '/../r24-04b8/build/rule.json')); N = json.load(open(H + '/noise9.json')); Y = [2024, 2025]; D = 'tools/lib/audit/r24-04b9'; no = [None, None]
OLD = {'t1 mean': 4.50, 't2 mean': 3.08, 't3 mean': 5.26, 'm mean': 1.33}; SH = ['SWING.noStrike', 'SWING.oneStrike', 'SWING.twoStrike']; RE = ['TYPE.%s.reach' % t for t in 'FF SI FC SL ST CU CH FS'.split()]; W9, F9 = ['SWING.missAt'], ['SWING.fairShare']
def make(name, title, w, f):
    L = []
    def add(i, kind, what, band, **k): L.append(dict(id=i, kind=kind, what=what, read='reader', seasons='judge', band=band, **k))
    lim = lambda k, j, i: dict(mlb=0, no_farther=round(max(3 * N[k]['se24'][j][i], N[k]['mlb'][j][i]), 2), or_within=1)
    for g, k, j, word, lev, on in (('1 miss', 'place', 0, 'misses a swing', W9, w), ('2 foul', 'type', 1, 'fouls, share of contact', F9, f), ('2 play', 'type', 2, 'balls in play a swing', F9 + W9, f), ('3 foul', 'strikes', 1, 'fouls, share of contact', F9, f), ('3 play', 'strikes', 2, 'balls in play a swing', F9 + SH, f)):
        at = "less MLB's at the same places, counts and types"
        hold = on or g == '1 miss'       # fouls alone must not push a place away; misses alone move what fouls are a share of, so there the foul lines are printed
        add(g + ' mean', 'gate' if on else 'read', f'{word}, by {k}, {at}: the average gap (weighted by MLB), % of today\'s on the same seeds', [0, 60 if g == '2 play' else 50] if on else no, **(dict(lever=lev, mlb=dict(value=0, seasons=Y), off=60) if on else {}))
        for i, c in enumerate(N[k]['names']): c2 = c + ' strikes' if k == 'strikes' else c; add(f'{g} {c}', 'gate' if hold else 'read', f'{word}, {c2}, {at}, points without the sign: no farther than today beyond noise', lim(k, j, i) if hold else no, **(dict(lever=lev, mlb=dict(value=0, seasons=Y), off=6) if hold else {}))
    for t in ('SI', 'FC'):              # the architect's guard; it is printed instead of stopping the step only if it alone can't hold with the two chase numbers
        i = N['type']['names'].index(t + ' off'); add(f'1 off {t}', 'guard', f"misses a swing, {t} off the zone, less MLB's at the same places and counts, points without the sign: no farther than today beyond noise (the architect, Dec 24, 2026)", lim('type', 0, i), lever=[f'TYPE.{t}.chase'], mlb=dict(value=0, seasons=Y), off=6)
    n = 0
    for l in O['lines']:
        l = json.loads(json.dumps(l)); i = l['id']
        if i in OLD: l['band'] = [0, round(OLD[i] / 2, 2)]; l['what'] = l['what'].split(', as %')[0] + ', points: at most half of what the engine before 4b8 had (on 281-304)'; l['off'] = round(OLD[i], 1); n += 1
        if i[:2] == 'v ' or i == 'g HBP%': l = {k: v for k, v in l.items() if k in ('id', 'what', 'read', 'seasons', 'digits')}; l.update(kind='read', band=no); l['what'] += '; printed only in 4b9 (the brief)'; n += 1
        if l.get('id') == 'g ladders': l['script'] = 'tools/lib/audit/r24-04/ladders.sh . OUT; node tools/lib/audit/r24-04b8/build/ladders.js OUT'
        L.append(l)
    assert n == 13
    for g, k in (('1 miss', 'place'), ('2 foul', 'type'), ('2 play', 'type'), ('3 foul', 'strikes'), ('3 play', 'strikes'), ('r9 foul', 'place'), ('r9 miss', 'type')): add(f'r {g} mean, points', 'read', 'the average gap, points; printed only', no); [add(f'r {g} {c}, signed', 'read', 'ours less MLB; printed only', no) for c in N[k]['names']]
    lev = dict(O['levers']); lev.update({'SWING.missAt': {'new': True, 'for': "feet each edge moves for a miss (inside, outside, up, low) and the corners' radius"}, 'SWING.fairShare': {'new': True, 'for': 'the fair core by type, with two strikes, and narrowing off the plate for every type (the fifth number: the architect, Dec 24, 2026, because fouls of contact rise 9 to 15 points off the zone in MLB and 7 to 12 in ours)'}}); lev.update({f'TYPE.{t}.lift': {'new': True, 'for': 'ground balls: one number in degrees for the six types together, only back to today (the architect, Dec 24, 2026: fewer low pitches are put in play, and the brief held still a number its own change moves)'} for t in ('FC', 'SL', 'ST', 'CU', 'CH', 'FS')})
    used = {x for l in L if 'lever' in l for x in ([l['lever']] if isinstance(l['lever'], str) else l['lever'])}
    R = dict(O); R.update(step='r24-04b9', title=title, note=f"{D}/plan.md. 4b8's 260 lines as mkrule9.py's head says, and this step's gates. $HEAD is a copy of today's engine (gametest checksum 2f46565d). The script guards belong to the build.", levers=lev, seeds=dict(fit='104-115', judge='329-352', reserved='79-90, 97-99, 353-376'), seasons=dict(dir=D + '/out/seasons', fit=dict(head='today', build='point'), judge=dict(head='jhead', build='jbuild')), reader=f'python3 {D}/reader9.py', lines='@')
    s = json.dumps(R, indent=1).replace('"lines": "@"', '"lines": [\n' + ',\n'.join('  ' + json.dumps(l, ensure_ascii=False) for l in L) + '\n ]') + '\n'; json.loads(s); open(f'{H}/{name}.json', 'w').write(s); j = [l for l in L if l.get('band') and l['band'] != no]; print(name, len(L), 'lines,', len(j), 'judged from seasons,', sum(l['id'][0] in '123' and l['id'][1:6] in (' miss', ' foul', ' play') for l in j), "of them this step's")
make('rule', 'Misses by place and fouls by type: the trial, both layers', True, True); make('rule-w', 'Misses by place alone', True, False); make('rule-f', 'Fouls by type alone', False, True)
