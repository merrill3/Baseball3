# The nine targets on stored seasons (fork2.md 2 and 4): every line, its room in standard errors, and the chance that all pass at twelve seasons.
#   python3 nine.py SEEDS ARM [ARM ...] [--head=today] [--dir=out/seasons] [--draws=4000] [--all] [--json=OUT]     a point against today's engine on the same seeds
import sys, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(H + '/targets.json')); G = json.load(open(H + '/out/ground.json')); R = json.load(open(H + '/../r24-04b/rule.json')); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; K = list(J['cells']); U = 21.615
w8 = np.array([J['cells'][k]['weight'] for k in K]); w = w8 / w8.sum(); BIG = w8 >= .1; TG = {'x': np.array([J['cells'][k]['place'] for k in K]), 'h': U * np.array([J['cells'][k]['height'] for k in K]), 'cw': np.array([J['cells'][k]['chase_waste'] for k in K]), 'zone': np.array([J['cells'][k]['zone'] for k in K])}
T5, T7 = J['5 zone % behind by type'], J['7 ground balls by type']; USE = np.array([G[t]['use'] for t in T]); USE = USE / USE.sum(); GM = np.array([G[t]['mlb'] for t in T]); GA = np.array([T7[t]['allowance'] for t in T]); SIX = USE * (np.arange(8) > 1); SIX = SIX / SIX.sum()
def load(d, arm, seeds): return [json.load(open(f'{d}/{arm}-{s}.json')) for s in seeds], [json.load(open(f'{d}/{arm}-{s}.cells.json')) for s in seeds]
def at(j, p):
    for k in p.split('/'): j = j[int(k)] if isinstance(j, list) else j[k]
    return j
def value(j, read):
    s, sg = 0., 1
    for q in read.split(' '): 
        if q in '+-': sg = 1 if q == '+' else -1
        else: s += sg * at(j, q)
    return s
def cellpool(C, W, key='cells'):
    g = lambda f: W @ np.array([[c[f] for c in q[key]] for q in C], float); n = g('n'); return {'x': g('x') / n, 'h': U * g('h') / n, 'cw': 100 * g('cw') / n, 'zone': 100 * g('zone') / n, 'n': n}
def lines(d, arm, head, seeds, W):                                     # W: draws x seasons, counts.   -> [(target, id, value, today's, lo, hi)], each an array over the draws
    (B, bc), (A, ac) = load(d, arm, seeds), load(d, head, seeds); assert all(j['align'] == 0 and c['edge'] == 0 for j, c in zip(A + B, ac + bc)); W = np.array(W, float); m = W.sum(1); O = []; mean = lambda v: W @ np.array(v, float) / m
    add = lambda t, i, v, h, lo, hi: O.append((t, i, *(np.broadcast_to(np.asarray(q, float), (len(W),)) for q in (v, h, lo, hi))))
    b, a = cellpool(bc, W), cellpool(ac, W); mm = lambda c, f: (w * abs(c[f] - TG[f])).sum(1)
    for t, f, n, L in ((1, 'x', 'place, mean miss, in', 1.), (2, 'h', 'height, mean miss, in', 1.), (3, 'cw', 'chase + waste, mean miss, points', 2.)): add(t, n, mm(b, f), mm(a, f), -np.inf, L)
    q = subprocess.run([sys.executable, H + '/../r24-04b/reader.py'], input=json.dumps(dict(dir=os.path.abspath(d), head=head, build=arm, seeds=list(seeds), sets=W.tolist())), text=True, capture_output=True, check=True); X = json.loads(q.stdout)
    for l in R['lines']:
        if not l.get('read') or l['kind'] == 'read': continue
        if l['read'] == 'reader': v, h = (np.array(X[l['id']][k]) for k in ('build', 'head'))
        else: v, h = (mean([value(j, l['read']) for j in S]) for S in (B, A))
        z = l['band']
        if isinstance(z, list): lo, hi = (-np.inf if z[0] is None or (z[0] == 0 and l['read'] == 'reader') else z[0]), (np.inf if z[1] is None else z[1])
        elif 'head' in z: lo, hi = h - z['head'], h + z['head']
        else: r = np.maximum(abs(h - z['mlb']) + z['no_farther'], z.get('or_within', 0)); lo, hi = z['mlb'] - r, z['mlb'] + r
        add(4 if l['id'][:2] in ('1 ', '2 ') else 6, l['id'], v, h, lo, hi)
    vb, va = cellpool(bc, W, 'beh')['zone'], cellpool(ac, W, 'beh')['zone']
    for i, t in enumerate(T): L = T5[t]['limit, points']; add(5, 'zone % behind, ' + t, vb[:, i], va[:, i], T5[t]['target'] - L, T5[t]['target'] + L)
    gb, ga = (np.array([mean([j['types'][t]['ground'] for j in S]) for t in T]).T for S in (B, A))
    for i, t in enumerate(T): r = abs(ga[:, i] - GM[i]) + GA[i]; add(7, 'ground balls, ' + t, gb[:, i], ga[:, i], GM[i] - r, GM[i] + r)
    for n, u in (('ground balls, mean miss', USE), ('ground balls, mean miss, six types', SIX)): x, y = (abs(g - GM) @ u for g in (gb, ga)); add(7, n, x, y, -np.inf, y + .1)
    for f, n in (('x', 'place'), ('h', 'height')): e = (abs(b[f] - TG[f]) - abs(a[f] - TG[f])); add(8, 'no cell worse, ' + n + ', in', np.where(BIG, e, -99).max(1), 0, -np.inf, 1.)
    add(9, 'hit batters, % of plate appearances', *(mean([j['line']['league.hbp_pct'] for j in S]) for S in (B, A)), .97, 1.27); return O
