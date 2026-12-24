# The aim numbers fitted to MLB's cells by arithmetic (scatter.js), no season played.   python3 fit.py AIM_COPY OUT/mlb.json WORK OUT.json [rounds]
# Place is a straight line in the chance of the arm side and height in the chance of low, so two throws of every cell (all arm and low, all glove and high)
# give both lines; the odds follow by least squares on MLB's weights. zone, zoneType and far are then moved toward MLB's zone % by count, zone % behind by
# type and chase + waste by type, and the lines drawn again.
import sys, json, subprocess, os, numpy as np
copy, mlb, work, out = sys.argv[1:5]; rounds = int(sys.argv[5]) if len(sys.argv) > 5 else 4; here = os.path.dirname(os.path.abspath(__file__)); each = os.environ.get('EACH', '900')
M = json.load(open(mlb)); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; K = list(M['cells']); w = np.array(M['weight']['2024-26'], float); w /= w.sum(); U = M['height unit, in']; HE = 1.9 - 2 * 1.45 / 12
tg = {m: np.array([M['cells'][k][m]['value'] for k in K]) for m in ('x', 'h', 'zone', 'cw', 'heart')}; CNT = np.array([54.54, 45.6, 32.6, 55.8, 50.6, 38.1, 59.6, 56.9, 47.2, 63.3, 62.3, 59.0])   # by count: 476's gate table
BEH = np.array([M['behind'][t]['value'] for t in T]); fam = dict(zip(T, 'ffbbbboo'))
fam['FC'] = 'f'; fam['SI'] = 's'; F = sorted(set(fam.values())) if os.environ.get('FAM') == 'sinker' else None
if F is None: fam['SI'] = 'f'; F = ['f', 'b', 'o']
R = json.load(open(here + '/out/reach.json')); across = {t: round(float(np.average([R[k]['across'] for k in K[i*10:i*10+10]], weights=w[i*10:i*10+10])) / 100, 2) for i, t in enumerate(T)}
st = json.load(open(os.environ['START'])) if 'START' in os.environ else dict(zone=[[0.5967, 0.4829, 0.2982], [0.6390, 0.5577, 0.3934], [0.6891, 0.6651, 0.5186], [0.6732, 0.6931, 0.6683]], zoneType=None, far={t: 1. for t in T})
if st['zoneType'] is None: st['zoneType'] = json.loads(subprocess.run(['node', '-e', f"const {{loadCore}}=require('{copy}/tools/lib/load.js');console.log(JSON.stringify(loadCore().tune.CPU.pitch.zoneType))"], capture_output=True, text=True, check=True).stdout)
def run(jobs):
    ps = [subprocess.Popen(['node', here + '/scatter.js', copy, f'{work}/f{i}.json', f'--league={lg}', f'--each={each}', '--levers=' + json.dumps(lev)], stdout=subprocess.DEVNULL) for i, (lg, lev) in enumerate(jobs)]
    assert all(p.wait() == 0 for p in ps); return [json.load(open(f'{work}/f{i}.json')) for i in range(len(jobs))]
