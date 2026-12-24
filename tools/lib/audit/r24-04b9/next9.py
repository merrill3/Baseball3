# The next round's numbers: the arithmetic (arith9.py) gives only the CHANGE from a round that was played; the round's own seasons give where it stands. So neither a thin sample's luck nor what the arithmetic can't see (other counts, other pitches) is carried on.
#   SCR=.. ARM=b1 [SHAPE=groups|rest] [LAYER=wf|w|f] [THIN=60] [SH=weight on the spread's factor] python3 next9.py NEW.json     ARM: its seasons in out/seasons on 104 to 115 and its numbers in points/ARM.json
from arith9 import *; from scipy.optimize import least_squares as LS; import glob
E_ = os.environ.get; ARM = E_('ARM', 'b1'); SHAPE = E_('SHAPE', 'rest'); LAY = E_('LAYER', 'wf'); SD = range(104, 116); NZ = json.load(open(H + '/noise9.json')); R9 = json.load(open(H + '/rule.json')); FAC = float(E_('FAC', 1))
d = eng(S + '/pit', 'today', list(SD)); o = Swings(d, float(E_('THIN', 60))); d = o.d; off = d['e'] > 0; ty = [d['t'] == t for t in range(8)]; CL = {'place': list(places(d).values()), 'type': [z & t for z in (~off, off) for t in ty], 'strikes': [d['s'] == s for s in range(3)]}
def played(a): J = [json.load(open(f'{H}/out/seasons/{a}-{s}.s9.json')) for s in SD]; return {k: (lambda v: np.array([100 * (v[:, 1] - v[:, 2]) / v[:, 0], 100 * (v[:, 4] - v[:, 5]) / v[:, 3], 100 * (v[:, 6] - v[:, 7]) / v[:, 0]]))(np.sum([j[k] for j in J], 0)) for k in CL}
def line(a, *p): r = []; [r.append(__import__('functools').reduce(lambda v, k: v[k], p, json.load(open(f'{H}/out/seasons/{a}-{s}.json')))) for s in SD]; return float(np.mean(r))
ARMS = ARM.split(','); ARM = ARMS[0]; mean = lambda L: {k: np.mean([l[k] for l in L], 0) for k in CL}; T0, A0 = played('today'), mean([played(a) for a in ARMS]); WL = lambda a: np.array([line(a, 'types', t, 'whiff') for t in T]); W0, WA = WL('today'), np.mean([WL(a) for a in ARMS], 0); PA = [json.load(open(f'{H}/points/{a}.json')) for a in ARMS]; P0 = PA[0]
def cells(m, f): c = 1 - m; return {k: np.array([(lambda q: (100 * (m[z] - o.pm[z]).mean(), 100 * (q * (f[z] - o.pf[z])).sum() / q.sum(), 100 * (q * (1 - f[z]) - (1 - o.pm[z]) * (1 - o.pf[z])).mean()))(c[z]) for z in L]).T for k, L in CL.items()}
def run(L):
    M = L.get('SWING.missAt'); F = L.get('SWING.fairShare'); core = None if F is None else np.array([F[t] for t in T])[d['t']] * np.where(d['s'] == 2, F['two'], 1) * np.exp(-F.get('off', 0) * np.clip((d['e'] + .3) / .6, 0, 1))
    return o.run(side=(M['inside'], M['outside']) if M else (0, 0), height=(M['up'], M['low']) if M else (0, 0), round=M['round'] if M else 0., chase={1: L.get('TYPE.SI.chase', .7), 2: L.get('TYPE.FC.chase', .7)}, reach=[L.get(f'TYPE.{t}.reach', r) for t, r in zip(T, REACH)], share=[L.get('SWING.noStrike', SHARE[0]), L.get('SWING.oneStrike', SHARE[1]), L.get('SWING.twoStrike', [SHARE[2]])[0]], core=core)
