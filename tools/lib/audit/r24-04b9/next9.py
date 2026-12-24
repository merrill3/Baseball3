# The next round's numbers: the arithmetic (arith9.py) gives only the CHANGE from a round that was played; the round's own seasons give where it stands. So neither a thin sample's luck nor what the arithmetic can't see (other counts, other pitches) is carried on.
#   SCR=.. ARM=b1 [SHAPE=groups|rest] [LAYER=wf|w|f] [THIN=60] [SH=weight on the spread's factor] python3 next9.py NEW.json     ARM: its seasons in out/seasons on 104 to 115 and its numbers in points/ARM.json
from arith9 import *; from scipy.optimize import least_squares as LS; import glob
E_ = os.environ.get; ARM = E_('ARM', 'b1'); SHAPE = E_('SHAPE', 'rest'); LAY = E_('LAYER', 'wf'); SD = range(104, 116); NZ = json.load(open(H + '/noise9.json')); R9 = json.load(open(H + '/rule.json')); FAC = float(E_('FAC', 1))
d = eng(S + '/pit', 'today', list(SD)); o = Swings(d, float(E_('THIN', 60))); d = o.d; off = d['e'] > 0; ty = [d['t'] == t for t in range(8)]; CL = {'place': list(places(d).values()), 'type': [z & t for z in (~off, off) for t in ty], 'strikes': [d['s'] == s for s in range(3)]}
def played(a): J = [json.load(open(f'{H}/out/seasons/{a}-{s}.s9.json')) for s in SD]; return {k: (lambda v: np.array([100 * (v[:, 1] - v[:, 2]) / v[:, 0], 100 * (v[:, 4] - v[:, 5]) / v[:, 3], 100 * (v[:, 6] - v[:, 7]) / v[:, 0]]))(np.sum([j[k] for j in J], 0)) for k in CL}
def line(a, *p): r = []; [r.append(__import__('functools').reduce(lambda v, k: v[k], p, json.load(open(f'{H}/out/seasons/{a}-{s}.json')))) for s in SD]; return float(np.mean(r))
T0, A0 = played('today'), played(ARM); W0, WA = [np.array([line(a, 'types', t, 'whiff') for t in T]) for a in ('today', ARM)]; P0 = json.load(open(f'{H}/points/{ARM}.json'))
def cells(m, f): c = 1 - m; return {k: np.array([(lambda q: (100 * (m[z] - o.pm[z]).mean(), 100 * (q * (f[z] - o.pf[z])).sum() / q.sum(), 100 * (q * (1 - f[z]) - (1 - o.pm[z]) * (1 - o.pf[z])).mean()))(c[z]) for z in L]).T for k, L in CL.items()}
def run(L):
    M = L.get('SWING.missAt'); F = L.get('SWING.fairShare'); core = None if F is None else np.array([F[t] for t in T])[d['t']] * np.where(d['s'] == 2, F['two'], 1) * np.exp(-F.get('off', 0) * np.clip((d['e'] + .3) / .6, 0, 1))
    return o.run(side=(M['inside'], M['outside']) if M else (0, 0), height=(M['up'], M['low']) if M else (0, 0), round=M['round'] if M else 0., chase={1: L.get('TYPE.SI.chase', .7), 2: L.get('TYPE.FC.chase', .7)}, reach=[L.get(f'TYPE.{t}.reach', r) for t, r in zip(T, REACH)], share=[L.get('SWING.noStrike', SHARE[0]), L.get('SWING.oneStrike', SHARE[1]), L.get('SWING.twoStrike', [SHARE[2]])[0]], core=core)
m, f = run(P0); C0 = cells(m, f); w0 = np.array([100 * m[t].mean() for t in ty])
NM = (['inside', 'outside', 'up', 'low', 'round', 'xSI', 'xFC'] if 'w' in LAY else []) + (['FF', 'SC', 'two'] + ({'off': ['off'], 'five': ['X', 'off']}.get(SHAPE, ['X'])) if 'f' in LAY else []) + (['r' + t for t in T] + ['s0', 's1', 's2'] if 'w' in LAY else [])
def start():
    M, F = P0.get('SWING.missAt'), P0.get('SWING.fairShare'); x = {}
    if 'w' in LAY: x.update({**M, 'xSI': P0['TYPE.SI.chase'], 'xFC': P0['TYPE.FC.chase']}); x.update({'r' + t: np.log(P0[f'TYPE.{t}.reach']) for t in T}); x.update(s0=np.log(P0['SWING.noStrike']), s1=np.log(P0['SWING.oneStrike']), s2=np.log(P0['SWING.twoStrike'][0]))
    if 'f' in LAY: x.update(off=.03, FF=np.log(F['FF']), SC=np.log(F['SL']), X=np.log(F['SI']) if SHAPE not in ('rest', 'five') else np.log(F['FC']) or .02, two=np.log(F['two']))
    return np.array([x[n] for n in NM])
