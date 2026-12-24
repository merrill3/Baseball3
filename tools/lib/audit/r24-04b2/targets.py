# targets.json: every target and limit of 04b2-aim.md, fixed before a season is played; and the arithmetic point read against them.   python3 -I targets.py [AIMED.json ... -- TODAY.json ...]
import sys, json, os, glob, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); O = lambda f: json.load(open(f'{here}/out/{f}.json')); M, GR = O('mlb'), O('ground'); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; r2 = lambda v: round(float(v), 2)
K = list(M['cells']); w = np.array(M['weight']['2024-26'], float); w /= w.sum(); U = M['height unit, in']
R = [json.load(open(f))['detail']['byType'] for f in sorted(glob.glob(here + '/../r23k4o/out/tables/head-s3*.json'))]; sd = {t: float(np.std([q[t + '|behind']['zone'] for q in R], ddof=1)) if t + '|behind' in R[0] else None for t in T}; sd['ST'] = max(v for v in sd.values() if v)
band = {t: max(1., 2 * (M['behind'][t]['wobble'] ** 2 + sd[t] ** 2 / 12) ** .5) for t in T}; rule = json.load(open(here + '/../r24-04b/rule.json')); c4 = [54.5, 45.6, 32.6, 55.8, 50.6, 38.1, 59.6, 56.9, 47.2, 63.3, 62.3, 59.0]
zt = {x['count']: x for x in json.load(open(here + '/../r24-04b/out/mlb.json'))['target']}
J = {'schema': 'b3-aim-targets/1', 'written': 'before any season of step 4b2 was played', 'read on': 'seeds 110-121 pooled, today and build on the same seeds; all targets at one point; a near miss is not a pass',
 'definitions': {'place': "plate_x in inches toward the pitcher's arm side", 'height': f'(plate_z - bottom) / (top - bottom) of the rule zone: each batter\'s own in MLB, 1.7208 to 3.3792 ft in the engine; x {U:.3f} for inches', 'zone': 'rule zone padded by the ball: heart + shadow in', 'chase + waste': 'attack zone beyond 1.33', 'groups': 'ahead 0-1; even 0-0 1-1; behind 1-0 2-0 2-1 3-1; two strikes; 3-0', 'mean miss': "plain misses weighted by MLB's pitches in the cell, 2024-26 (weight, % of pitches)"},
 '1 place': {'limit, in': 1.0}, '2 height': {'limit, in': 1.0}, '3 chase + waste': {'limit, points': 2.0},
 'cells': {k: {'weight': round(100 * w[i], 3), 'place': r2(M['cells'][k]['x']['value']), 'height': round(M['cells'][k]['h']['value'] / U, 4), 'chase_waste': r2(M['cells'][k]['cw']['value']), 'zone': r2(M['cells'][k]['zone']['value']), 'seasons': [M['cells'][k][m]['seasons'] for m in ('x', 'h', 'cw')]} for i, k in enumerate(K)},
 '4 zone % by count': {'target': {k: round(zt[k]['value'], 2) for k in zt}, 'limits': "step 4b's gates: mean miss 0.35, each count 1.5, 3-0 2.5", 'from': 'tools/lib/audit/r24-04b/rule.json and out/mlb.json, as 476c left them'},
 '5 zone % behind by type': {'behind': 'more balls than strikes, 3-0 and 3-2 with them', **{t: {'target': r2(M['behind'][t]['value']), 'limit, points': r2(band[t]), 'seasons': M['behind'][t]['seasons'], 'wobble': r2(M['behind'][t]['wobble']), 'engine season sd': r2(sd[t])} for t in T}},
 '6 everything else': "every other season line of step 4b's rule as step 4b was judged with it (477): rule.json with 476c's readings; no band moved",
 '7 ground balls by type': {'definition': 'balls in play under 10 degrees, no bunts (the by-pitch card)', 'limit': "each type no farther from MLB than today's engine (step 4b's twelve numbers) on the same seeds", **{t: {'MLB': r2(GR[t]['mlb']), 'today, 110-121': r2(GR[t]['today']), 'largest miss allowed': r2(abs(GR[t]['today'] - GR[t]['mlb'])), 'seasons': GR[t]['seasons']} for t in T},
   'for the architect, not in force': "mean plain miss over the eight types, weighted by use, no farther than today's; and no type more than 1.5 points farther than today's"}}
json.dump(J, open(here + '/targets.json', 'w'), indent=1); print({t: (J['5 zone % behind by type'][t]['target'], J['5 zone % behind by type'][t]['limit, points']) for t in T}); print(J['4 zone % by count'])
if '--' in sys.argv:
    cut = sys.argv.index('--'); D = np.load(os.environ['LAND'])['H'] if 'LAND' in os.environ else None
    for n, fs in (('aim point', sys.argv[1:cut]), ('today', sys.argv[cut + 1:])):
        q = [json.load(open(f)) for f in fs]
        def pool(key, f): a = np.array([[c['n'] for c in x[key]] for x in q]); v = np.array([[c[f] or 0 for c in x[key]] for x in q]); return (a * v).sum(0) / a.sum(0)
        mm = lambda v, m, u=1: float((w * abs(v * u - np.array([M['cells'][k][m]['value'] for k in K]))).sum())
        ct = pool('byCount', 'zone') - np.array(list(J['4 zone % by count']['target'].values())); cw4 = np.array(json.load(open(here + '/../r24-04b/out/mlb.json'))['weight']); bh = pool('behind', 'zone') - np.array([M['behind'][t]['value'] for t in T]); N = sum(x['behindAll']['n'] for x in q); al = lambda f: sum(x['behindAll'][f] * x['behindAll']['n'] for x in q) / N
        print(f"{n}: place {mm(pool('cells', 'x'), 'x'):.2f}, height {mm(pool('cells', 'h'), 'h', U):.2f}, chase + waste {mm(pool('cells', 'cw'), 'cw'):.2f}; by count mean {float((cw4 * abs(ct)).sum()):.2f}, largest {abs(ct).max():.1f}; behind by type", dict(zip(T, bh.round(1).tolist())), f"; behind {al('zone'):.1f}, aimed in {al('aimIn'):.1f}, of those landing in {al('keep'):.1f}")
        if D is not None:
            for k in ('FC|same|even', 'SL|same|two strikes', 'CH|opp|even', 'CH|opp|two strikes'): i = K.index(k); print('   ', k, f"arm half {pool('cells', 'arm')[i]:.0f} % (MLB {100 * D[i][40:].sum() / D[i].sum():.0f}); low half {pool('cells', 'lowH')[i]:.0f} % (MLB {100 * D[i][:, :40].sum() / D[i].sum():.0f})")
