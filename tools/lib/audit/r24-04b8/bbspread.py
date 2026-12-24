# What moves the spread of walks between pitchers: each pitcher's own pitches through the 12 counts, with the swing choice worked out under other levers. No season played.
#   python3 bbspread.py PIT_DIR ARM LEVERS.json SEEDS [OTHER.json ...]      each OTHER: a point's swing levers on the same pitches
# Strikes called, fouls and balls hit by the league's rate for the place (as fit8.py's), so the differences between lever sets have little chance in them; the levels hold chance.
from lib8 import *; import json
dr, arm, lv, ss = sys.argv[1:5]; d = rec(dr, arm, [int(x) for x in ss.split(',')], True); L = json.load(open(lv)) if os.path.exists(lv) else {}
LINE = [[-0.0904, 0.0113, 0.1343], [-0.0578, 0.0252, 0.1936], [-0.082, 0.0228, 0.215], [-0.2967, -0.0465, 0.1977]]; TAKE = [[0.4429, 0.1441, 0.0476], [0.2817, 0.1236, 0.0456], [0.2954, 0.1145, 0.0442], [0.7951, 0.1493, 0.043]]
c, t = d['c'], d['t'].astype(int); two = (d['s'] == 2) * 1; get = lambda L: (np.ravel(L.get('CPU.swing.line', LINE)), np.ravel(L.get('CPU.swing.take', TAKE)), L.get('CPU.swing.type') or {k: dict(lean=0, two=0, take=1) for k in T})
l0, t0, _ = get(L); agg = d['line'] - l0[c]; tf = d['tk'] / np.maximum(1e-9, t0[c]); base = agg - edge(d['sx'], d['sz']) - d['o'] + .097
def P(L):
    l, k, W = get(L); a = np.clip(k[c] * tf, 1e-9, .995); q = 1 / (1 + (1 - a) / a / np.array([W[x]['take'] for x in T])[t]); return (1 - q) * Phi((l[c] + np.array([W[x]['lean'] for x in T])[t] + np.array([W[x]['two'] for x in T])[t] * two + base) / d['nsd'])
sw = d['sw']; hz = (np.searchsorted([-.6, -.4, -.2, -.1, 0, .1, .2, .3, .45, .6, .8, 1, 1.4], d['e']) * 8 + t) * 2 + two; uu = np.searchsorted(np.arange(-.4, .45, .05), d['e']) * 12 + c
rate = lambda m, y, k, M: (np.bincount(k[m], y[m] * 1., M) + 1e-9) / (np.bincount(k[m], minlength=M) + 1e-6); foul = 1 - rate(sw, d['ip'], hz, 224)[hz]; cs = rate(~sw & ~d['hb'], d['cs'], uu, 240)[uu]; wh = rate(sw, d['wh'], hz, 224)[hz]
key, pi = np.unique(d['pid'].astype(np.uint64) * 1000 + d['seed'], return_inverse=True); n = len(key); bf = np.bincount(pi, d['pa']); keep = bf >= 100; cell = pi * 12 + c; N = np.bincount(cell, minlength=n * 12).reshape(n, 12); lg = N.sum(0)
def walks(p):
    f = lambda y: (lambda m: (m.reshape(n, 12) + 60 * m.reshape(n, 12).sum(0) / lg) / (N + 60))(np.bincount(cell, y, n * 12)); h = d['hb'] * 1.; b, s, fo = f((1 - p) * (1 - cs) * (1 - h)), f((1 - p) * cs + p * wh), f(p * (foul - wh)); w = np.zeros(n); at = np.zeros((n, 5, 4)); at[:, 0, 0] = 1
    for i in range(4):
        for j in range(3):
            k = 3 * i + j; a = at[:, i, j] / (1 - fo[:, k] if j == 2 else 1); at[:, i + 1, j] += a * b[:, k]; w += a * b[:, k] if i == 3 else 0
            if j < 2: at[:, i, j + 1] += a * (s[:, k] + fo[:, k])
    return 100 * w
def sd(w): m = np.average(w[keep], weights=bf[keep]); return m, np.sqrt(np.average((w[keep] - m) ** 2, weights=bf[keep]))
if __name__ == '__main__':
    w0 = walks(P(L)); m0, s0 = sd(w0); print(f'{arm} as played: walks {m0:.2f} %, spread between {keep.sum()} pitcher seasons {s0:.3f}'); show = lambda nm, L2: (lambda r: print(f'  {nm:44s} walks {r[0] - m0:+.2f}  spread {r[1] - s0:+.3f}  a point of walks {(r[1] - s0) / (r[0] - m0 + 1e-9):+.2f}'))(sd(walks(P(L2))))
    for o in sys.argv[5:]: show(os.path.basename(o), json.load(open(o)))
    l, k, W = get(L); full = lambda l_=l, k_=k, W_=W: {'CPU.swing.line': l_.tolist(), 'CPU.swing.take': k_.tolist(), 'CPU.swing.type': W_}
    for x in T: V = json.loads(json.dumps(W)); V[x] = dict(lean=0, two=0, take=1); show(f'{x} back to no lean and no take', full(W_=V))
    show('sinkers without the two-strike step', full(W_={**W, 'SI': {**W['SI'], 'two': 0}}))
    for i in range(12): v = l.copy(); v[i] += .05; show(f'line at {CNT[i]} + 0.05 ft', full(l_=v))
    for nm, ii in (('no strikes', [0, 3, 6, 9]), ('one strike', [1, 4, 7, 10]), ('two strikes', [2, 5, 8, 11])): v = k.copy(); v[ii] *= 1.2; show(f'take x 1.2, {nm}', full(k_=v))
