# Writes rule.json: the gates of 04b5-join.md, then step 4b4's season lines as they stand (minus 4b's zone % lines, which gate 5 replaces) with MLB's years written down.   python3 mkrule.py
import json, os
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: json.load(open(f'{H}/{f}')); D = 'tools/lib/audit/r24-04b5'; O = rd('../r24-04b4/rule.json'); M, N, T2 = rd('mlb.json'), rd('noise.json'), rd('../r24-04b2/targets.json'); CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]; L = []; r2 = lambda v: round(v, 2)
U = ['PITCH.callRound', 'PITCH.callOut']; UC = ['PITCH.callBall', 'PITCH.callStrike']; E = ['CPU.swing.eyeRound', 'CPU.swing.eyeOut']; S = ['CPU.swing.line', 'CPU.swing.take']; Z = ['CPU.pitch.zone']; HELD = "its 97 aim numbers are frozen (481c), measured inside on seeds 104 to 109 (480b)"
def add(i, kind, what, band, read='reader', **k): L.append(dict(id=i, kind=kind, what=what, read=read, seasons='judge', band=band, **k))
W = {'1': ('called strikes on takes just off two edges', 2, [2025, 2026], U), '2': ('called strikes on takes just off one edge', 2.62, [2025, 2026], U), '3': ('called strikes on takes just inside a corner', 3.37, [2025], U), '4': ('swings just off two edges', 2, [2024, 2025], E), '5': ('swings just off one edge', 2, [2024, 2025], E), '6': ('swings just inside a corner', 2, [2024, 2025], E)}
for i, (w, b, y, l) in W.items(): add(i, 'gate', w + ": ours less MLB's at the same places, points", [-b, b], lever=l, mlb=dict(value=0, seasons=y), off=2 * b)
half = dict(lever=None, mlb=None, off=100)
add('3 mean', 'gate', "called strikes on takes by count, at the same places: the average miss over the 12 counts (weighted by MLB's takes), as % of today's on the same seeds", [0, 50], **{**half, 'lever': UC, 'mlb': dict(value=0, seasons=[2025])})
add('4 mean', 'gate', "swings by count, in the zone and off it, at the same places: the average miss over the 24 cells (weighted by MLB's pitches), as % of today's on the same seeds", [0, 50], **{**half, 'lever': S, 'mlb': dict(value=0, seasons=[2024, 2025])})
add('5 mean', 'gate', "zone % by count: the average miss over the 12 counts, points", [0, .35], lever=Z, mlb=dict(value=0, seasons=[2025]), off=1)
for i, c in enumerate(CNT):
    for k, w, y in (('3', 'called strikes on takes', [2025]), ('4 in', 'swings in the zone', [2024, 2025]), ('4 off', 'swings off it', [2024, 2025])): add(f'{k} {c}', 'guard', f"{w} at {c}: the miss from MLB at the same places without its sign, points: no farther than today beyond noise", dict(mlb=0, no_farther=N[k][i]), mlb=dict(value=0, seasons=y))
    b = 2.5 if c == '3-0' else 1.5; add(f'5 {c}', 'guard', f'zone % at {c}', [r2(M['zone'][i] - b), r2(M['zone'][i] + b)], mlb=dict(value=r2(M['zone'][i]), seasons=[2025], interval=[r2(M['zone'][i] - 1.96 * M['zone_se'][i]), r2(M['zone'][i] + 1.96 * M['zone_se'][i])]))
for i, w, b in (('place', "where pitches end up across the plate: the mean miss over 4b2's 80 cells, inches", 1), ('height', 'the same up and down', 1), ('chase+waste', 'the same for the share of chase and waste pitches, points', 2)): add('6 ' + i, 'gate', w, [0, b], reason=HELD, mlb=dict(value=0, seasons='2021-2026' if i == 'place' else [2024, 2025]), off=2 * b)
yrs = lambda s: [int(x) if len(x) == 4 else 2000 + int(x) for x in s.split('-')]; yr = lambda s: (lambda a: list(range(a[0], a[-1] + 1)))(yrs(s))
for t, v in T2['5 zone % behind by type'].items():
    if t != 'behind': add('6 behind ' + t, 'guard', f'zone % behind in the count, {t}', [r2(v['target'] - v['limit, points']), r2(v['target'] + v['limit, points'])], mlb=dict(value=v['target'], seasons=yr(v['seasons'])))
for t, v in T2['7 ground balls by type'].items():
    if len(t) == 2: add('6 ground ' + t, 'guard', f'ground balls, % of balls in play, {t}', dict(mlb=v['MLB'], no_farther=v['allowance']), read=f'types/{t}/ground', mlb=dict(value=v['MLB'], seasons=yr(v['seasons'])))
