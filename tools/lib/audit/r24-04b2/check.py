# scatter.js beside seasons already stored: 459's cells (seeds 104-109, before steps 3 and 4) and 476's zone % (110-121).   python3 -I check.py TODAY.json BUILD.json
import sys, json, os, glob, numpy as np
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; G = ['ahead','even','behind','two strikes','3-0']
a, b = (json.load(open(f)) for f in sys.argv[1:3]); p5 = json.load(open(A + '/r24-02b/out/head/part5.json'))['cells']; HE = 12 * (1.9 - 2 * 1.45 / 12)
key = [f'recorded|{t}|{s}|{g}' for t in T for s in ('same','opp') for g in G]; get = lambda n: np.array([p5[k][n]['2021-26']['est'] or 0 for k in key]); n = np.array([p5[k]['x_mean']['2021-26']['n'] for k in key], float); w = n / n.sum()
arr = lambda q, f: np.array([f(c) for c in q])
print('beside 459 (its cells, weighted by its pitches): mean plain gap | signed')
for nm, th, me in (('place, in', get('x_mean'), arr(a['cells'], lambda c: c['x'])), ('height, in', HE * get('h_mean'), HE * arr(a['cells'], lambda c: c['h'])), ('chase + waste, points', get('chase') + get('waste'), arr(a['cells'], lambda c: c['cw'])), ('heart, points', get('heart'), arr(a['cells'], lambda c: c['heart'])), ('waste, points', get('waste'), arr(a['cells'], lambda c: c['waste']))):
    d = me - th; print(f'  {nm:24s} {np.nansum(w * abs(d)):.2f} | {np.nansum(w * d):+.2f}')
def seasons(arm): return [json.load(open(f)) for f in sorted(glob.glob(f'{A}/r24-04b/out/seasons/{arm}-1[12]*.json'))]
for arm, q in (('head', a), ('build', b)):
    S = seasons(arm); 
    if not S: print(arm, 'no seasons'); continue
    z = np.mean([s['count']['zone'] for s in S], 0); me = arr(q['byCount'], lambda c: c['zone']); print(arm, len(S), 'seasons: zone % by count, mine less theirs', np.round(me - z, 1), 'mean', round(float(np.mean(me - z)), 2))
    zt = np.array([np.mean([s['types'][t]['zone'] for s in S]) for t in T]); print('   by type', dict(zip(T, np.round(arr(q['byType'], lambda c: c['zone']) - zt, 1).tolist())), ' use', dict(zip(T, np.round(100 * arr(q['byType'], lambda c: c['n']) / sum(c['n'] for c in q['byType']) - np.array([np.mean([s['types'][t]['usage'] for s in S]) for t in T]), 1).tolist())))
