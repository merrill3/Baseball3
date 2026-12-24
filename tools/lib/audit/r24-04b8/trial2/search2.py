# The best point the brief's levers can reach, by arithmetic: reach by type, the shares with one and two strikes (and, with --zero, with none), chosen for the highest chance that every line they move is inside at 24 seasons.
#   python3 search2.py PIT_DIR ARM ARM_LEVERS.json SWING_LEVERS.json SEEDS OUT.json [--thin=K: one swing in K, all shifted by what was played] [--zero] [--contact=mean reach may count as this share of its effect on contact]
# Misses: exact, every swing's own mean, spread and reach (probe2.py), shifted by what was played less worked out. Contact (BABIP, runs, run value by type): slopes.py's lines, on reach alone. Noise: each line's own season-to-season spread of (ARM less today), over 24 seasons drawn from 12.
import sys, os, io, json, runpy, contextlib, math, numpy as np; from numpy.linalg import lstsq
H = os.path.dirname(os.path.abspath(__file__)); pos = [a for a in sys.argv[1:] if a[:2] != '--']; PD, ARM, LV, SW, SD, OUT = pos; zero = '--zero' in sys.argv
argv0 = sys.argv; sys.argv = ['fit8.py', PD, ARM, LV, SD]; sys.path.insert(0, H + '/..')
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path(H + '/../fit8.py')
d, T, Phi, c, t = g['d'], g['T'], g['Phi'], g['c'], g['t']; q = d['sw']; seeds = [int(x) for x in SD.split(',')]; w = np.concatenate([np.fromfile(f'{PD}/{ARM}-{s}.swg', '<f4').reshape(-1, 8) for s in seeds]).astype(float); B = json.load(open(SW)); W = B['CPU.swing.type']; L = json.load(open(LV)); st, ty = w[:, 1].astype(int), t[q]
wt = np.clip(g['P'](np.ravel(B['CPU.swing.line']), np.ravel(B['CPU.swing.take']), np.array([W[k]['lean'] for k in T]), np.log([W[k]['take'] for k in T]), np.array([W[k]['two'] for k in T])) / np.maximum(g['p0'], 1e-6), 0, 5)[q]
S = np.load(H + '/surfw.npz')['p'] / 1000.; i, j = np.clip(np.round((d['u'] + 3.5) / .05), 0, 140).astype(int), np.clip(np.round((d['z'] + .45) / .05), 0, 120).astype(int); M = S[c, t, i, j][q]; mu, f0, r0 = w[:, 2], w[:, 3] * w[:, 4], w[:, 5]; RT = np.array([g['REACH'][k] for k in T]); RA = np.array([L[f'TYPE.{k}.reach'] for k in T]); one0, two0 = L['SWING.oneStrike'], L['SWING.twoStrike'][0]
keep = np.random.default_rng(1).random(len(st)) < 1 / float(next((a[7:] for a in argv0 if a[:7] == '--thin='), 1)); st, ty, wt, M, mu, f0, r0 = [v[keep] for v in (st, ty, wt, M, mu, f0, r0)]
def rates(x):                                                          # x: reach by type, log % from today; shares with none, one, two strikes
    s = f0 * np.array([x[8], x[9] / one0, x[10] / two0])[st]; r = r0 * (RT * np.exp(x[:8] / 100) / RA)[ty]; m = np.where(r0 <= 0, 1, 1 - Phi((r - mu) / s) + Phi((-r - mu) / s)); return 100 * np.bincount(ty, m * wt, 8) / np.bincount(ty, wt, 8), 100 * np.bincount(st, (m - M) * wt, 3) / np.bincount(st, wt, 3)