add('6 ground mean', 'guard', "the mean miss of ground balls over the eight types, by use", dict(mlb=0, no_farther=.1)); add('6 ground mean six', 'guard', 'the same without four-seamers and sinkers', dict(mlb=0, no_farther=.1))
for f in ('place', 'height'): add('6 cells ' + f, 'guard', f'no cell of 0.1 % of pitches or more ends over 1.0 in farther from MLB in {f} than today: the worst change, inches', [-99, 1])
Y = {'g runs': (4.44, '2022-2026'), 'g HR': (1.14, '2022-2026'), 'g K%': (22.54, [2024, 2025]), 'g BB%': (8.13, '2021-2025'), 'g HBP%': (1.12, '2021-2025'), 'g first pitch': (62.06, [2024, 2025]), 'g whiff ST': (31.66, '2024-2026'), 'g whiff SL': (33.13, '2024-2026')} | {f'g {r} #{k + 1}': (v, '2024-2026') for r, x in (('SP', (38.9, 25.3, 17.1)), ('RP', (46., 29.4, 15.1))) for k, v in enumerate(x)}
for l in O['lines']:
    l = dict(l)
    if l['id'][0] in '1234567' or l['id'].startswith('g4b '): continue
    b = l.get('band')
    if l['id'] in Y: l['mlb'] = dict(value=Y[l['id']][0], seasons=Y[l['id']][1])
    elif isinstance(b, dict) and 'mlb' in b and 'mlb' not in l: l['mlb'] = dict(value=b['mlb'], seasons='2024-2026')
    elif isinstance(b, dict) and 'head' in b: l['what'] = (l.get('what', l['id'][2:]) + "; beside today's engine, no MLB number")
    if l['id'] == 'g SP innings': l.update(what="starters' innings a start, against MLB's (481c)", band=dict(mlb=5.10, no_farther=.1), mlb=dict(value=5.10, seasons=[2025, 2026]))
    L.append(l)
add('g wild', 'guard', 'wild pitches and passed balls a team-game', dict(mlb=.34, no_farther=.03), mlb=dict(value=.34, seasons='2024-2026'), digits=3)
add('g first swings', 'guard', 'first-pitch swings, % of 0-0 pitches', dict(mlb=31.8, no_farther=1), read='count/swing/0', mlb=dict(value=31.8, seasons=[2024, 2025]))
no = [None, None]
for i, w in (('r 3 mean, points', "gate 3's average miss, points"), ('r 4 mean, points', "gate 4's average miss, points"), ('7a', "chase at the same places, ours less MLB's (4b4's gate; gate 4 covers it here)"), ('7b', "swings in the zone, the same"), ('r looking', 'strikeouts looking, % of strikeouts; MLB 23.7 in 2024, 23.1 in 2025'), ('r off two', 'pitches off two edges, % of pitches off the plate; MLB 21.2 (480b)')): add(i, 'read', w + '; printed only', no)
n = lambda s: dict(new=True, **{'for': s}); LV = {'PITCH.callRound': n("the umpire's corner radius, feet"), 'PITCH.callOut': n("the umpire's edge, feet outward"), 'PITCH.callBall': n('the same a ball'), 'PITCH.callStrike': n('the same a strike'), 'CPU.swing.eyeRound': n("the hitters' corner radius, feet"), 'CPU.swing.eyeOut': n('how far off they swing, feet outward'), 'CPU.swing.line': "the hitter's line by count", 'CPU.swing.take': 'the chance he takes all the way, by count', 'CPU.pitch.zone': 'targets in the zone, by count', 'TYPE.FF.reach': 'strikeouts, whiffs: one factor on all eight'}
R = dict(schema='b3-rule/1', step='r24-04b5', title='Aim, corners, swings and umpires by count, together: the trial', note="plan.md is the plan it was written from. The judge seeds are the trial's one read; the build's judge keeps 233-256. $HEAD is a kept copy of today's engine, 3c801410a96c. The script guards belong to the build and aren't in chance.", levers=LV, seeds=dict(fit='104-109', judge='257-268', reserved='79-90, 97-99, 122-127, 233-256'), seasons=dict(dir=D + '/out/seasons', fit=dict(head='today', build='point'), judge=dict(head='jhead', build='jbuild')), reader=f'python3 {D}/reader.py', sums=O['sums'], lines='@')
json.dump(R, open(H + '/rule.json', 'w'), indent=1); s = open(H + '/rule.json').read().replace('"lines": "@"', '"lines": [\n' + ',\n'.join('  ' + json.dumps(l, ensure_ascii=False) for l in L) + '\n ]') + '\n'; open(H + '/rule.json', 'w').write(s); json.loads(s)
c = lambda k: sum(l['kind'] == k for l in L); print(len(L), 'lines:', c('gate'), 'gates,', c('guard'), 'guards,', c('read'), 'printed;', sum(bool(l.get('mlb')) for l in L), 'with MLB years')