RA = [run(p) for p in PA]; C0 = mean([cells(m, f) for m, f in RA]); w0 = np.mean([[100 * m[t].mean() for t in ty] for m, f in RA], 0)   # several arms (ARM=b1,w2,f2): their mean is the anchor
NM = (['inside', 'outside', 'up', 'low', 'round', 'xSI', 'xFC'] if 'w' in LAY else []) + (['FF', 'SC', 'two'] + ({'off': ['off'], 'five': ['X', 'off']}.get(SHAPE, ['X'])) if 'f' in LAY else []) + (['r' + t for t in T] + ['s0', 's1', 's2'] if 'w' in LAY else [])
def start():
    M, F = P0.get('SWING.missAt'), P0.get('SWING.fairShare'); x = {}
    if 'w' in LAY: x.update({**M, 'xSI': P0['TYPE.SI.chase'], 'xFC': P0['TYPE.FC.chase']}); x.update({'r' + t: np.log(P0[f'TYPE.{t}.reach']) for t in T}); x.update(s0=np.log(P0['SWING.noStrike']), s1=np.log(P0['SWING.oneStrike']), s2=np.log(P0['SWING.twoStrike'][0]))
    if 'f' in LAY: x.update(off=F.get('off', .03), FF=np.log(F['FF']), SC=np.log(F['SL']), X=np.log(F['SI']) if SHAPE not in ('rest', 'five') else np.log(F['FC']) or .02, two=np.log(F['two']))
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
KT = [float(v) for v in E_('KT', '0,0,0').split(',')]; GT = float(E_('GT', 0)); GB = None   # KT: the gap wanted in misses by strikes (two-strike misses carry the strikeouts); GT: weight on ground balls by type (ground9.py), their slopes taken once
def ground(x):
    global GB
    if GB is None:
        from ground9 import Ground, args; g = Ground(o, eng(S + '/pit', 'today', list(SD))); g.u = np.linspace(-.95, .95, 20); core9 = __import__('ground9').core
        def run9(L): a, F = args(L); return g.run(**a, core=core9(d, F))
        q0 = run9(lev(x0)); J = np.zeros((8, len(x0)))
        for n in range(len(x0)): h = .03 if NM[n] not in ('round', 'xSI', 'xFC') else .15; y = x0.copy(); y[n] += h; J[:, n] = (run9(lev(y)) - q0) / h
        gl = lambda a: np.array([line(a, 'types', t, 'ground') for t in T]); GB = np.mean([gl(a) for a in ARMS], 0) + q0 - np.mean([run9(p) for p in PA], 0), J, gl('today')
    return GB[0] + GB[1] @ (x - x0)
MLBG = np.array([34.21, 57.03, 40.24, 43.49, 35.6, 47.47, 51.18, 54.85]); GU = np.array([(d['ip'] & t).sum() for t in ty], float); six = lambda g, w=GU * np.array([0, 0, 1, 1, 1, 1, 1, 1]): abs(g - MLBG) @ w / w.sum(); eight = lambda g: abs(g - MLBG) @ GU / GU.sum()
MG = float(E_('MG', 2.5)); SHW = float(E_('SH', 8)); I = E_('INIT'); PS = P0; P0 = json.load(open(I)) if I else P0; x0 = start(); MT = np.array(NZ['type']['swings'], float).reshape(2, 8).sum(0); MT /= MT.sum()
# OBJ=p: the residuals are each line's chance to miss at 24 seasons, so the sum of squares is the chance that every line holds: both engines' luck, in these 12 seasons and in the next 24 (2.45 standard errors of one engine's 24)
_lg = lambda z: (-2 * __import__('scipy.stats', fromlist=['norm']).norm.logcdf(z)) ** .5
WS = np.array([np.std([json.load(open(f'{H}/out/seasons/today-{s}.json'))['types'][t]['whiff'] for s in range(104, 128)], ddof=1) for t in T]) / 24 ** .5
AVS = {'1 miss': 1.5, '2 foul': 2.5, '2 play': 2.5, '3 foul': 5, '3 play': 5}   # the averages' luck, points of %
def resp(x):
    G, w, m, f = state(x); p = dict(zip(NM, x)); r = [_lg((l - abs(G[k][j][i])) / (2.45 * s)) for _, k, j, i, l, s in LL] + [_lg((g[3] - a) / AVS[g[0]]) for a, g in zip(av(G), GO)]
    if 'w' in LAY: r += list(_lg((RW - abs(w - MLBW)) / (2.45 * WS))) + [4 * (G['strikes'][0][i] - KT[i]) for i in range(3)] + [100 * (np.array([p['r' + t] for t in T]) - np.log(REACH)) @ MT, SHW * (p['s0'] - np.log(SHARE[0]) - np.log(FAC))]
    if GT: g = ground(x); r += [_lg((.12 - six(g) + six(GB[2])) / .07), _lg((.10 - eight(g) + eight(GB[2])) / .05)]
    return np.array(r)
