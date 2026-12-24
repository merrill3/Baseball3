# The lever by arithmetic: a swing's middle passes the ball by an amount that hangs on the pitch's height, rise and speed; the spread grows less up and down. Swing by swing on the point's recorded swings, against MLB at like places, counts and types (4b9's surf9) and MLB's side of the ball fouled.
#   mean += M0 - K (z - 2.55) - R (rise - 8) - V (speed - 90)     z in feet, rise in inches (less is falling more), speed in mph; inches, above 0 the bat over the ball
#   the height part of the distance for the spread moved by U (up) and L (low) feet in place of the point's; reach by type and the spread by strikes follow
#   fit.py ARM:SEEDS THIN OUT.json VARIANT     VARIANT: base (only the followers), line (K, R, V, M0), line+edge (and U, L), types (M0 by type in place of R and V, and U, L), flat (U, L only)
from lib9b import *; from scipy.optimize import least_squares; from scipy.special import ndtr; import json, lib9, arith9 as A
PT = json.load(open(H + '/../r24-04b9/point.json')); MA = PT['SWING.missAt']
def load(arg, thin, seed=1):
    a, s = arg.split(':'); assert a == 'point'; X = ours(a, eval(f'range({s.replace("-", ",")}+1)')); con = X['res'] > 1; g = np.zeros(len(X['t']))
    ln = np.zeros((8, 8)); 
    for t in range(8):
        for k in range(8): z = con & (X['t'] == t) & (X['k'] == k); ln[t, k] = (X['foul'][z].sum() + 20 * X['foul'][con & (X['t'] == t)].mean()) / (z.sum() + 20)
    X['line'] = ln[X['t'], X['k']]; d = sub(X, np.random.default_rng(seed).random(len(X['t'])) < 1 / thin); d['pm'], d['pf'] = lib9.want9(d); return d
def chance(d, p):                                                      # p: K, R, V, M0, U, L, reach (8), strikes (3), M (8, by type)
    e = A.dist(d['a'] + np.where(d['u'] > 0, MA['inside'], MA['outside']), d['v'] + np.where(d['up'], p['U'], p['L'] + p.get('Lf', 0) * (d['t'] < 3)), p.get('round', MA['round'])); loc = 2.4 * np.maximum(0, e + .8) + 3. * d['ch'] * np.maximum(0, e)
    sd = d['kk'] * d['eff'] * d['short'] * np.asarray(p['strikes'])[d['s']] * np.sqrt(d['csd'] ** 2 + (d['mm'] * loc) ** 2 + d['bb'] ** 2); mu = d['mean'] * p.get('surprise', 1) + p['M0'] - p['K'] * (d['z'] - 2.55) - p['R'] * (d['ivb'] - 8) - p['V'] * (d['spd'] - 90) + np.asarray(p['M'])[d['t']]
    f = np.asarray(p['reach'])[d['t']]; r = d['r0'] * f; c = np.minimum(d['core'] * f * np.asarray(p.get('fair', np.ones(8)))[d['t']], r); P = lambda v: ndtr((v - mu) / sd); lo, l, h, hi = P(-r), P(-c), P(c), P(r); dead = r <= 0
    u, o, x = [np.where(dead, 0, q) for q in (l - lo, hi - h, h - l)]; hit = u + o + x; return 1 - hit, u + o + x * d['line'], u, o, mu, sd, c
Z0 = dict(K=0., R=0., V=0., M0=0., U=MA['up'], L=MA['low'], reach=np.ones(8), strikes=np.ones(3), M=np.zeros(8), fair=np.ones(8), Lf=0.)
FREE = {'base': [], 'flat': ['U', 'L'], 'line': ['K', 'R', 'V', 'M0'], 'line+edge': ['K', 'R', 'V', 'M0', 'U', 'L'], 'types': ['K', 'M', 'U', 'L'], 'height': ['K', 'M0', 'U', 'L'], 'rise only': ['K', 'R', 'M0', 'U', 'L'], 'rise+Lf': ['K', 'R', 'M0', 'U', 'L', 'Lf'], 'both+Lf': ['K', 'R', 'V', 'M0', 'U', 'L', 'Lf']}
def cells(d): o = np.where(d['over'], 0, 1); return o * 64 + d['t'] * 8 + d['k']
def gaps(d, p, M=None):
    m, f, u, o, mu, sd, c = chance(d, p); q = cells(d); n = np.bincount(q, minlength=128); s = lambda v: np.bincount(q, v, minlength=128); hit = 1 - m; N = np.maximum(n, 1); g1 = 100 * (s(m) - s(d['pm'])) / N; h = np.maximum(s(hit), 1e-9); g2 = 100 * (s(f) / h - s(hit * d['pf']) / h); g3 = 100 * s(u) / np.maximum(s(u) + s(o), 1e-9); return n, g1, g2, g3, m, f
