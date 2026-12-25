# Fits both levers by arithmetic on p2c's swings: the uppercut's cost to MLB's six places, the high-low number to MLB's gap, the league's misses held.   python3 fit14.py ARM SEED,SEED OUT.json [GAP]
import sys, json; from lib14 import *; from scipy.optimize import least_squares, brentq
SCALE = 1.05  # MLB's between hitters (+0.69 a degree) and the same hitter a year apart (+0.75), the middle of the two
d = ours(sys.argv[1], [int(x) for x in sys.argv[2].split(',')]); GAP = float(sys.argv[4]) if len(sys.argv) > 4 else 9.6; AT = [1.75, 2.5, 3.2]; MID, MOST = 2.42, 1.5
q = d.sample(250000, random_state=1).reset_index(drop=True); F = q.fast.values; z = q.z.values; pl = q.pl.values; need = MLBD * AA * SCALE; m = lambda v: np.array([v[pl == i].mean() for i in range(6)])
def g(x): return np.where(F, np.interp(z, AT, [x[0], x[0], x[1]]), np.interp(z, AT, [x[3], x[2], x[2]]))
def slope(x): G = g(x); return (m(pm(q, np.exp(G))) - m(pm(q, np.exp(-G)))) / 2
x = least_squares(lambda x: (slope(x) - need) / need, [.05, .12, .08, .13]).x; print('uppercut: fast %.4f, high %.4f; slow %.4f, low %.4f' % tuple(x)); s6 = slope(x)
f = lambda e: e.groupby(['id', 'b']).r.mean().unstack(); d['b'] = np.where(d.h > .667, 'hi', np.where(d.h < .333, 'lo', 'mid')); KEY = [d.t, pd.cut(d.h, [-9, -.3, 0, .2, .4, .6, .8, 1, 1.3, 9], labels=False), pd.cut(d.ins, [-9, -1, -.5, 0, .5, 1, 9], labels=False), d.k, d.seed]; GK = d.groupby(KEY).ngroup().values
n = d.groupby('id').id.transform('size').values >= 400; I, IX = np.unique(d.id, return_inverse=True); hz = np.clip(d.z.values - MID, -MOST, MOST); G = np.where(d.fast, np.interp(d.z, AT, [x[0], x[0], x[1]]), np.interp(d.z, AT, [x[3], x[2], x[2]])); p0 = pm(d); z3 = lambda r: np.clip(np.random.default_rng(r).normal(size=len(I)), -3, 3)
def play(s, r, c, u=1, own=False): # hitters' two numbers drawn anew (own: Swing Path as they had it)
    t = z3(r)[IX]; w = d.sp.values if own else z3(100 + r)[IX]; X = u * G * w + s * t * hz; return pm(d, np.exp(X - c * X * X)), t, w
def gap(p, t): d['r'] = p - pd.Series(p).groupby(GK).transform('mean').values; a = f(d[n]); gn = d[n].groupby('id').r.mean(); y = a.hi - a.lo; T = pd.Series(t[n], index=d.id[n]).groupby(level=0).first(); return y.std(), np.polyfit(T, y, 1)[0], y.corr(gn), gn.std(), np.polyfit(T, gn, 1)[0]
def even(s): # league misses held: Swing Path and t taken at + and -, so no draw's own average comes in
    def off(c): return np.mean([pm(d, np.exp(X - c * X * X)).mean() for r in (1, 2) for a in (1, -1) for b in (1, -1) for X in [a * G * z3(100 + r)[IX] + b * s * z3(r)[IX] * hz]]) - p0.mean()
    a, b = off(0), off(.1); return .1 * a / (a - b), a
tab = []
for s in (0, .22, .27, .32): c, a = even(s); v = np.mean([gap(*play(s, r, c, own=True)[:2]) for r in (1, 2, 3)], axis=0); tab.append((s, v[0])); print('high-low %.2f a foot: league misses %+.3f, even %.3f; gap spread %.2f, a SD of t %.2f; r with general misses %+.2f; general spread %.2f, a SD of t moves it %+.2f' % (s, a, c, *v))
sz = float(np.interp(GAP, [b for _, b in tab], [a for a, _ in tab])); c, a = even(sz); print('size %.3f, even %.4f' % (sz, c))
D = np.zeros(6)
for r in (1, 2):
    for a in (1, -1):
        for b in (1, -1): X = a * G * z3(100 + r)[IX] + b * sz * z3(r)[IX] * hz; e = pd.Series(pm(d, np.exp(X - c * X * X)) - p0).groupby(d.pl).mean().values; D += e / 8
print('the league, by place, less p2c:', ' '.join('%s %+.2f' % z_ for z_ in zip(PL, D)))
B = d.groupby('pl').miss.mean().values; P = {w: np.array([(lambda v: pd.Series(v).groupby(d.pl).mean().values[i])(pm(d, np.exp(w * 1.2816 * G - c * (w * 1.2816 * G) ** 2))) for i in range(6)]) for w in (-1, 0, 1)}
print('expected misses, flat (10th), middle, steep (90th): ' + '; '.join('%s %.1f %.1f %.1f (MLB steps %+.1f)' % (PL[i], *[P[w][i] for w in (-1, 0, 1)], 1.2816 * need[i]) for i in range(6)))
print('an SD, by place: ' + ' '.join('%s %+.2f (MLB %+.2f)' % z_ for z_ in zip(PL, s6, need)) + '; all %+.2f' % ((pm(d, np.exp(G - c * G * G)) - pm(d, np.exp(-G - c * G * G))).mean() / 2))
r4 = lambda v: round(float(v), 4); L = {'SWING.pathSd': [0, 0], 'SWING.pathMiss': {'at': AT, 'fast': [r4(x[0]), r4(x[0]), r4(x[1])], 'slow': [r4(x[3]), r4(x[2]), r4(x[2])]}, 'SWING.highLow': {'sd': r4(sz), 'mid': MID, 'most': MOST}, 'SWING.evenH': r4(c)}
o = json.load(open(f'{os.path.dirname(os.path.abspath(__file__))}/../r24-04b13/arms/p2c.json')); o.update(L); json.dump(o, open(sys.argv[3], 'w'), indent=1); print(json.dumps(L))
