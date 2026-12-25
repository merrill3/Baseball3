# The big test's rule, rewritten (state.md 501; brief docs/overhaul/r24/rule2.md): sorts the old rule's 499 lines and sets every limit from MLB's own seasons.   python3 mkrule2.py VALDIR     (VALDIR: M2021.json .. M2026.json of read2.py) -> rule2.json, sort.md
# How a limit is set (Claude's defaults). MLB's number = the mean of 2024, 2025 and 2026, each read by our own reader. s = how far a season sits from the true number:
#   gate  s = the larger of its chance (ten tenths of a season left out) and the spread of the three seasons; allowed KG s, at least 2 % of the number
#   guard s = its chance times how much more than chance its whole family moves between seasons (one line's three seasons are too few); allowed KU s, at least 3 % of the number (.3 of a point for a gap to MLB)
#   the guards allowed out, and the widest one: 1.25 of the most an MLB season has against the other two by these same limits
#   gaps (the average or the worst over types, a gap without a sign) are held on one side only: 1.25 of the widest MLB season against the other two
import sys, os, re, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); KG, KU, ONE = float(os.environ.get('KG', 2)), 2.5, 1.25; T = 'FF SI FC SL ST CU CH FS'.split(); Y = [2024, 2025, 2026]; OLD = [2021, 2022, 2023]
O = json.load(open(H + '/../r24-04b9j/rulej.json'))['lines']; V = {y: json.load(open(f'{sys.argv[1]}/M{y}.json')) for y in OLD + Y}
K4 = json.load(open(f'{sys.argv[1]}/k4.json'))
for y in V: V[y]['n runs'] = [round(v + .08, 4) for v in V[y]['n runs']]       # the last ball of an inning isn't seen: .08 a team-game against the official 4.53, 4.28, 4.62, 4.39, 4.45
PL = [l['id'][9:-8] for l in O if re.match(r'r 1 miss .*signed', l['id'])]; CO = [f'{b}-{s}' for b in range(4) for s in range(3)]
S12, S11 = 'steps 11 and 12 (the players)', 'R2.5c (prices)'
g = []; G = lambda i, what, keys, op, trade, **k: g.append(dict(id=i, kind='gate', what=what, keys=keys if isinstance(keys, list) else [keys], op=op, trades=trade, **k))
G('runs', 'runs a team-game', 'n runs', 'level', 'everything; walks and homers most'); G('homers', 'homers a team-game', 'g HR', 'level', "flies' carry, 110+ mph, launch"); G('strikeouts', '% of plate appearances', 'g K%', 'level', 'misses a swing, fouls with two strikes, walks'); G('walks', '% of plate appearances', 'g BB%', 'level', 'aim, chase, strikeouts'); G('BABIP', 'hits a ball in play', 'n babip', 'level', 'hits by kind of ball, doubles')
G('doubles', 'a team-game', 'n doubles', 'level', 'BABIP, liners, where balls go'); G('triples', 'a team-game', 'n triples', 'level', 'doubles, runners')
for k, t in (('grounders', 'infielders, choppers, pulled grounders'), ('liners', 'doubles, soft liners'), ('flies', 'homers, carry, outfielders'), ('popups', 'flies, sides')): G('hits on ' + k, 'in 1,000', 'n ' + k, 'level', 'BABIP; ' + t)
G('misses', '% of swings', 'g whiff', 'level', 'strikeouts, fouls')
for p in ('high, just off', 'high, just in', 'low, just off', 'low, just in'): G('misses ' + p, "points from MLB's hitters at the same places, counts and types", f'r 1 miss {p}, signed', 'level', "misses at the other end, four-seamers' launch, the uppercut")
G('four-seamers at the bottom', '% of swings missed just inside the low edge', 'j FF bottom in', 'level', "four-seamers' launch, misses up"); G('misses by height and type', 'the average gap', 'j misses', 'one', 'all misses')
two = lambda n, w, ks, t: (G(n + ', average', w + ', the average gap over the types', ks, 'mean', t), G(n + ', worst', w + ', the worst type', ks, 'worst', t))
two('misses by type', "points from MLB's hitters at the same places and counts, in the zone and off it", [f'r r9 miss {t} {k}, signed' for t in T for k in ('in', 'off')], 'strikeouts, whiffs by place'); two('chases by type', 'swings off the zone, the same', [f'r t1 {t}, signed' for t in T], 'walks, zone %'); two('swings in the zone by type', 'the same', [f'r t2 {t}, signed' for t in T], 'called strikes, strikeouts')
two('fouls by type', 'share of contact, the same', [f'r 2 foul {t} {k}, signed' for t in T for k in ('in', 'off')], 'balls in play, strikeouts'); two('run value by type', 'runs a 100 pitches, each less the mean', [f'j value {t}' for t in T], 'use, hangers, homers by type')
gk = {k: x['id'] for x in g for k in x['keys']}
# the sort: first match wins.  (pattern, class, the key that is read now, trades, later step or reason)
P = [(r'g HR$', 'gate', 'g HR', '', ''), (r'g (runs|BABIP)$', 'gate', None, '', ''), (r'g K%$|g BB%$|g whiff$|j FF bottom in|j misses$', 'gate', None, '', ''), (r'j value \w\w$|j value mean|j value worst', 'gate', None, '', ''),
 (r'j strikeouts|k together', 'drop', '', '', 'strikeouts again'), (r'k swinging|r looking', 'drop', '', '', 'strikeouts less those looking'), (r'k looking', 'recorded', None, 'strikeouts, the umpire', '4b11, inside 4c (called third strikes off the outside edge)'),
 (r'j worth|g worth|w Discipline|r Discipline|r Command', 'recorded', None, 'levels', S11 + "; the alarm of plan-review.md rings till then"), (r'g (ladders|time|save|tests|gametest|seasontest|boot-check)', 'script', '', '', 'no MLB number: against the engine of today'),
 (r'g K% spread|g walk spread|s chase|s K$', 'recorded', None, 'misses, aim', S12), (r'g RP busiest', 'recorded', None, "starters' innings", 'the bullpen pass (roster turnover, state.md 5011)'), (r'g wild|g HBP%|r off two', 'recorded', None, 'aim', '4b10 (inside pitches)'),
 (r'v \w\w$', 'drop', '', '', 'run value by type again, against another middle'), (r'j FF over CH|j order|j FF on top|j exit gap', 'drop', '', '', 'exit speed by type says it'), (r'j best FF launch', 'drop', '', '', 'j best launch FF says it'), (r'j rise (top|bottom), errors', 'drop', '', '', 'counts errors, so it grows with the seasons played; read in points instead'),
 (r'j (homers|pop-ups|launch|ground|spread|best launch) mean gap|6 ground mean', 'drop', '', '', 'its eight types are read'), (r'j high (in|off)', 'drop', '', '', 'the two gates of misses up say it'), (r'j in play', 'drop', '', '', 'what misses and fouls leave'), (r'j (fouls|side fouled)$', 'guard', None, 'misses, balls in play', ''),
 (r'(r )?[23] play', 'drop', '', '', 'what misses and fouls leave'), (r'1 miss mean|r9 miss mean|2 foul mean|3 foul mean|m mean|t[123] mean', 'drop', '', '', "a share of today's miss; read in points"), (r'r .* mean, points', 'drop', '', '', 'its parts are read'), (r'1 off (SI|FC)|t3 sinkers|7[ab]$', 'drop', '', '', 'read by type or by place already'),
 (r'([34]) mean|5 mean', 'drop', '', '', 'its twelve counts are read'), (r'(1 miss .*)', 'guard', 'r {}, signed', 'strikeouts, fouls', ''), (r'(2 foul \w\w \w+|3 foul \d|m \d|t[123] \w\w)', 'guard', 'r {}, signed', 'strikeouts, walks', ''), (r'(3|4 in|4 off) (\d-\d)$', 'guard', 's {} {}', 'walks, strikeouts', ''),
 (r'r .*signed|r in two', 'guard', None, 'strikeouts, walks', ''), (r'r9 ', 'guard', None, 'strikeouts, fouls', ''), (r'6 (place|height|chase|cells)|g4 1 table', 'guard', None, 'zone %, walks', ''), (r'[123]$', 'guard', None, 'walks, strikeouts', ''), (r'[456]$', 'guard', None, 'walks, strikeouts', ''), (r'5 \d-\d|6 behind', 'guard', None, 'walks, swings', ''),
 (r'j (homers|pop-ups|launch|exit|spread|best launch) \w\w|6 ground \w\w', 'guard', None, 'homers, hits by kind of ball', ''), (r'j ', 'guard', None, 'homers, misses up and down', ''), (r'g .*whiff', 'guard', None, 'strikeouts', ''), (r'g use|g4|g [SR]P #', 'guard', None, 'platoon edge, misses by type', ''), (r'.', 'guard', None, 'walks, strikeouts', '')]
