# The noise of a type's miss at 12 seasons a side: two standard errors of (build less today), from today's six saved seasons, with MLB's own (games drawn whole: x 1.15 on the plain error, measured below); and the engine before 4b5, whose average misses 4b5's gates were halves of.   python3 -I noise8.py AUDIT_DIR SITE_PACKAGES MLB.npz -> noise8.json
import sys, json, glob; A = sys.argv[1]; sys.path[:0] = [A + '/r24-04b5/reader', A + '/r24-04b8']; sys.path.append(sys.argv[2]); from lib import *
D = A + '/r24-04b8/'; J = [json.load(open(f'{D}out/seasons/today-{s}.s8.json')) for s in range(104, 110)]; M = mlb(sys.argv[3], [2024, 2025]); two = M['s'] == 2; o = {}; rg = np.random.default_rng(1); u, g = np.unique(M['gm'], return_inverse=True)
for k, m in (('off', M['off']), ('in', M['zone']), ('off2', M['off'] & two), ('in2', M['zone'] & two)):
    v = np.array([j[k] for j in J]); mi = 100 * (v[..., 1] - v[..., 2]) / v[..., 0]; sd = mi.std(0, ddof=1); se = []
    for t in range(8):
        q = m & (M['t'] == t); a, b = np.bincount(g[q], M['sw'][q], len(u)), np.bincount(g[q], minlength=len(u)); W = rg.multinomial(len(u), np.ones(len(u)) / len(u), 200); x = 100 * (W @ a) / (W @ b); se.append(x.std())
    o[k] = np.round(2 * np.sqrt(2 * sd ** 2 / 12 + np.array(se) ** 2), 2).tolist(); o[k + ' n'] = [int((m & (M['t'] == t)).sum()) for t in range(8)]; print(k, 'today', mi.mean(0).round(1), 'season sd', sd.round(2), 'MLB se', np.round(se, 2), 'noise', o[k], 'average', round(float(abs(mi.mean(0)) @ np.array(o[k + ' n']) / sum(o[k + ' n'])), 2))
for k, f in (('chase sd', lambda j: j['spread']['chase sd']), ('K sd', lambda j: j['spread']['K sd']), ('Discipline', lambda j: j['worth']['Discipline']), ('Command', lambda j: j['worth']['Command']), ('looking', lambda j: 100 * j['k'][1] / j['k'][0]), ('swinging', lambda j: 100 * j['k'][2] / j['k'][0]), ('together', lambda j: 100 * (j['k'][1] + j['k'][2]) / j['k'][0])):
    v = np.array([f(j) for j in J]); o[k] = round(float(2 * v.std(ddof=1) * (2 / 12) ** .5), 3); print(k, v.round(2), 'mean %.2f' % v.mean(), 'noise', o[k])
S_ = A + '/r24-04b5/out/seasons/'; ml = json.load(open(A + '/r24-04b5/mlb.json')); wc, ws = np.array(ml['calls n'], float), np.array(ml['in n'] + ml['off n'], float); ms = lambda v: 100 * (v[..., 1] - v[..., 2]) / v[..., 0]
for a, ss in (('today', range(104, 110)), ('jhead', range(233, 257)), ('r4', range(104, 110)), ('jbuild', range(233, 257))):
    Q = [json.load(open(f'{S_}{a}-{s}.sum.json')) for s in ss]; p = lambda k: np.array([q[k] for q in Q], float).sum(0); r = (abs(ms(p('calls'))) @ wc / wc.sum(), abs(np.r_[ms(p('in')), ms(p('off'))]) @ ws / ws.sum()); print('4b5 average miss, points', a, 'calls %.3f swings %.3f' % r); o['old ' + a] = [round(float(x), 3) for x in r]
rv = {}; 
for t in T: v = np.array([json.load(open(f'{D}out/seasons/today-{s}.json'))['types'][t]['rv100'] for s in range(104, 110)]); rv[t] = [round(float(v.mean()), 3), round(float(2 * v.std(ddof=1) * (2 / 12) ** .5), 3)]
o['rv'] = rv; print('run value a 100, today and noise', rv); json.dump(o, open(D + 'noise8.json', 'w'), indent=1)
