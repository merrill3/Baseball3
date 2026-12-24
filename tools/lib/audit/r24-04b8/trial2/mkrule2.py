# Writes the second trial's rule.json from the first trial's: the five changes of the brief's last part, nothing else.   python3 mkrule2.py
import json, os
H = os.path.dirname(os.path.abspath(__file__)); O = json.load(open(H + '/../rule.json')); N = json.load(open(H + '/noise2.json')); D = 'tools/lib/audit/r24-04b8/trial2'; L = []; Y = [2024, 2025]; LV = ['SWING.oneStrike', 'SWING.twoStrike']; AT = " less those of MLB's hitters at the same places, counts and types"; W = ('no strikes', 'one strike', 'two strikes')
def add(i, kind, what, band, **k): L.append(dict(id=i, kind=kind, what=what, read='reader', seasons='judge', band=band, **k))
add('m mean', 'gate', f"misses a swing with no, one and two strikes{AT}: the average miss (weighted by MLB's swings), as % of today's on the same seeds", [0, 50], lever=LV, mlb=dict(value=0, seasons=Y), off=60)
for k in range(3): add(f'm {k}', 'gate', f"misses a swing with {W[k]}{AT}, points without the sign: no farther than today beyond noise", dict(mlb=0, no_farther=N['misses'][k]), lever=LV if k else ['TYPE.FF.reach', 'TYPE.SI.reach'], mlb=dict(value=0, seasons=Y), off=3)
n = 0
for l in O['lines']:
    l = json.loads(json.dumps(l)); i = l['id']
    if i == 'g walk spread': l.update(band=[1.75, 2.76], what="the spread of BB % between pitchers of 100+ batters, chance taken out: from MLB's lowest season (1.83) less its noise to today's 2.55 and its old room"); n += 1
    elif i == 'g K% spread': l.update(band=N['K spread'], what="the spread of K % between pitchers of 100+ batters, chance taken out, drawn as the walk spread's: from MLB's lowest season (4.53) less its noise to today's and its old room"); n += 1
    elif i == '6 ground mean six': l['band']['no_farther'] = .12; n += 1
    elif i == 'k looking': l['band']['mlb'] = 5.15; l.pop('mlb'); l['what'] += ". MLB is 2025's, the year the umpire is set to"; n += 1
    elif i == 'k swinging': l['lever'] = l['lever'] + LV
    elif i == 'k together': l['lever'] = l['lever'] + LV
    L.append(l)
assert n == 4; no = [None, None]
add('r m mean, points', 'read', 'the average miss by strikes, points; printed only', no); [add(f'r m {k}, signed', 'read', f'misses with {W[k]}, ours less MLB; printed only', no) for k in range(3)]; [add(f'r m {b}-2, signed', 'read', f'misses at {b}-2, ours less MLB; printed only', no) for b in range(4)]
R = dict(O); lev = dict(O['levers']); lev['SWING.twoStrike'] = "the share of a hitter's spread with two strikes"; lev['SWING.oneStrike'] = {'new': True, 'for': 'the same with one strike (today 1)'}
R.update(title='Swings by pitch type and misses by strikes: the second trial', note="trial2/plan.md is the plan it was written from. The judge seeds are this trial's one read; the build's judge keeps 281-304. $HEAD is a copy of today's engine, 41a7cf741c53 (salted). The script guards belong to the build.", levers=lev, seeds=dict(fit='104-115', judge='305-328', reserved='79-90, 97-99, 281-304'), seasons=dict(dir=D + '/out/seasons', fit=dict(head='today', build='point'), judge=dict(head='jhead', build='jbuild')), reader=f'python3 {D}/reader2.py', lines='@')
s = json.dumps(R, indent=1).replace('"lines": "@"', '"lines": [\n' + ',\n'.join('  ' + json.dumps(l, ensure_ascii=False) for l in L) + '\n ]') + '\n'; json.loads(s); open(H + '/rule.json', 'w').write(s); c = lambda k: sum(l['kind'] == k for l in L); print(len(L), 'lines:', c('gate'), 'gates,', c('guard'), 'guards,', c('read'), 'printed')
