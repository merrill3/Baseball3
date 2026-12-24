# The next round's levers (fork2.md 3).   python3 next.py LAST_LEVERS.json LAST_ARM NEXT_LEVERS.json START_LEVERS.json [--far1] [--keep-reach] [--fitfar] [--mlbwhiff] [--fixaim: only the zone table moves, for the map]
# What the seasons of LAST_ARM read above the arithmetic (reader/sim.js, at LAST_LEVERS) is taken off MLB's numbers cell by cell, count by count and type by type; then the
# arithmetic is fitted to that: zone, zoneType, inside, the aim odds (target 8 inside), and reach from the seasons' whiffs. LAST_LEVERS {} = today's engine. LAST_LEVERS and LAST_ARM can be lists with commas: the rounds are averaged.
import sys, os, json, subprocess, numpy as np
np.seterr(invalid='ignore')
from nine import *
opt = [a for a in sys.argv[1:] if a.startswith('--')]; last, arm, out, start = [a for a in sys.argv[1:] if not a.startswith('--')]; S9 = os.environ['SCRATCH']; SEEDS = range(104, 110); d = H + '/out/seasons'; LG = os.environ.get('LG', '104,105,106,107').split(','); EACH = os.environ.get('EACH', '800')
L0, P = json.load(open(last.split(',')[-1])), json.load(open(start)); FAM = 'fscbbboo'; Fm = sorted(set(FAM)); SP = 'CPU.pitch.spots'; Z, ZT, IN = 'CPU.pitch.zone', 'CPU.pitch.zoneType', 'CPU.pitch.inside'
if '--far1' in opt: P[SP]['far'] = {t: 1 for t in T}
def sims(sets):                                                          # [(root, levers)] -> per set the pooled leagues
    jobs, res = [(i, lg) for i in range(len(sets)) for lg in LG], []; fs = []
    for i, (root, lev) in enumerate(sets): json.dump(lev, open(f'{S9}/lv{i}.json', 'w'))
    for a in range(0, len(jobs), 4):
        ps = [subprocess.Popen(['node', H + '/sim2.js', f'{S9}/{sets[i][0]}', f'{S9}/lv{i}.json', lg, EACH, f'{S9}/sm{i}-{lg}.json']) for i, lg in jobs[a:a + 4]]; assert all(p.wait() == 0 for p in ps)
    for i in range(len(sets)):
        q = [json.load(open(f'{S9}/sm{i}-{lg}.json')) for lg in LG]; g = lambda key, f: sum(np.array([[c[f] for c in r] for r in x[key]]).sum(0) for x in q)
        res.append(dict(x=g('cells','x')/g('cells','n'), h=U*g('cells','h')/g('cells','n'), cnt=100*g('cnt','zone')/g('cnt','n'), beh=100*g('beh','zone')/g('beh','n'), nb=g('beh','n'), hbp=1000*g('cells','hbp').sum()/g('cells','n').sum(), cw=100*g('cells','cw')/g('cells','n'), ws=100*g('cells','ws')/g('cells','n')))
    for r in res:
        for f in ('x', 'h'): r[f] = np.where(np.isfinite(r[f]), r[f], TG[f])                  # a cell no throw fell in: nothing to say
    return res
one = np.ones((1, 6)); se = lambda C, key: {k: v[0] for k, v in cellpool(C, one, key).items()}; ja, ca = load(d, 'today', SEEDS); A = se(ca, 'cells'); C4 = np.array(list(J['4 zone % by count']['target'].values())); B5 = np.array([T5[t]['target'] for t in T])
sw = lambda C: 100 * sum(np.array([c['waste'] for c in q['cells']]) for q in C) / sum(np.array([c['n'] for c in q['cells']]) for q in C); O_ = []
for lf, ar in zip(last.split(','), arm.split(',')):                      # one or more rounds: what each read above the arithmetic, averaged
    jb, cb = load(d, ar, SEEDS); lv = json.load(open(lf)); z = sims([('aim2' if SP in lv else 'today2', lv)])[0]; B = se(cb, 'cells'); hb = np.mean([j['line']['league.hbp_pct'] for j in jb]); O_.append(dict(x=B['x'] - z['x'], h=B['h'] - z['h'], cw=np.nan_to_num(B['cw'] - z['cw']), c=se(cb, 'cnt')['zone'] - z['cnt'], b=se(cb, 'beh')['zone'] - z['beh'], w=np.nan_to_num(sw(cb) - z['ws']), r=hb / z['hbp']))