fam = lambda k: re.sub(r'\b(FF|SI|FC|SL|ST|CU|CH|FS)\b', 'T', re.sub(r'\d-\d', 'C', k)) if not re.match(r'r (1 miss|r9 foul)', k) else k.split(' ')[1] + ' place'
FAM = {**{k: 'calls' for k in '123'}, **{k: 'swings' for k in '456'}, **{f'r m {x}, signed': 'm' for x in ['0', '1', '2', '0-2', '1-2', '2-2', '3-2']}, **{f'r 3 foul {x}, signed': '3 foul' for x in '012'}}
U = {}; sort = []
for l in O:
    i = l['id']; m = c = None
    for pat, c, key, trade, why in P:
        m = re.match(pat, i)
        if m: break
    k = i if key is None else key.format(*[x for x in m.groups() if x]) if key else ''
    if i in ('g runs', 'g BABIP'): k = {'g runs': 'n runs', 'g BABIP': 'n babip'}[i]
    if k in gk: c, why = 'gate', gk[k]
    elif c == 'gate': c, why = 'drop', 'its parts are gates'
    if c == 'guard' and k in U: c, k, why = 'drop', '', 'the same number as ' + U[k]['from']
    if c in ('guard', 'recorded') and k not in U: U[k] = dict(id=k, kind=c, what=l.get('what', '').split(':')[0][:110], keys=[k], op='level', trades=trade, **{'from': i}, **({'later': why} if c == 'recorded' else {}))
    sort.append((i, c, k, trade, why, l['kind'], l.get('judged')))