def chance(x): r = resp(x); n = len(LL) + len(GO); return 100 * np.exp(-.5 * (r[:n] ** 2).sum()), 100 * np.exp(-.5 * (r[n:n + 8] ** 2).sum()) if 'w' in LAY else 100
def res(x):
    if E_('OBJ') == 'p': return resp(x)
    G, w, m, f = state(x); p = dict(zip(NM, x)); r = [3 * max(0, abs(G[k][j][i]) - l + MG * s) for _, k, j, i, l, s in LL] + [.6 * max(0, a - g[3] + 7) + .02 * a for a, g in zip(av(G), GO)]
    if 'w' in LAY: r += list(3 * np.maximum(0, abs(w - MLBW) - RW + .35)) + list(.5 * (w - W0)) + [6 * (G['strikes'][0][i] - KT[i]) for i in range(3)] + [100 * (np.array([p['r' + t] for t in T]) - np.log(REACH)) @ MT, SHW * 10 * (p['s0'] - np.log(SHARE[0]) - np.log(FAC))] + list(.15 * 100 * (np.array([p['r' + t] for t in T]) - np.log(REACH)) / 3)
    if GT: g = ground(x); r += [GT * 10 * max(0, six(g) - six(GB[2]) + .02), GT * 10 * max(0, eight(g) - eight(GB[2]) + .02)]
    return np.array(r)
class Lin:                                                              # SOLVE=lin: the cells drawn as straight lines round the point, solved on those, drawn again
    def __init__(o_, x): o_.x0 = x; o_.b = state(x)[:2]; o_.h = np.array([.15 if n in ('round', 'xSI', 'xFC') else .02 for n in NM]); o_.J = [state(x + o_.h * (np.arange(len(x)) == i))[:2] for i in range(len(x))]
    def __call__(o_, x): t = (x - o_.x0) / o_.h; return {k: o_.b[0][k] + sum(ti * (j[0][k] - o_.b[0][k]) for ti, j in zip(t, o_.J)) for k in CL}, o_.b[1] + sum(ti * (j[1] - o_.b[1]) for ti, j in zip(t, o_.J)), None, None
def lin(x):
    global state; full = state; best = x; top = (res(x) ** 2).sum(); rng = np.random.default_rng(0)
    for step in range(int(E_('PASS', 3))):
        L = Lin(best); state = L; box = np.array([.6 if n in ('round', 'xSI', 'xFC') else .08 for n in NM]) / 2 ** (step / 2); c = best; f = lambda y: (res(c + np.clip(y, -1, 1) * box) ** 2).sum() + 10 * (np.maximum(0, abs(y) - 1) ** 2).sum(); S_ = []
        for q in range(4): S_.append(min((__import__('scipy.optimize', fromlist=['minimize']).minimize(f, y0, method=me, options=dict(maxiter=400 if me == 'BFGS' else 6000, maxfev=9000) if me == 'Powell' else dict(maxiter=300)) for y0 in (rng.normal(0, .3 * (q > 0), len(x)),) for me in ('Powell',)), key=lambda z: z.fun))
        state = full; cand = [c + np.clip(z.x, -1, 1) * box for z in S_]; cand += [(c + v) / 2 for v in cand]; v = [(res(y) ** 2).sum() for y in cand]; i = int(np.argmin(v)); print('pass', step, 'cost %.2f -> on lines %.2f, full %.2f' % (top, min(z.fun for z in S_), v[i])); 
        if v[i] < top: best, top = cand[i], v[i]
    return type('R', (), dict(x=best, cost=top / 2))
import time; t0 = time.time(); R = lin(x0) if E_('SOLVE') == 'lin' else LS(res, x0 + 1e-6, diff_step=np.maximum(1e-3, 2e-3 / np.maximum(abs(x0), 1e-3)) * 1., x_scale=E_('XS', '') or np.maximum(.05, abs(x0)), max_nfev=int(E_('NF', 15))); L = lev(R.x, 4); G, w, m, f = state(R.x); json.dump(L, open(sys.argv[1], 'w'), indent=1)
print(json.dumps(L)); print('%.0f s; averages, %% of today:' % (time.time() - t0), ' '.join('%s %.0f (was %.0f)' % (g[0], a, b) for g, a, b in zip(GO, av(G), av(A0)))); print('nearest their limits (room in standard errors):', '; '.join('%s %.2f of %.2f (%.1f)' % (n, abs(G[k][j][i]), l, (l - abs(G[k][j][i])) / s) for n, k, j, i, l, s in sorted(LL, key=lambda q: (q[4] - abs(G[q[1]][q[2]][q[3]])) / q[5])[:14])); print('whiffs less today:', dict(zip(T, (w - W0).round(2).tolist())), 'misses by strikes', G['strikes'][0].round(2).tolist(), 'cost %.2f' % R.cost)
if GT: g = ground(R.x); print('ground balls', g.round(2), 'mean less today: six %+.3f, eight %+.3f' % (six(g) - six(GB[2]), eight(g) - eight(GB[2])))
print('chance that all hold at 24 seasons, about: this step\'s lines %.0f %%, whiffs by type %.0f %%' % chance(R.x))