def lev(x, nd=9):
    round = lambda v, n: __import__('builtins').round(float(v), min(n, nd) if nd < 9 else 12)
    p = dict(zip(NM, map(float, x))); L = {}
    if 'w' in LAY: L['SWING.missAt'] = {k: round(p[k], 4) for k in NM[:5]}; L.update({f'TYPE.{t}.reach': round(np.exp(p['r' + t]), 4) for t in T}); L.update({'TYPE.SI.chase': round(p['xSI'], 3), 'TYPE.FC.chase': round(p['xFC'], 3), 'SWING.noStrike': round(np.exp(p['s0']), 4), 'SWING.oneStrike': round(np.exp(p['s1']), 4), 'SWING.twoStrike': [round(np.exp(p['s2']), 4), 1]})
    if 'f' in LAY: g = lambda t: p['FF'] if t == 'FF' else p['SC'] if t in ('SL', 'CH') else p['X'] if SHAPE in ('rest', 'five') or SHAPE == 'groups' and t == 'SI' else 0; L['SWING.fairShare'] = {**{t: round(np.exp(g(t)), 4) for t in T}, 'two': round(np.exp(p['two']), 4), **({'off': round(p['off'], 4)} if 'off' in p else {})}
    return L
LIM = {l['id']: l for l in R9['lines']}; GO = [('1 miss', 'place', 0, 50), ('2 foul', 'type', 1, 50), ('2 play', 'type', 2, 60), ('3 foul', 'strikes', 1, 50), ('3 play', 'strikes', 2, 50)]; GO = [g for g in GO if ('w' in LAY if g[2] == 0 else 'f' in LAY)]
def lims(): return [(f'{g} {c}', k, j, i, max(abs(T0[k][j][i]) + LIM[f'{g} {c}']['band']['no_farther'], 1), NZ[k]['se24'][j][i]) for g, k, j, _ in GO for i, c in enumerate(NZ[k]['names'])] + ([(f'1 off {t}', 'type', 0, i, max(abs(T0['type'][0][i]) + LIM[f'1 off {t}']['band']['no_farther'], 1), NZ['type']['se24'][0][i]) for t, i in (('SI', 9), ('FC', 10))] if 'w' in LAY else [])
LL = lims(); wt = lambda k, j: np.array(NZ[k]['contacts' if j == 1 else 'swings'], float); av = lambda G: [100 * (abs(G[k][j]) @ wt(k, j)) / (abs(T0[k][j]) @ wt(k, j)) for _, k, j, _ in GO]; MLBW = np.array([LIM[f'g whiff {t}']['band']['mlb'] for t in T]); RW = np.array([LIM[f'g whiff {t}']['band']['no_farther'] for t in T]) + abs(W0 - MLBW)
def state(x): m, f = run(lev(x)); C = cells(m, f); return {k: A0[k] + C[k] - C0[k] for k in CL}, WA + np.array([100 * m[t].mean() for t in ty]) - w0, m, f
MG = float(E_('MG', 2.5)); SHW = float(E_('SH', 8)); I = E_('INIT'); PS = P0; P0 = json.load(open(I)) if I else P0; x0 = start(); MT = np.array(NZ['type']['swings'], float).reshape(2, 8).sum(0); MT /= MT.sum()
def res(x):
    G, w, m, f = state(x); p = dict(zip(NM, x)); r = [3 * max(0, abs(G[k][j][i]) - l + MG * s) for _, k, j, i, l, s in LL] + [.6 * max(0, a - g[3] + 7) + .02 * a for a, g in zip(av(G), GO)]
    if 'w' in LAY: r += list(3 * np.maximum(0, abs(w - MLBW) - RW + .35)) + list(.5 * (w - W0)) + [6 * G['strikes'][0][i] for i in range(3)] + [100 * (np.array([p['r' + t] for t in T]) - np.log(REACH)) @ MT, SHW * 10 * (p['s0'] - np.log(SHARE[0]) - np.log(FAC))] + list(.15 * 100 * (np.array([p['r' + t] for t in T]) - np.log(REACH)) / 3)
    return np.array(r)
import time; t0 = time.time(); big = lambda x: np.array([.01] * len(x)); R = LS(res, x0 + 1e-6, diff_step=np.maximum(1e-3, 2e-3 / np.maximum(abs(x0), 1e-3)) * 1., x_scale=E_('XS', '') or np.maximum(.05, abs(x0)), max_nfev=int(E_('NF', 15))); L = lev(R.x, 4); G, w, m, f = state(R.x); json.dump(L, open(sys.argv[1], 'w'), indent=1)
print(json.dumps(L)); print('%.0f s; averages, %% of today:' % (time.time() - t0), ' '.join('%s %.0f (was %.0f)' % (g[0], a, b) for g, a, b in zip(GO, av(G), av(A0)))); print('nearest their limits (room in standard errors):', '; '.join('%s %.2f of %.2f (%.1f)' % (n, abs(G[k][j][i]), l, (l - abs(G[k][j][i])) / s) for n, k, j, i, l, s in sorted(LL, key=lambda q: (q[4] - abs(G[q[1]][q[2]][q[3]])) / q[5])[:14])); print('whiffs less today:', dict(zip(T, (w - W0).round(2).tolist())), 'misses by strikes', G['strikes'][0].round(2).tolist(), 'cost %.2f' % R.cost)
