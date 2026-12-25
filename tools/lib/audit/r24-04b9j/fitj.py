# The swing by arithmetic, both steps' gates in one fit: 4b9's (misses by place, fouls and balls in play by type and by strikes, at like places) and 4b9b's (misses, fouls, balls in play and the side fouled by height and type, beside MLB's own table). Swing by swing on an arm's recorded swings; the arithmetic gives the change, the arm's own seasons say where it stands.
#   SCR=.. ARM=mend SEEDS=104,105 [THIN=8] python3 fitj.py OUT.json VARIANT ..        a variant: full, or full less some numbers: full-side-lowFast-round-chase-types-off-one-rise  (types: one foul number for every type; types2: four-seamers and the rest)
#   CALL=1.75: Contact's reach (SWING.contactAll) held there. WM, WF: weights on misses and fouls by height. ROOM: points wanted under each of 4b9's averages.
#   CAP=2: the most TYPE.SI.chase and TYPE.FC.chase may be (CAP=2,3.4: each its own).  FAR=w: weight on misses by distance off the plate, sinkers and cutters, each direction apart (far.py's bins; 0: off).
#   XS, XC: what sinkers' and curves' fouls have of their own beside X (packet 2; held in a fit, moved by hand.py).
#   INIT=POINT.json: start there. HOLD=k:v,..: the gap wanted in misses by strikes. levers in: arms/ARM.json or the known points. Writes the point as levers and prints every gate.
import sys, os, json, time; HJ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HJ + '/../r24-04b9b', HJ + '/../r24-04b9']
os.environ.setdefault('PIT', os.environ['SCR'] + '/pit'); from lib9b import *; import lib9; from lib9 import want9, places; from scipy.optimize import least_squares; from scipy.special import ndtr
E_ = os.environ.get; ARM = E_('ARM', 'mend'); SD = [int(x) for x in E_('SEEDS', '104,105').split(',')]; KN = dict(mend=HJ + '/../r24-04b9/second/mend.json', P3=HJ + '/../r24-04b12/arms/P3.json'); P0 = json.load(open(KN.get(ARM, next((f for f in (f'{HJ}/arms/{ARM}.json', f'{HJ}/ball/arms/{ARM}.json') if os.path.exists(f)), '')))); REACH = dict(zip(T, [1.0264, 1.2846, 1.109, .9891, 1.137, 1.0917, 1.0756, 1.0198])); NZ = json.load(open(HJ + '/../r24-04b9/noise9.json')); R9 = {l['id']: l for l in json.load(open(HJ + '/../r24-04b9/second/rule2.json'))['lines']}
PN = 'inside outside up low lowFast round xSI xFC at height rise'.split() + ['r' + t for t in T] + ['s0', 's1', 's2', 'FF', 'SC', 'X', 'two', 'one', 'off', 'call']
def read(L):                                                           # levers -> numbers
    M = L.get('SWING.missAt') or dict.fromkeys(('inside', 'outside', 'up', 'low', 'round'), 0.); B = L.get('SWING.meet') or dict(at=0., height=0., rise=0.); F = L['SWING.fairShare']; ln = lambda v: float(np.log(v))
    return {**{k: M.get(k, 0.) for k in PN[:6]}, 'xSI': L.get('TYPE.SI.chase', .7), 'xFC': L.get('TYPE.FC.chase', .7), **B, **{'r' + t: ln(L.get(f'TYPE.{t}.reach', REACH[t])) for t in T}, 's0': ln(L['SWING.noStrike']), 's1': ln(L['SWING.oneStrike']), 's2': ln(L['SWING.twoStrike'][0]), 'FF': ln(F['FF']), 'SC': ln(F['SL']), 'X': ln(F['FC']), 'XS': ln(F['SI']) - ln(F['FC']), 'XC': ln(F['CU']) - ln(F['FC']), 'two': ln(F['two']), 'one': ln(F.get('one', 1)), 'off': F.get('off', 0.), 'call': L.get('SWING.contactAll', 1.)}
