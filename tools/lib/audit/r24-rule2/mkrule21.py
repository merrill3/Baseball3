# Version 2.1 of the big test's rule (state.md 501c): rule2.json with the architect's five amendments after the reader (docs/overhaul/r24/rule2-read.md).   python3 mkrule21.py out/val -> rule2-1.json
#   1 the called zone, walks and both low misses from 2024 and 2025 (our game has no challenges)   2 four-seamers at the bottom by counted chance   3 fouls by type weighted by contact, a guard; pop-ups' hits a guard; the worst type's run value recorded   4 the dugout's lines   5 double plays, reached on errors, the home edge; steals can't be read
import sys, os, json, copy, numpy as np; import mkrule2 as m
H = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(H + '/rule2.json')); L = R['lines']; by = {x['id']: x for x in L}; G = json.load(open(H + '/out/dugout-mlb.json')); N = json.load(open(H + '/out/counts-mlb.json')); Y2 = [2024, 2025]; KU, KG, ONE = R['KU'], R['KG'], R['one']; SIX = range(2021, 2027)
def put(i, **k): by[i].update(k); by[i]['v21'] = True
# 1. two seasons
FA = lambda k: 'low' if 'miss low' in k else m.F.get(k, 'alone'); zone = [k for k in by if k in '123' or k.startswith('s 3 ')] + ['r called', 'k looking']
m.F.update({f'r 1 miss {p}, signed': '1 place' for p in m.PL}); rho = m.ratio(Y2)
for k in zone:
    v = np.array([m.num(k, y) for y in Y2]); s = m.C[k] * max(rho.get(m.F.get(k, 'alone'), 1) if k != 'r called' else 1, 1); s = max(s, float(v.std(ddof=1)) if k in ('r called', 'k looking') else 0); put(k, number=round(float(v.mean()), 4), s=round(s, 4), allowed=round(max(KU * s, .3 if m.pts(k) else .03 * abs(v.mean())), 4), years=Y2)
for i, p in (('misses low, just off', 'low, just off'), ('misses low, just in', 'low, just in')):
    k = f'r 1 miss {p}, signed'; v = np.array([m.num(k, y) for y in Y2]); s = max(m.C[k] * rho['1 place'], float(v.std(ddof=1))); put(i, number=round(float(v.mean()), 4), s=round(s, 4), allowed=round(max(KG * s, .3), 4), years=Y2)
w = np.array([m.num('g BB%', y) for y in range(2021, 2026)]); s = float(w.std(ddof=1)); put('walks', number=round(float(w[3:].mean()), 4), s=round(s, 4), allowed=round(KG * s, 4), years=Y2, spread='of 2021 to 2025, the seasons before challenges')
# 2. counted chance
i = 'four-seamers at the bottom'; p = by[i]['number'] / 100; s = 100 * float(np.mean([(p * (1 - p) / N[str(y)]['bottom'])**.5 for y in m.Y])); sd = float(np.std([m.num('j FF bottom in', y) for y in m.Y], ddof=1)); s = max(s, sd); put(i, s=round(s, 4), allowed=round(KG * s, 4))
# 3. fouls, pop-ups, the worst run value
i = 'fouls by type, average'; x = by[i]; W = np.mean([N[str(y)]['contacts'] for y in m.Y], 0); W = {f'r 2 foul {t} {k}, signed': W[a * 8 + b] for a, k in enumerate(('in', 'off')) for b, t in enumerate(m.T)}; W = {k: float(W[k] / sum(W.values())) for k in x['keys']}
g = {y: sum(W[k] * abs(m.num(k, y) - np.mean([m.num(k, q) for q in m.Y if q != y])) for k in x['keys']) for y in SIX}; put(i, kind='guard', weights=[round(W[k], 5) for k in x['keys']], allowed=round(ONE * max(g[y] for y in m.Y), 4), mlb={str(y): round(v, 4) for y, v in g.items()}); put('fouls by type, worst', kind='guard'); put('hits on popups', kind='guard'); put('run value by type, worst', kind='recorded', later='step 6 (hanging pitches): curves')
# 4, 5. new lines: (id, kind, what, trades, later)
def new(i, kind, what, trades, six=False, later=None):
    v = np.array([G[f'M{y}'][i][0] for y in SIX]); c = np.array([(.9 * np.sum((np.array(q[1:]) - np.mean(q[1:]))**2))**.5 for q in (G[f'M{y}'][i] for y in SIX)])
    if six: mu, s = float(v.mean()), float(max(v.std(ddof=1), (c**2).mean()**.5) / 6**.5)
    else: mu, s = float(v[3:].mean()), float(max(v[3:].std(ddof=1), (c[3:]**2).mean()**.5))
    x = dict(id=i, kind=kind, what=what, keys=[i], op='level', trades=trades, number=round(mu, 4), s=round(s, 4), allowed=round(max(KU * s, .03 * abs(mu)), 4), mlb={str(y): round(float(z), 4) for y, z in zip(SIX, v)}, chance=round(float((c[3:]**2).mean()**.5), 4), v21=True, years=list(SIX) if six else m.Y, **({'later': later} if later else {})); L.append(x); by[i] = x
