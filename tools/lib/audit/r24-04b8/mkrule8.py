# Writes rule.json: this step's gates and guards, then 4b5's lines as they stand, with the few changes plan.md part 2 names.   python3 mkrule8.py
import json, os
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: json.load(open(f'{H}/{f}')); D = 'tools/lib/audit/r24-04b8'; O, N, M, G = rd('../r24-04b5/rule.json'), rd('noise8.json'), rd('mlb8.json')['2024-25'], rd('targets.json'); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; L = []; Y = [2024, 2025]
def add(i, kind, what, band, **k): L.append(dict(id=i, kind=kind, what=what, read=k.pop('read', 'reader'), seasons='judge', band=band, **k))
Q = {'t1': ('swings off the zone', 'off'), 't2': ('swings in the zone', 'in'), 't3': ('swings off the zone with two strikes', 'off2')}; LV = ['CPU.swing.type']; AT = " less those of MLB's hitters at the same places, counts and types"
for i, (w, k) in Q.items(): add(i + ' mean', 'gate', f"{w} by type{AT}: the average miss over the 8 types (weighted by MLB's pitches), as % of today's on the same seeds", [0, 50], lever=LV, mlb=dict(value=0, seasons=Y), off=60)
add('t3 sinkers', 'gate', 'sinkers alone: ' + Q['t3'][0] + AT + ', points', [0, 3], lever=LV, mlb=dict(value=0, seasons=Y), off=6)
for i, (w, k) in Q.items():
    for j, t in enumerate(T): add(f'{i} {t}', 'guard', f"{w}, {t}{AT}, points without the sign: no farther than today beyond noise", dict(mlb=0, no_farther=N[k][j]), mlb=dict(value=0, seasons=Y))
WHY = "swings can't close it: with every type's swings at MLB's, sinkers give 0.35 back and changeups, sliders and four-seamers take as much; the rest is the umpire, ruled to be 2025's (481c)"
add('k looking', 'gate', 'strikeouts looking, % of batters (MLB without bunts and intentional walks): no farther than today beyond noise', dict(mlb=M['looking'], no_farther=.1), reason=WHY, mlb=dict(value=M['looking'], seasons=Y), off=.4)
add('k swinging', 'gate', 'strikeouts swinging, the same', dict(mlb=M['swinging'], no_farther=N['swinging']), lever=[f'TYPE.{t}.reach' for t in T], mlb=dict(value=M['swinging'], seasons=Y), off=1.5)
add('k together', 'gate', 'all strikeouts, the same', dict(mlb=M['together'], no_farther=N['together']), lever=[f'TYPE.{t}.reach' for t in T], mlb=dict(value=M['together'], seasons=Y), off=1.5)
old = [round((N['old today'][i] + N['old jhead'][i]) / 4, 2) for i in (0, 1)]  # half the average miss of the engine before 4b5: what 4b5's "50 %" was
RV = {t: N['rv'][t][1] for t in T}; OLDW = {}
for l in O['lines']:
    l = json.loads(json.dumps(l)); i = l['id']
    if i == '3 mean': l.update(what="called strikes on takes by count, the average miss, points: at most half the miss of the engine before 4b5 (4b5's own gate, in points)", band=[0, old[0]], off=2)
    elif i == '4 mean': l.update(what="swings by count, the same", band=[0, old[1]], off=2.5)
    elif i[:2] in ('3 ', '4 ') and isinstance(l.get('band'), dict) and l['band'].get('mlb') == 0: l['band']['or_within'] = 1; l['what'] = l['what'].replace('beyond noise', 'beyond noise, or within a point')
    elif i.startswith('g whiff ') and i[8:] in T: t = i[8:]; w = l['band'].get('head') if isinstance(l['band'], dict) else 1.03; l.update(what=f"whiffs a swing, {t}, against MLB's (the brief)", band=dict(mlb=G['whiff'][t], no_farther=round(w / 2, 2)), mlb=dict(value=G['whiff'][t], seasons='2024-2026'))
    if 'note' not in l and i in ('r 3 mean, points', 'r 4 mean, points'): continue
    if l.get('lever') == ['CPU.swing.line', 'CPU.swing.take']: pass
    if i == 'r looking': l['kind'] = 'read'
    L.append(l)
for t in T: add('v ' + t, 'guard', f'run value a 100 pitches, {t}: outside MLB\'s seasons no farther than today' + (' at all' if t == 'CH' else ' beyond noise'), dict(mlb=[round(x, 3) for x in G['run value'][t]], no_farther=0 if t == 'CH' else round(max(.05, RV[t]), 3)), read=f'types/{t}/rv100', mlb=dict(value=round(sum(G['run value'][t]) / 2, 3), seasons='2021-2026'), digits=3)
add('s chase', 'guard', 'how far apart hitters are in chase, points (chance out)', dict(mlb=M['chase sd'], no_farther=.25), mlb=dict(value=M['chase sd'], seasons=Y)); add('s K', 'guard', 'the same for strikeouts', dict(mlb=M['K sd'], no_farther=N['K sd']), mlb=dict(value=M['K sd'], seasons=Y))
add('w Discipline', 'guard', "what a standard deviation of Discipline is worth, thousandths of wOBA, build less today's: no less beyond noise", [-1.48, None])
no = [None, None]
for i, w in (('t1', 'off the zone'), ('t2', 'in it'), ('t3', 'off it, two strikes')):
    add(f'r {i} mean, points', 'read', f'average miss by type {w}, points; printed only', no); [add(f'r {i} {t}, signed', 'read', f'{t} {w}, ours less MLB; printed only', no) for t in T]
for t in T: add(f'r in two {t}', 'read', f'{t} in the zone with two strikes, ours less MLB; printed only', no)
add('r Discipline', 'read', 'worth of Discipline; printed only', no); add('r Command', 'read', 'worth of Command; printed only', no)
R = {k: O[k] for k in ('schema',)}; lev = dict(O['levers']); lev['CPU.swing.type'] = {'new': True, 'for': "by type: feet his line moves out (lean), another step with two strikes (two; sinkers only), and the odds of taking all the way x this (take)"}; [lev.__setitem__(f'TYPE.{t}.reach', 'whiffs by type') for t in T]
used = set(x for l in L for x in ([l['lever']] if isinstance(l.get('lever'), str) else l.get('lever') or [])); lev = {k: v for k, v in lev.items() if k in used}
R.update(step='r24-04b8', title='Swings by pitch type: the trial', note="plan.md is the plan it was written from. The judge seeds are the trial's one read; the build's judge keeps 281-304. $HEAD is a copy of today's engine, 41a7cf741c53 (salted). The script guards belong to the build.", levers=lev, seeds=dict(fit='104-109', judge='269-280', reserved='79-90, 97-99, 122-127, 281-304'), seasons=dict(dir=D + '/out/seasons', fit=dict(head='today', build='point'), judge=dict(head='jhead', build='jbuild')), reader=f'python3 {D}/reader8.py', sums=O['sums'], lines='@')
s = json.dumps(R, indent=1).replace('"lines": "@"', '"lines": [\n' + ',\n'.join('  ' + json.dumps(l, ensure_ascii=False) for l in L) + '\n ]') + '\n'; json.loads(s); open(H + '/rule.json', 'w').write(s); c = lambda k: sum(l['kind'] == k for l in L); print(len(L), 'lines:', c('gate'), 'gates,', c('guard'), 'guards,', c('read'), 'printed; 4b5 averages', old)