def write(p, base):                                                    # numbers -> levers, everything else from base
    L = dict(base); r = lambda v, n=4: round(float(v), n); x = lambda k: r(np.exp(p[k])); L['SWING.missAt'] = {k: r(p[k]) for k in PN[:6]}; L['SWING.meet'] = {k: r(p[k]) for k in ('at', 'height', 'rise')}; L.update({f'TYPE.{t}.reach': x('r' + t) for t in T}); L['SWING.contactAll'] = r(p['call'], 3); L.update({'TYPE.SI.chase': r(p['xSI'], 3), 'TYPE.FC.chase': r(p['xFC'], 3), 'SWING.noStrike': x('s0'), 'SWING.oneStrike': x('s1'), 'SWING.twoStrike': [x('s2'), 1]})
    L['SWING.fairShare'] = {**{t: x('FF' if t == 'FF' else 'SC' if t in ('SL', 'CH') else 'X') for t in T}, 'SI': r(np.exp(p['X'] + p.get('XS', 0))), 'CU': r(np.exp(p['X'] + p.get('XC', 0))), 'two': x('two'), 'one': x('one'), 'off': r(p['off'])}; return L
d = ours(ARM, SD); d['ff'] = d['t'] < 3; _, d['who'] = np.unique(d['bid'].astype(np.int64) * 1000 + d['grp'], return_inverse=True); q0 = read(P0); n_all = len(d['t'])
SEE = {}                                                               # where the arm stands, from all its swings
def C1(d): return np.where(d['over'], 0, 64) + d['t'] * 8 + d['k']
def raw(d, side=True): c = C1(d); b = lambda m, y: np.bincount(c[m], y[m] * 100., minlength=128) / np.maximum(1, np.bincount(c[m], minlength=128)); a = np.ones(len(c), bool); u = d['foul'] & (d['uf'] | d['of']); return dict(miss=b(a, d['wh']), foul=b(~d['wh'], d['foul']), play=b(a, d['ip']), side=b(u, d['uf'])), np.bincount(c, minlength=128), np.bincount(c[~d['wh']], minlength=128), np.bincount(c[u], minlength=128)
d['uf'], d['of'] = d['off'] < 0, d['off'] > 0; TO, N0, N1, N2 = raw(d); M = mlb(); M['uf'], M['of'] = M['la'] > 30, M['la'] < 0; TM, M0, M1, M2 = raw(M); W4 = dict(miss=np.where((N0 > 60) & (M0 > 200), M0, 0), foul=np.where((N1 > 60) & (M1 > 200), M1, 0), play=np.where((N0 > 60) & (M0 > 200), M0, 0), side=np.where((N2 > 60) & (M2 > 200), M2, 0)); W4 = {k: v / v.sum() for k, v in W4.items()}; del M
CL = lambda d: {'place': list(places(d).values()), 'type': [z & (d['t'] == t) for z in (d['e'] <= 0, d['e'] > 0) for t in range(8)], 'strikes': [d['s'] == s for s in range(3)]}
def sums(js): return {k: (lambda v: np.array([100 * (v[:, 1] - v[:, 2]) / v[:, 0], 100 * (v[:, 4] - v[:, 5]) / v[:, 3], 100 * (v[:, 6] - v[:, 7]) / v[:, 0]]))(np.sum([j[k] for j in js], 0)) for k in ('place', 'type', 'strikes')}
OS = HJ + '/../r24-04b9/out/seasons'; store = lambda a, s, x: f'{OS}/{a}-{s}.{x}' if a in ('today', 'jhead', 'm2') else f"{HJ}/{'ball/' if a[0] == 'k' else ''}out/seasons/{a}-{s}.{x}"; jl = lambda f: json.load(open(f)); BIG = list(range(104, 128)) + list(range(329, 353))
AS, AN = (BIG, 'm2') if ARM == 'mend' else (SD, ARM)
if ARM == 'P3': from sum9 import sums as s9; A9 = sums([s9(d, *want9(d))]); WA = None
else: A9 = sums([jl(store(AN, s, 's9.json')) for s in AS]); WA = np.array([np.mean([jl(store(AN, s, 'json'))['types'][t]['whiff'] for s in AS]) for t in T])
T9 = sums([jl(store('today', s, 's9.json')) for s in range(104, 128)] + [jl(store('jhead', s, 's9.json')) for s in range(329, 353)]); WT = np.array([np.mean([jl(store('today', s, 'json'))['types'][t]['whiff'] for s in range(104, 128)]) for t in T])
FE = [0, .3, .6, .9, 1.2]; FN = [f'{t} {w} {lo}+' for t in ('SI', 'FC') for w in ('inside', 'outside', 'up', 'down') for lo in FE[:-1]]
def farc(d): i, ov = d['u'] > 0, d['a'] <= 0; far = lambda x, m: [m & (x > lo) & (x <= hi) for lo, hi in zip(FE[:-1], FE[1:])]; return [z & (d['t'] == t) for t in (1, 2) for z in far(d['a'], i & (d['v'] <= 0)) + far(d['a'], ~i & (d['v'] <= 0)) + far(d['v'], d['up'] & ov) + far(d['v'], ~d['up'] & ov)]
_M = mlb(); FM = np.array([[_M['wh'][z].mean() * 100, z.sum()] for z in farc(_M)]); del _M; FO = np.array([d['wh'][z].mean() * 100 if z.any() else 0 for z in farc(d)]); FW = float(E_('FAR', 0)); FS = 1 / np.sqrt(np.maximum(2500 / np.maximum(FM[:, 1], 1), .6)) * (FM[:, 1] >= 30)   # by MLB's own error
d = sub(d, np.random.default_rng(1).random(n_all) < 1 / float(E_('THIN', 8))); d['pm'], d['pf'] = want9(d); con = d['res'] > 1; gl = np.zeros((8, 8))
for t in range(8):
    for k in range(8): z = con & (d['t'] == t) & (d['k'] == k); b = con & (d['t'] == t); gl[t, k] = (d['foul'][z].sum() + 20 * d['foul'][b].mean()) / (z.sum() + 20)