av = lambda k: np.mean([o[k] for o in O_], axis=0); off = {'x': av('x'), 'h': av('h')}; oc, ob, oh, offw, ocw = av('c'), av('b'), av('r'), av('w'), av('cw'); print('seasons less arithmetic: count', oc.round(2).tolist(), 'behind', ob.round(2).tolist(), 'hit batters x', round(oh, 3))
MW = np.array([json.load(open(H + '/out/mlb.json'))['cells'][k]['waste']['value'] for k in K]); by = lambda v: np.array([np.average(np.nan_to_num(v[i*10:i*10+10]), weights=w[i*10:i*10+10]) for i in range(8)])
ty = np.repeat(np.arange(8), 10); sd = np.tile(np.repeat([0, 1], 5), 8); gr = np.tile(np.arange(5), 16); FI = np.array([Fm.index(FAM[t]) for t in ty])
X = np.zeros((80, 16 + 2 * len(Fm))); X[np.arange(80), 2 * ty + sd] = 1
for c in range(80):
    if gr[c] in (3, 0): X[c, 16 + 2 * FI[c] + (0 if gr[c] == 3 else 1)] = 1
def fit(lo, hi, y, t0, be0):                                             # least plain miss, no cell more than 0.6 in worse than today's (target 8 allows 1.0)
    best = None
    for st in range(3):
        be = be0 + np.random.default_rng(st).normal(0, .2 * st, X.shape[1]); m = np.zeros_like(be); v = m.copy()
        for it in range(5000):
            p = 1 / (1 + np.exp(-X @ be)); e = lo + p * (hi - lo) - y; ov = np.where(BIG, abs(e) - t0 - .5 > 0, False); g = X.T @ ((w * np.tanh(e / .1) + .05 * ov * np.sign(e)) * (hi - lo) * p * (1 - p)) + 1e-5 * be; m = .9 * m + .1 * g; v = .999 * v + .001 * g * g; be = np.clip(be - (.05 if it < 2500 else .01) * (m / (1 - .9 ** (it + 1))) / (np.sqrt(v / (1 - .999 ** (it + 1))) + 1e-9), -5, 5)
        p = 1 / (1 + np.exp(-X @ be)); e = lo + p * (hi - lo) - y; c = (w * abs(e)).sum() + 10 * (np.maximum(0, abs(e) - t0 - .6) * BIG).sum()
        if best is None or c < best[0]: best = (c, be)
    return best[1]
pack = lambda a, by: np.array([a[t][s] for t in T for s in (0, 1)] + [by[f][k] for f in Fm for k in (0, 1)], float); r2 = lambda v: round(float(v), 2)
def unpack(b): return {t: [r2(b[2*i]), r2(b[2*i+1])] for i, t in enumerate(T)}, {f: [r2(b[16+2*i]), r2(b[17+2*i])] for i, f in enumerate(Fm)}
Q = json.loads(json.dumps(P)); Q[SP]['family'] = dict(zip(T, FAM)); INT = 1.12
NIT = 4 if '--fitfar' in opt else 3
for it in range(NIT):
    s = Q[SP]; hiL, loL, in2 = (json.loads(json.dumps(Q)) for _ in range(3)); in2[IN] = Q[IN] + .03
    for q, k in ((hiL, 20), (loL, -20)): q[SP].update(arm={t: [k, k] for t in T}, low={t: [k, k] for t in T}, armBy={f: [0, 0] for f in Fm}, lowBy={f: [0, 0] for f in Fm})
    a, b = sims([('aim2', hiL), ('aim2', loL)]) if '--fixaim' not in opt else (None, None)
    if a is not None: bx = fit(b['x'], a['x'], TG['x'] - off['x'], abs(A['x'] - TG['x']), pack(s['arm'], s['armBy'])); bh = fit(b['h'], a['h'], TG['h'] - off['h'], abs(A['h'] - TG['h']), pack(s['low'], s['lowBy'])); s['arm'], s['armBy'] = unpack(bx); s['low'], s['lowBy'] = unpack(bh)
    in2[SP] = s
    c, c2 = sims([('aim2', Q), ('aim2', in2)]); dc = c['cnt'] + oc - C4; db = c['beh'] + ob - B5; db = db - (c['nb'] * db).sum() / c['nb'].sum(); h1, h2 = c['hbp'] * oh, c2['hbp'] * oh
    m = lambda f: round(float((w * abs(c[f] + off[f] - TG[f])).sum()), 2); worst = max(float((abs(c[f] + off[f] - TG[f]) - abs(A[f] - TG[f]))[BIG].max()) for f in ('x', 'h')); print(it, 'expected in seasons: place', m('x'), 'height', m('h'), 'worst cell', round(worst, 2), '; count off', dc.round(2).tolist(), 'behind off', (c['beh'] + ob - B5).round(2).tolist(), '; hit batters', round(h1, 2), 'at inside', Q[IN])
    dw = by(c['ws'] + offw - MW); print('   waste off by type', dw.round(2).tolist(), 'far', list(s['far'].values()), '; chase + waste mean miss', round(float((w * abs(np.nan_to_num(c['cw'] + ocw - TG['cw']))).sum()), 2))
    if it < NIT - 1 and '--fitfar' in opt: s['far'] = {t: round(float(np.clip(s['far'][t] - dw[i] * float(os.environ.get('FARGAIN', '.12')), .5, 2.5)), 2) for i, t in enumerate(T)}
    if it < NIT - 1: Q[Z] = np.minimum(np.array(Q[Z]) - dc.reshape(4, 3) / 57, .95).round(4).tolist(); Q[ZT] = {t: round(Q[ZT][t] - float(db[i]) / 57, 4) for i, t in enumerate(T)}; Q[IN] = Q[IN] if '--fixaim' in opt else round(float(np.clip(Q[IN] + .03 * (INT - h1) / (h2 - h1), 0, .15)), 4)