def under():                                                           # MLB's under share of glancing fouls by cell
    M = mlb(); f = M['foul'] & np.isfinite(M['la']) & ((M['la'] > 30) | (M['la'] < 0)); M = sub(M, f); q = cells(M); n = np.bincount(q, minlength=128); return n, 100 * np.bincount(q, M['la'] > 30, minlength=128) / np.maximum(n, 1)
def run(d, var, UN, fair=False):
    F = FREE[var]; nm = [(k, i) for k in F for i in (range(8) if k == 'M' else [None])] + [('reach', i) for i in range(8)] + [('strikes', i) for i in (range(3) if not fair else range(3))] + ([('fair', i) for i in range(8)] if fair else [])
    def make(x):
        p = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in Z0.items()}
        for (k, i), v in zip(nm, x):
            if i is None: p[k] = v
            else: p[k][i] = v
        return p
    def res(x):
        p = make(x); n, g1, g2, g3, m, f = gaps(d, p); w = np.sqrt(n / n.sum()); hit = 1 - m; st = [100 * (m - d['pm'])[d['s'] == i].mean() for i in range(3)]; ty = [100 * (m - d['pm'])[d['t'] == t].mean() for t in range(8)]; b = np.where((UN[0] > 100) & (n > 30), g3 - UN[1], 0)
        return np.concatenate([w * g1, .7 * w * g2, .1 * w * b, .3 * np.array(st), .2 * np.array(ty), [0.02 * (p['reach'].mean() - 1) * 100]])
    x0 = [Z0[k] if i is None else Z0[k][i] for k, i in nm]; r = least_squares(res, x0, x_scale=[.3 if k in ('M', 'M0', 'K') else .02 if k in ('R', 'V') else .1 for k, i in nm], diff_step=1e-3); return make(r.x)
def score(d, p, UN):
    n, g1, g2, g3, m, f = gaps(d, p); w = n / n.sum(); P = lib9.places(d); pl = sum(abs(100 * (m - d['pm'])[z].sum()) for z in P.values()) / len(m); ok = (UN[0] > 100) & (n > 30); hi = [100 * (m - d['pm'])[P[k]].mean() for k in ('high, just off', 'high, just in', 'low, just in', 'low, just off')]
    return dict(miss=abs(g1) @ w, foul=abs(g2) @ w, under=(abs(g3 - UN[1]) * ok) @ w / (ok @ w), places=pl, edges=[round(v, 1) for v in hi], all=100 * m.mean(), mlb=100 * d['pm'].mean())
if __name__ == '__main__':
    d = load(sys.argv[1], float(sys.argv[2])); N_ = load(sys.argv[5], 20) if len(sys.argv) > 5 else None; UN = under(); print(len(d['t']), 'swings; gaps a cell (height x type, over the plate and off it), points'); O = {}
    for var in sys.argv[4].split(','):
        fr = var.endswith('*'); p = run(d, var.rstrip('*'), UN, fr); O[var] = {k: (np.round(v, 4).tolist() if isinstance(v, np.ndarray) else round(float(v), 4)) for k, v in p.items()}; s = score(d, p, UN); print('%-12s misses %.2f fouls %.2f side %.1f | 4b9 places %.2f | high off, high in, low in, low off %s | all misses %.2f (MLB %.2f)' % (var, s['miss'], s['foul'], s['under'], s['places'], s['edges'], s['all'], s['mlb'])); print('' if N_ is None else '    on seasons not fitted: ' + str({k: np.round(v, 2).tolist() for k, v in score(N_, p, UN).items()})); print('   ', {k: v for k, v in O[var].items() if k not in ('M', 'fair') or np.any(np.array(v) != Z0[k])}, flush=True)
    json.dump(O, open(sys.argv[3], 'w'), indent=1)