d['line'] = gl[d['t'], d['k']]; CC = C1(d); ZZ = CL(d); c0 = np.array([REACH[t] for t in T]); SIO = np.clip((d['e'] + .3) / .6, 0, 1); OFFM = np.where(d['u'] > 0, 1, 0)
FK = np.array([['FF', 'X', 'X', 'SC', 'X', 'X', 'SC', 'X'].index]) if 0 else None
def foul_ln(p): f = np.array([p[k] for k in ('FF', 'X', 'X', 'SC', 'X', 'X', 'SC', 'X')]); return f[d['t']] + np.where(d['t'] == 1, p.get('XS', 0), np.where(d['t'] == 5, p.get('XC', 0), 0)) + np.array([0, p['one'], p['two']])[d['s']] - p['off'] * SIO
L0 = foul_ln(q0); R0 = np.array([q0['r' + t] for t in T]); S0 = np.array([q0[k] for k in ('s0', 's1', 's2')])
FCF = 1   # Contact reaches the bite of the types that don't break: four-seamers, sinkers, cutters
NW = np.bincount(d['who']); BIGW = NW >= 300 / float(E_('THIN', 8))
def apart(m): v = (np.bincount(d['who'], 100 * m) / np.maximum(NW, 1))[BIGW]; n = NW[BIGW]; a = v @ n / n.sum(); return ((v - a) ** 2 @ n / n.sum()) ** .5   # hitters apart in misses, points (chance the engine gave, no luck in it)
def dist(a, v, r): return np.where((r > 0) & (a > -r) & (v > -r), np.hypot(np.maximum(a + r, 0), np.maximum(v + r, 0)) - r, np.maximum(a, v))
CH = np.where(d['t'] == 1, d['ch'] / q0['xSI'], np.where(d['t'] == 2, d['ch'] / q0['xFC'], 1.))
def model(p):
    e = dist(d['a'] + np.where(d['u'] > 0, p['inside'], p['outside']), d['v'] + np.where(d['up'], p['up'], p['low'] + p['lowFast'] * d['ff']), p['round']); ch = np.where(d['t'] == 1, p['xSI'] * CH, np.where(d['t'] == 2, p['xFC'] * CH, d['ch'])); loc = 2.4 * np.maximum(0, e + .8) + 3. * ch * np.maximum(0, e)
    CM = d['mm'] ** (p['call'] / q0['call'] - 1); CB = np.where(d['t'] < 2 + FCF, CM, 1.); sd = d['kk'] * d['eff'] * d['short'] * np.exp(np.array([p['s0'], p['s1'], p['s2']]) - S0)[d['s']] * np.sqrt(d['csd'] ** 2 + (d['mm'] * CM * loc) ** 2 + (d['bb'] * CB) ** 2); h, i = d['z'] - 2.55, d['ivb'] - 8; mu = d['mean'] + (p['at'] - q0['at']) - (p['height'] - q0['height']) * h - (p['rise'] - q0['rise']) * i
    f = np.exp(np.array([p['r' + t] for t in T]) - R0)[d['t']]; r = d['r0'] * f; c = np.minimum(d['core'] * f * np.exp(foul_ln(p) - L0), r); P = lambda v: ndtr((v - mu) / sd); lo, l, hh, hi = P(-r), P(-c), P(c), P(r); dead = r <= 0; u, o, x = [np.where(dead, 0, q) for q in (l - lo, hi - hh, hh - l)]; return 1 - (u + o + x), u + o + x * d['line'], u, o