U['n choppers'] = dict(id='n choppers', kind='guard', what='hits on choppers under -20 degrees, in 1,000', keys=['n choppers'], op='level', trades='hits on grounders', **{'from': 'new'})
ONES = {'j fouls', 'j side fouled', '6 place', '6 height', '6 chase+waste', '6 cells place', '6 cells height', 'g4 1 table', 'g g4 1 table'}
for k in U:
    if k in ONES: U[k]['op'] = 'one'
num = lambda k, y, s=0: np.nan if V[y].get(k, [None])[0] is None else float(V[y][k][s] if s < len(V[y][k]) else np.nan)
def chance(k):                                                           # read on whole seasons only (rise, a hitter's best tenth): the slope's own error, or one season of ours (k4)
    if k.startswith('j rise') and 'errors' not in k: return float(np.sqrt(np.mean([(V[y][k][0] / V[y][k + ', errors'][0])**2 for y in Y])))
    c = float(np.sqrt(np.nanmean([.9 * np.sum((x - x.mean())**2) for x in [np.array([num(k, y, s) for s in range(1, 11)]) for y in Y]])))
    return c if c > 0 or not K4.get(k) or k.startswith('6 cells') else float(np.std([v for v in K4[k] if v is not None] or [0], ddof=1))
C = {k: chance(k) for k in {k for x in g + list(U.values()) for k in x['keys']}}; pts = lambda k: k.startswith(('r ', 's ')) and 'chase' not in k and 'zone' not in k and 'called' not in k and 'K%' not in k and 'off two' not in k or k in list('123456')
F = {k: FAM.get(k, fam(k)) for k in U}; cnt = {f: sum(v == f for v in F.values()) for f in F.values()}; F = {k: f if cnt[f] > 2 else 'alone' for k, f in F.items()}
def ratio(ys):                                                         # by family: how many times its chance a line moves between these seasons
    r = {}
    for k, f in F.items():
        v = np.array([num(k, y) for y in ys])
        if C[k] > 0 and np.isfinite(v).all(): r.setdefault(f, []).append(v.var(ddof=1) / C[k]**2)
    return {f: max(1., float(np.sqrt(np.mean(v)))) for f, v in r.items()}
def limit(x, ys, rho):                                                 # (MLB's number, allowed) from these seasons
    k = x['keys'][0]
    if x['op'] in ('one', 'mean', 'worst'): return None
    v = np.array([num(k, y) for y in ys]); mu = float(v.mean())
    if x['kind'] == 'gate': s = max(C[k], float(v.std(ddof=1))); return mu, max(KG * s, .3 if pts(k) else .02 * abs(mu)), s
    s = C[k] * rho.get(F[k], 1); return mu, max(KU * s, .3 if pts(k) else .05 if 'value' in k else .03 * abs(mu)), s
def gap(x, val, ys):                                                   # a gap line's value for numbers val(k) against the mean of the seasons ys
    if x['op'] == 'one': return val(x['keys'][0])
    a = np.abs([val(k) - np.mean([num(k, y) for y in ys]) for k in x['keys']]); return float(a.mean() if x['op'] == 'mean' else a.max())