def draws(n, k, m=12, seed=1):
    r = np.random.default_rng(seed); W = np.zeros((k, n)); 
    for t in range(k): W[t] = np.bincount(r.integers(0, n, n)[r.integers(0, n, m)], minlength=n)
    return W
def read(d, arm, head, seeds, k=4000):
    n = len(seeds); P, D = lines(d, arm, head, seeds, np.ones((1, n))), lines(d, arm, head, seeds, draws(n, k)); out, allok = [], np.ones(k, bool)
    for (t, i, v, h, lo, hi), (_, _, v2, h2, lo2, hi2) in zip(P, D):
        ok2 = (v2 >= lo2) & (v2 <= hi2); allok &= ok2; room = np.minimum(v - lo, hi - v)[0]; sd = float(np.minimum(v2 - lo2, hi2 - v2).std()); out.append(dict(target=t, id=i, point=float(v[0]), today=float(h[0]), lo=float(lo[0]), hi=float(hi[0]), ok=bool(room >= 0), room=float(room), se=sd, z=float(room / sd) if sd else 99., alone=float(ok2.mean())))
    return out, float(allok.mean())
if __name__ == '__main__':
    pos = [a for a in sys.argv[1:] if not a.startswith('--')]; opt = dict((a[2:].split('=') + [True])[:2] for a in sys.argv[1:] if a.startswith('--')); a, b = map(int, pos[0].split('-')); seeds = range(a, b + 1); d = opt.get('dir', H + '/out/seasons'); keep = {}
    for arm in pos[1:]:
        V, c = read(d, arm, opt.get('head', 'today'), seeds, int(opt.get('draws', 4000))); keep[arm] = dict(chance=c, lines=V); bad = [v for v in V if not v['ok']]
        print(f"\n== {arm}, seasons {pos[0]}: {len(V)} lines, {len(bad)} missed; chance that all pass at 12 seasons {100 * c:.0f} %"); byt = {t: [v for v in V if v['target'] == t] for t in range(1, 10)}
        print('   by target:', ', '.join(f"{t}: {'pass' if all(v['ok'] for v in byt[t]) else 'MISS ' + str(sum(not v['ok'] for v in byt[t]))}" for t in byt))
        for v in (V if 'all' in opt else sorted(V, key=lambda v: v['z'])[:int(opt.get('show', 16))]): print(f"   {v['target']} {v['id']:38s} {v['point']:8.3f} (today {v['today']:7.3f})  [{v['lo']:.3f}, {v['hi']:.3f}] {'pass' if v['ok'] else 'MISS'}  room {v['room']:+.3f} = {v['z']:+.1f} se, alone {100 * v['alone']:.0f} %")
    if 'json' in opt: json.dump(keep, open(opt['json'], 'w'), indent=1)