def cells(q):                                                          # both sets of cells, plain
    m, f, u, o = q; hit = 1 - m; b = lambda v: np.bincount(CC, v, minlength=128); n = np.maximum(np.bincount(CC, minlength=128), 1); h = np.maximum(b(hit), 1e-9); A = dict(miss=100 * b(m) / n, foul=100 * b(f) / h, play=100 * b(hit - f) / n, side=100 * b(u) / np.maximum(b(u) + b(o), 1e-9)); B = {k: np.array([(100 * (m[z] - d['pm'][z]).mean(), 100 * (f[z] - hit[z] * d['pf'][z]).sum() / hit[z].sum(), 100 * ((hit - f)[z] - ((1 - d['pm']) * (1 - d['pf']))[z]).mean()) for z in L]).T for k, L in ZZ.items()}; return A, B, np.array([100 * m[d['t'] == t].mean() for t in range(8)])
FZ = farc(d); farm = lambda q: np.array([100 * q[0][z].mean() if z.any() else 0 for z in FZ]); F0 = farm(model(q0)); fars = lambda p: FO + farm(model(p)) - F0
A0, B0, w0 = cells(model(q0))
def state(p): A, B, w = cells(model(p)); return {k: TO[k] + A[k] - A0[k] for k in A}, {k: A9[k] + B[k] - B0[k] for k in B}, (WT if WA is None else WA) + w - w0
GO = [('1 miss', 'place', 0, 50), ('2 foul', 'type', 1, 50), ('2 play', 'type', 2, 60), ('3 foul', 'strikes', 1, 50), ('3 play', 'strikes', 2, 50)]; wt = lambda k, j: np.array(NZ[k]['contacts' if j == 1 else 'swings'], float)
LL = [(f'{g} {c}', k, j, i, max(abs(T9[k][j][i]) + R9[f'{g} {c}']['band']['no_farther'], 1), NZ[k]['se24'][j][i]) for g, k, j, _ in GO for i, c in enumerate(NZ[k]['names'])] + [(f'1 off {t}', 'type', 0, i, max(abs(T9['type'][0][i]) + R9[f'1 off {t}']['band']['no_farther'], 1), NZ['type']['se24'][0][i]) for t, i in (('SI', 9), ('FC', 10))]
MW = np.array([R9[f'g whiff {t}']['band']['mlb'] for t in T]); RW = np.array([R9[f'g whiff {t}']['band']['no_farther'] for t in T]) + abs(WT - MW); share = lambda B: [100 * (abs(B[k][j]) @ wt(k, j)) / (abs(T9[k][j]) @ wt(k, j)) for _, k, j, _ in GO]; gap4 = lambda A: {k: abs(A[k] - TM[k]) @ W4[k] for k in A}
HO = [float(x) for x in E_('HOLD', '0,0,0.2').split(',')]; LIM4 = dict(miss=3., foul=3.4, side=13.); MT = np.array(NZ['type']['swings'], float).reshape(2, 8).sum(0); MT /= MT.sum(); ST9 = lambda B: B['strikes'][0]
def res(p):
    A, B, w = state(p); r = [np.sqrt(W4[k]) * (A[k] - TM[k]) * c for k, c in (('miss', float(E_('WM', 1.))), ('foul', float(E_('WF', .8))), ('play', .5), ('side', .12))]
    r += [np.array([2.5 * max(0, (abs(B[k][j][i]) - l) / s + 3) ** 1 * .3 for _, k, j, i, l, s in LL]), np.array([.12 * max(0, a - g[3] + float(E_('ROOM', 8))) for a, g in zip(share(B), GO)]), 1.5 * np.maximum(0, abs(w - MW) - RW + .3), 2.5 * (ST9(B) - HO), [3 * max(0, abs(x) - 1) for x in HI(A)], [1.5 * max(0, A['miss'][5] - 16.5)], [100 * (np.array([p['r' + t] for t in T]) - R00) @ MT * .5]]
    r += [FW * .1 * FS * (fars(p) - FM[:, 0])] if FW else []
    g = [B[k][j] * np.sqrt(wt(k, j) / wt(k, j).sum()) * .5 for _, k, j, _ in GO]; return np.concatenate([np.atleast_1d(np.asarray(x, float)).ravel() for x in r + g])