if __name__ == '__main__':
    L = g + list(U.values()); rho = ratio(Y); L = [x for x in L if x['kind'] == 'gate' or any(np.isfinite(num(x['keys'][0], y)) for y in Y) or x['kind'] == 'recorded']; miss = {}
    for x in L:
        x['mlb'] = {str(y): None if x['op'] in ('mean', 'worst') else (lambda v: None if v != v else round(v, 4))(num(x['keys'][0], y)) for y in OLD + Y}
        if x['op'] == 'level':
            if not all(np.isfinite(num(x['keys'][0], y)) for y in Y): x['number'] = None; continue
            mu, al, s = limit(x, Y, rho); x.update(number=round(mu, 4), s=round(s, 4), allowed=round(al, 4))
        else:
            z = {y: gap(x, lambda k: num(k, y), [q for q in Y if q != y]) for y in Y}; x['mlb'].update({str(y): round(v, 4) for y, v in z.items()}); x.update(number=0, allowed=round(max(ONE * max(z.values()), .3 if x['id'].startswith('6 cells') else 0), 4)); x['center'] = {k: round(float(np.mean([num(k, q) for q in Y])), 4) for k in x['keys']} if x['op'] != 'one' else None
    J = [x for x in L if x['kind'] != 'recorded' and x.get('allowed') is not None]; tab = {}
    for y in OLD + Y:                                                  # each season against the others, limits from the others alone: the harder reading, printed only
        ys = [q for q in Y if q != y]; rh = ratio(ys); o = []
        for x in J:
            v = num(x['keys'][0], y)
            if x['op'] == 'level':
                if not np.isfinite(v) or (y in (2021, 2022) and x['id'].startswith('j exit')): continue
                mu, al, s = limit(x, ys, rh); r = (v - mu) / al
            else:
                if y in (2021, 2022) and x['id'].startswith('j side'): continue
                r = gap(x, lambda k: num(k, y), ys) / x['allowed']
            if np.isfinite(r) and abs(r) > 1: o.append((round(abs(r), 2), x['kind'], x['id']))
        tab[y] = sorted(o, reverse=True)
    n = {y: (sum(k == 'gate' for _, k, _ in o), sum(k == 'guard' for _, k, _ in o), max([r for r, k, _ in o if k == 'guard'], default=0)) for y, o in tab.items()}
    own = {}                                                           # the rule's own limits, each recent season against the mean of the other two: how many guards an MLB season has out, and by how much
    for y in Y:
        ys = [q for q in Y if q != y]; r = [abs(num(x['keys'][0], y) - np.mean([num(x['keys'][0], q) for q in ys])) / x['allowed'] if x['op'] == 'level' else gap(x, lambda k: num(k, y), ys) / x['allowed'] for x in J]; own[y] = (sum(v > 1 for v, x in zip(r, J) if x['kind'] == 'gate'), sum(v > 1 for v, x in zip(r, J) if x['kind'] == 'guard'), round(max(v for v, x in zip(r, J) if x['kind'] == 'guard'), 2))
    N = int(np.ceil(ONE * max(v[1] for v in own.values()))); size = round(ONE * max(v[2] for v in own.values()), 1); print('by the rule itself, a season against the other two (gates, guards, widest):', own)
    R = dict(schema='b3-rule/2', step='r24-rule2', title="The big test's rule, from MLB's own seasons", note='mkrule2.py writes it; state.md 501 says why.', years=Y, KG=KG, KU=KU, one=ONE, guards_out=N, guard_size=size, checkpoints=json.load(open(H + '/checkpoints.json')) if os.path.exists(H + '/checkpoints.json') else None, scripts=[i for i, c, *_ in sort if c == 'script'], lines=L)
    open(os.environ.get('OUT', H + '/rule2.json'), 'w').write(json.dumps(R, ensure_ascii=False).replace('{"id"', '\n{"id"') + '\n')
    with open(H + '/sort.md', 'w') as f:
        f.write("# The old rule's 499 lines, sorted\n\nMLB is the mean of 2024 to 2026 read by our reader (a gap line: 0). Written by `mkrule2.py`.\n\n| Old line | Was | Now | Read as | MLB | Trades against | Later step, or why |\n|---|---|---|---|---|---|---|\n"); by = {k: x for x in L for k in x['keys']}
        for i, c, k, t, w, a, j in sort: x = by.get(k); m = '' if not x else x.get('center', {}).get(k) if x.get('center') else x.get('number'); f.write(f"| {i} | {a}{', ' + j if j == 'today' else ''} | {c} | {k if k != i else ''} | {'' if m is None else m} | {(x or {}).get('trades', t)} | {w} |\n")
    import collections; print(len(sort), dict(collections.Counter(c for _, c, *_ in sort)), '| in the rule:', dict(collections.Counter(x['kind'] for x in L)), 'judged guards', sum(x['kind'] == 'guard' for x in J)); print('limits from the others alone:', n, '-> guards', N, 'size', size); print({f: round(v, 1) for f, v in rho.items()})
    for y in Y + OLD: print(y, tab[y][:int(os.environ.get('SHOW', 14))])
    for x in L:
        if x['kind'] == 'gate': print('%-36s MLB %8.4g  allowed %7.3g (%s)  %s' % (x['id'], x['number'], x['allowed'], x['op'], ' '.join('%.4g' % v if v is not None else '-' for v in x['mlb'].values())))