A = '4c; a gate at 7c'
new('platoon, left', 'recorded', 'left-handed batters, wOBA points, opposite hand less same', 'pitch choice by side', later=A); new('platoon, right', 'recorded', 'right-handed batters, the same', 'pitch choice by side', later=A); new('misses, same less opposite hand', 'recorded', '% of swings', 'pitch choice by side', later=A)
new('starter, 2nd time', 'guard', "wOBA points, a starter's second time through less the first, quality held", 'bullpen use, runs', six=True); new('starter, 3rd less 1st', 'guard', 'the third time less the first', 'bullpen use, runs', six=True); new('four-seamer speed', 'guard', 'misses a swing, 98 mph and up less under 92, points', "Velocity's worth, strikeouts")
new('double plays', 'guard', 'a team-game', 'grounders, infielders'); new('reached on errors', 'guard', 'a team-game', 'grounders, BABIP'); new('home edge', 'guard', "wOBA points, the home side's batters less the visitors'", 'nothing named')
# the guards allowed out, as in rule2.json: each season against the others by these limits (2026 isn't asked about the lines set on 2024 and 2025)
def season(y):
    r = []
    for x in L:
        if x['kind'] == 'recorded' or x.get('allowed') is None: continue
        ys = [q for q in x.get('years', m.Y) if q != y]; k = x['keys'][0]
        if x.get('years') == Y2 and y == 2026: continue
        if k in G['M2025']: d = G[f'M{y}'][k][0] - np.mean([G[f'M{q}'][k][0] for q in ys])
        elif x.get('weights'): d = g[y]
        elif x['op'] == 'level': d = m.num(k, y) - np.mean([m.num(k, q) for q in ys])
        else: d = m.gap(x, lambda k: m.num(k, y), ys)
        r.append((abs(d) / x['allowed'], x['kind'], x['id']))
    return r
o = {y: season(y) for y in m.Y}; out = {y: ([i for v, k, i in r if k == 'gate' and v > 1], sorted([(round(v, 2), i) for v, k, i in r if k == 'guard' and v > 1], reverse=True)) for y, r in o.items()}
R.update(schema='b3-rule/2.1', step='r24-rule2.1', note='mkrule21.py writes it; state.md 501c says why. rule2.json stays as it was.', guards_out=int(np.ceil(ONE * max(len(v[1]) for v in out.values()))), guard_size=round(ONE * max(v[1][0][0] for v in out.values() if v[1]), 1), unread=['steals: stolen bases are no result of a pitch in the caches, and caught stealing only when it ends an inning'])
if __name__ == '__main__':
    open(H + '/rule2-1.json', 'w').write(json.dumps(R, ensure_ascii=False).replace('{"id"', '\n{"id"') + '\n'); import collections; print(dict(collections.Counter(x['kind'] for x in L)), 'guards allowed out', R['guards_out'], 'widest', R['guard_size']); [print(y, 'gates', a, 'guards', len(b), b[:6]) for y, (a, b) in out.items()]
    old = {x['id']: x for x in json.load(open(H + '/rule2.json'))['lines']}
    for x in L:
        if x.get('v21'): q = old.get(x['id'], {}); print('%-34s %-8s MLB %8s allowed %7s | was %s %s %s' % (x['id'], x['kind'], x['number'], x['allowed'], q.get('kind', 'new'), q.get('number', ''), q.get('allowed', '')))