now = json.loads(subprocess.run(['node', '-e', f"const B=require('{S9}/today2/tools/lib/load.js').loadCore(),o={{}};for(const t of {T})o[t]=B.tune.TYPE[t].reach;console.log(JSON.stringify(o))"], capture_output=True, text=True, check=True).stdout); cur = {t: L0.get(f'TYPE.{t}.reach', now[t]) for t in T}
if '--fixaim' in opt: cur = {t: P[f'TYPE.{t}.reach'] for t in T}
elif '--keep-reach' not in opt:                                            # whiffs: the shift of a type's three lines that leaves the most room, in standard errors, over -37 points per unit of ln(reach), less for a type missed less
    BM = {l['id']: l['band']['mlb'] for l in R['lines'] if isinstance(l.get('band'), dict) and 'mlb' in l['band']}; V, _ = read(d, arm.split(',')[-1], 'today', SEEDS, 1000); rl = {v['id']: v for v in V}; old = [({v['id']: v['point'] for v in read(d, ar, 'today', SEEDS, 50)[0]}, json.load(open(lf))) for lf, ar in zip(last.split(','), arm.split(','))]; tr = np.linspace(-6, 6, 1201); print('whiffs, now -> aimed at:', end=' ')
    for t in T:
        q = [rl[k] for k in (f'g whiff {t}', f'g SP whiff {t}', f'g RP whiff {t}')]; sl = 37 * min(1, q[0]['point'] / 28 + .1); q = [dict(v, point=float(np.mean([o[v['id']] - sl * np.log(cur[t] / l.get(f'TYPE.{t}.reach', now[t])) for o, l in old]))) for v in q]; room = np.min([np.minimum(v['point'] + tr - v['lo'], v['hi'] - v['point'] - tr) / v['se'] for v in q], axis=0); sh = tr[int(room.argmax())]
        if '--mlbwhiff' in opt:                                               # MLB's level (starters' and relievers' misses balanced), as far as 3 standard errors of room allow (or most of the best room)
            m = -np.mean([v['point'] - BM[v['id']] for v in q[1:]]); okk = tr[room >= min(3., .8 * room.max())]; sh = float(np.clip(m, okk.min(), okk.max()))
        cur[t] = round(cur[t] * float(np.exp(-sh / sl)), 3); print(f"{t} {q[0]['point']:.2f}{sh:+.2f} (best room {room.max():.1f} se)", end='; ')
    print()
for t in T: Q[f'TYPE.{t}.reach'] = cur[t]
json.dump(Q, open(out, 'w'), indent=1); print(json.dumps({k: v for k, v in Q.items() if k != SP}))