R00 = np.log(c0)
def fit(var, x0):
    out = var.split('-')[1:]; p0 = dict(x0); same = {'call': float(E_('CALL', x0['call'])), 'XS': x0.get('XS', 0.), 'XC': x0.get('XC', 0.)}
    for o in out:
        if o == 'side': same['outside'] = 'inside'
        elif o == 'lowFast': same['lowFast'] = 0.
        elif o == 'round': same['round'] = 0.
        elif o == 'chase': same.update(xSI=.7, xFC=.7)
        elif o == 'xSI': same['xSI'] = .7
        elif o == 'xFC': same['xFC'] = .7
        elif o == 'types': same.update(SC='FF', X='FF')
        elif o == 'types2': same['SC'] = 'X'
        elif o in ('off', 'one', 'two', 'rise', 'height', 'at'): same[o] = 0.
        elif o == 'edges': same.update(up='inside', low='inside', outside='inside', lowFast=0.)
        elif o == 'meet': same.update(at=0., height=0., rise=0.)
        else: raise SystemExit('? ' + o)
    free = [k for k in PN if k not in same]
    def full(x): p = dict(zip(free, x)); p.update({k: v for k, v in same.items() if not isinstance(v, str)}); p.update({k: p[v] for k, v in same.items() if isinstance(v, str)}); return p
    sc = np.array([{'round': .5, 'xSI': .4, 'xFC': .4, 'rise': .03, 'height': .5, 'at': .3}.get(k, .1) for k in free]); CAP = [float(x) for x in E_('CAP', 'inf').split(',')]; hi = np.array([CAP[0] if k == 'xSI' else CAP[-1] if k == 'xFC' else np.inf for k in free]); r = least_squares(lambda x: res(full(x)), np.minimum([p0[k] for k in free], hi - 1e-3), bounds=(-np.inf, hi), x_scale=sc, diff_step=1e-3, max_nfev=int(E_('NF', 14))); return full(r.x), len(free), 2 * r.cost
NC = np.bincount(CC, minlength=128); HI = lambda A: [((A['miss'] - TM['miss'])[i] @ NC[i]) / NC[i].sum() for i in (np.arange(8) * 8 + 1, np.arange(8) * 8 + 2)]   # the high edge at our mix of types
def tell(p, n=''):
    A, B, w = state(p); g = gap4(A); s = share(B); near = sorted(((l - abs(B[k][j][i])) / e, nm, abs(B[k][j][i]), l) for nm, k, j, i, l, e in LL); hi = [B['place'][0][NZ['place']['names'].index(k)] for k in ('high, just off', 'high, just in', 'low, just in', 'low, just off')]
    print('%-34s cells: misses %.2f fouls %.2f in play %.2f side %.1f | FF low in %.1f | of today: places %.0f, fouls %.0f, play %.0f, by strikes %.0f %.0f %% | edges high %+.1f %+.1f low %+.1f %+.1f' % (n, g['miss'], g['foul'], g['play'], g['side'], A['miss'][5], *s, *hi)); print('      hitters apart %.2f; high edge, 493\'s count %+.1f %+.1f; misses by strikes %s; whiffs by type less limit %s; nearest (standard errors of room): %s' % (apart(model(p)[0]), *HI(A), B['strikes'][0].round(2), (abs(w - MW) - RW).round(2), '; '.join('%s %.2f of %.2f (%.1f)' % (b, c, e, a) for a, b, c, e in near[:6]))); f = fars(p); print('      misses far off less MLB: ' + '; '.join('%s %s' % (FN[i][:-3], ' '.join('%+.0f' % x if m > 29 else '.' for x, m in zip((f - FM[:, 0])[i:i + 4], FM[i:i + 4, 1]))) for i in range(0, 32, 4)) + ' | mean gap by MLB\'s swings %.2f' % (abs(f - FM[:, 0]) @ FM[:, 1] / FM[:, 1].sum())); return near
if __name__ == '__main__':
    print(ARM, SD, n_all, 'swings,', len(d['t']), 'used'); tell(q0, 'as played'); x0 = read(json.load(open(E_('INIT')))) if E_('INIT') else {**q0, 'at': -.72, 'height': 1.43, 'rise': .026, 'up': -.69, 'low': -.07, 'lowFast': -.2} if ARM == 'mend' else dict(q0); x0['call'] = float(E_('CALL', x0['call'])); tell(x0, 'the start'); O = {}
    for v in sys.argv[2:]:
        t0 = time.time(); p, n, c = fit(v, x0); O[v] = write(p, P0); near = tell(p, f'{v} ({n} numbers, {time.time() - t0:.0f} s, cost {c:.1f})'); print('     ', ' '.join('%s %.3g' % (k, p[k] if k in PN[:11] or k in ('off', 'call') else np.exp(p[k])) for k in PN), flush=True)
        json.dump(O, open(sys.argv[1], 'w'), indent=1)