rd = lambda a, e: [json.load(open(f'{H}/out/seasons/{a}-{s}{e}.json')) for s in range(104, 116)]; A, H0, Aw, Hw = rd(ARM, ''), rd('today', ''), rd(ARM, '.w8'), rd('today', '.w8'); mw = np.array(json.load(open(H + '/mlbw.json'))['swings'], float); mw /= mw.sum(); R = {l['id']: l.get('band') for l in json.load(open(H + '/rule.json'))['lines']}
col = lambda J, f: np.array([f(k) for k in J], float); se = lambda v: v.std(ddof=1) * (1 / 24 + 1 / 12) ** .5; wh = lambda J: col(J, lambda k: [k['types'][n]['whiff'] for n in T]); rv = lambda J: col(J, lambda k: [k['types'][n]['rv100'] for n in T]); ms = lambda J: (lambda v: 100 * (v[..., 1] - v[..., 2]) / v[..., 0])(col(J, lambda k: k['strikes']))
xa = np.r_[100 * np.log(RA / RT), 1, one0, two0]; w0 = wt; wt = np.ones(len(w0)); pa = rates(xa); wt = w0; now = json.loads(json.dumps(0)); offT = wh(A)[[s - 104 for s in seeds]].mean(0) - pa[0]; offS = ms(Aw)[[s - 104 for s in seeds]].mean(0) - pa[1]   # what these seeds played less what was worked out
lab, se_ = [], []; h = wh(H0).mean(0); bandT = [(R['g whiff ' + n]['mlb'] - d_, R['g whiff ' + n]['mlb'] + d_) for k, n in enumerate(T) for d_ in [abs(h[k] - R['g whiff ' + n]['mlb']) + R['g whiff ' + n]['no_farther']]]
hv = rv(H0).mean(0); bandV = []
for k, n in enumerate(T): b = R['v ' + n]; lo, hi = b['mlb']; f = max(0, lo - hv[k], hv[k] - hi) + b['no_farther']; bandV.append((lo - f, hi + f))
use = col(H0, lambda k: [k['types'][n]['bip'] for n in T]).sum(0); use /= use.sum(); IC, SL = [float(next((a[5:] for a in argv0 if a[:5] == '--ff='), .148)), .168, float(next((a[5:] for a in argv0 if a[:5] == '--fc='), .138)), -.105, -.148, -.300, -.195, -.379], [-.0317, -.0120, -.0189, -.0075, -.0030, -.0068, -.0133, .0025]; ba, ru = col(H0, lambda k: k['line']['babip']).mean(), col(H0, lambda k: k['line']['league.runs']).mean(); hm = abs(ms(Hw).mean(0)) @ mw
seT, seV = [se(wh(A)[:, k] - (wh(H0)[:, k] if 0 else 0)) for k in range(8)], [se(rv(A)[:, k]) for k in range(8)]; seB = se(col(A, lambda k: k['line']['babip']) - col(H0, lambda k: k['line']['babip'])); seR = se(col(A, lambda k: k['line']['league.runs'])); seM = 100 / hm * se(ms(Aw).mean(1) - 0) / 2
P1 = lambda v, b, s: max(1e-9, .5 * (math.erf((b[1] - v) / s / 2 ** .5) - math.erf((b[0] - v) / s / 2 ** .5))); share = float(next((a[10:] for a in argv0 if a[:10] == '--contact='), 1))
def look(x):
    a, b = rates(x); a, b = a + offT, b + offS; e = x[:8] @ use; o = {'whiff ' + n: (a[k], bandT[k], seT[k]) for k, n in enumerate(T)}; o.update({'v ' + n: (hv[k] + IC[k] + SL[k] * x[k] * share, bandV[k], seV[k]) for k, n in enumerate(T)}); o['BABIP'] = (ba + .0006 - .00121 * e * share, tuple(ba + v for v in (-R['g BABIP']['head'], R['g BABIP']['head'])) if isinstance(R['g BABIP'], dict) else tuple(R['g BABIP']), seB); o['runs'] = (ru + .022 - .0263 * e * share, tuple(R['g runs']) if isinstance(R['g runs'], list) else (0, 99), seR); o['misses by strikes, % of today'] = (100 * abs(b) @ mw / hm, (-99, 50), seM); return o, b
def cost(x): o, b = look(x); return -sum(math.log(P1(*v)) for v in o.values()) + .004 * ((x[:8] - x[:8].mean()) ** 2).sum() ** .5 + .05 * (abs(b) @ mw)
from itertools import product
x = np.r_[np.full(8, -4.), 1, .94, .75]; free = list(range(8)) + ([8] if zero else []) + [9, 10]; step = np.r_[np.full(8, 1.5), .02, .02, .02]; best = cost(x)
for it in range(60):                                                   # pattern search, one number at a time, then the whole reach together
    was = best; moves = [np.eye(11)[k] * step for k in free] + [np.r_[np.ones(8), 0, 0, 0] * step, np.r_[np.zeros(9), 1, 1] * step, np.r_[-np.ones(8), 0, -1, -1] * step] + ([np.r_[np.zeros(8), 1, 1, 1] * step] if zero else [])
    for m in moves:
        for s in (1, -1):
            while (v := cost(x + s * m)) < best - 1e-6: x = x + s * m; best = v
    if was - best < 1e-3: step = step / 2
    if step[0] < .1: break
o, b = look(x); print(('with a share for no strikes too' if zero else "the brief's levers"), '| reach, % from today', ' '.join('%s %+.1f' % z for z in zip(T, x[:8])), '| shares %.3f %.3f %.3f' % tuple(x[8:]), '| misses by strikes less MLB', ' '.join('%+.2f' % v for v in b)); ch = 1
for k, (v, bd, s) in sorted(o.items(), key=lambda z: P1(*z[1])): ch *= P1(v, bd, s); print(f'  {k:32s} {v:8.4f} [{bd[0]:.4f}, {bd[1]:.4f}]  alone {100 * P1(v, bd, s):.0f} %') if P1(v, bd, s) < .97 else 0
print('  all of these together %.0f %% (as if separate)' % (100 * ch)); N = dict(B); [N.__setitem__(f'TYPE.{k}.reach', round(float(RT[n] * np.exp(x[n] / 100)), 4)) for n, k in enumerate(T)]; N['SWING.oneStrike'] = round(float(x[9]), 4); N['SWING.twoStrike'] = [round(float(x[10]), 4), 1]
if zero: N['SWING.noStrike'] = round(float(x[8]), 4)
json.dump(N, open(OUT, 'w'))