def levers(arm, low, armBy, lowBy): return {'CPU.pitch.zone': st['zone'], 'CPU.pitch.zoneType': st['zoneType'], 'CPU.pitch.spots': dict(arm=arm, low=low, armBy=armBy, lowBy=lowBy, family=fam, across=across, far=st['far'])}
def pool(rs, key, f): n = np.array([[c['n'] for c in r[key]] for r in rs]); v = np.array([[c[f] or 0 for c in r[key]] for r in rs]); return (n * v).sum(0) / n.sum(0)
flat = lambda v: ({t: [v, v] for t in T}, {f: [0, 0] for f in F})
G = np.tile(np.arange(5), 16); TS = np.repeat(np.arange(16), 5); FI = np.array([F.index(fam[T[c // 10]]) for c in range(80)]); Xm = np.zeros((80, 16 + 2 * len(F))); Xm[np.arange(80), TS] = 1
for c in range(80):
    if G[c] in (3, 0): Xm[c, 16 + 2 * FI[c] + (0 if G[c] == 3 else 1)] = 1
sig = lambda v: 1 / (1 + np.exp(-v))
def rule(lo, hi, y, scale=1.):                                                           # y = lo + p (hi - lo): the rule's numbers; least squares, then toward least plain miss
    b = np.zeros(Xm.shape[1])
    for it in range(120):
        p = sig(Xm @ b); e = scale * (y - lo - p * (hi - lo)); J = scale * ((hi - lo) * p * (1 - p))[:, None] * Xm; q = w / np.maximum(abs(e), .3) if it > 20 else w
        b = b + .6 * np.linalg.solve(J.T @ (q[:, None] * J) + 1e-4 * np.eye(len(b)), J.T @ (q * e) - 1e-4 * b); b = np.clip(b, -5, 5)
    return b
def unpack(b): b = np.round(b, 2); return {t: [float(b[2 * i]), float(b[2 * i + 1])] for i, t in enumerate(T)}, {f: [float(b[16 + 2 * i]), float(b[17 + 2 * i])] for i, f in enumerate(F)}
def score(rs, show=False):
    x, h, z, cw = (pool(rs, 'cells', m) for m in ('x', 'h', 'zone', 'cw')); d = dict(place=x - tg['x'], height=U * h - tg['h'], chase_waste=cw - tg['cw'], zone=z - tg['zone'])
    r = {k: float((w * abs(v)).sum()) for k, v in d.items()}; r['count'] = np.round(pool(rs, 'byCount', 'zone') - CNT, 1).tolist(); r['behind'] = np.round(pool(rs, 'behind', 'zone') - BEH, 1).tolist(); n = sum(q['behindAll']['n'] for q in rs); r['behind_all'], r['keep'] = (round(sum(q['behindAll'][k] * q['behindAll']['n'] for q in rs) / n, 1) for k in ('zone', 'keep'))
    if show: r['cells'] = {k: [round(float(v[c]), 2) for v in d.values()] for c, k in enumerate(K)}
    return r
LG = [104, 105]; base = run([(l, {'CPU.pitch.zone': st['zone']}) for l in (104, 105, 106, 107)]); print('today', json.dumps(score(base)))
for rd in range(rounds):
    (A, ab), (B, bb) = flat(20), flat(-20); rs = run([(l, levers(A, A, ab, ab)) for l in LG] + [(l, levers(B, B, bb, bb)) for l in LG])
    xa, xb, ha, hb = pool(rs[:2], 'cells', 'x'), pool(rs[2:], 'cells', 'x'), U * pool(rs[:2], 'cells', 'h'), U * pool(rs[2:], 'cells', 'h')
    px = np.clip((tg['x'] - xb) / (xa - xb), 0, 1); ph = np.clip((tg['h'] - hb) / (ha - hb), 0, 1); free = dict(place=float((w * abs(xb + px * (xa - xb) - tg['x'])).sum()), height=float((w * abs(hb + ph * (ha - hb) - tg['h'])).sum()))
    bx, bh = rule(xb, xa, tg['x']), rule(hb, ha, tg['h']); arm, armBy = unpack(bx); low, lowBy = unpack(bh); lev = levers(arm, low, armBy, lowBy)
    rs = run([(l, lev) for l in (104, 105, 106, 107)]); s = score(rs, True); cells = s.pop('cells'); print(rd, 'a chance for every cell would give', {k: round(v, 2) for k, v in free.items()}, '; the rule', json.dumps(s))
    json.dump(dict(levers=lev, score=s, cells=cells, free=free, today=score(base, True)), open(out, 'w'), indent=1)
    if rd < rounds - 1:
        dc = np.array(s['count']).reshape(4, 3); st['zone'] = np.round(np.minimum(np.array(st['zone']) - dc / 57, .95), 4).tolist(); db = np.array(s['behind']); n = np.array([M['behind']['n'][t] for t in T]); db = db - (n * db).sum() / n.sum()
        st['zoneType'] = {t: round((st['zoneType'].get(t) or 0) - float(db[i]) / 57, 4) for i, t in enumerate(T)}
        cw = np.array([np.average([cells[k][2] for k in K[i*10:i*10+10]], weights=w[i*10:i*10+10]) for i in range(8)]); zt = np.array([np.average([cells[k][3] for k in K[i*10:i*10+10]], weights=w[i*10:i*10+10]) for i in range(8)])
        if 'NOFAR' not in os.environ: st['far'] = {t: round(float(np.clip(st['far'][t] - .06 * (cw[i] + zt[i]), .5, 2.5)), 2) for i, t in enumerate(T)}
print(json.dumps(lev))
