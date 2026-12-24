# The 12 counts as a chain: what a side's rates at each count give in batters reaching two strikes, strikeouts and walks (exact for the side's own rates), and the split of a gap by cause (Shapley: the mean over every order of switching, so the parts add up).
#   SCR=.. python3 chain.py PIT_DIR ARM SEEDS ENGINE_FIT MLB_FIT YEARS
from fits import *; import itertools, math
def flow(r):                                                           # r[c] = [ball, called, miss, foul, play, hit batter]
    n = np.zeros((5, 4)); n[0, 0] = 1; o = dict(two=0., play=0., play0=0., kl=0., ks=0., bb=0., hb=0., p=0.)
    for b in range(4):
        for s in range(3):
            pass
    order = sorted(((b, s) for b in range(4) for s in range(3)), key=lambda q: q[0] + q[1])
    for b, s in order:
        v = n[b, s]; q = r[3 * b + s]
        if s == 2: stay = q[3]; o['p'] += v / (1 - stay); v = v / (1 - stay)
        else: o['p'] += v
        for k, st in ((1, 1), (2, 1), (3, 1)):
            if s < 2:
                n[b, s + 1] += v * q[k]
                if s == 1: o['two'] += v * q[k]
            elif k == 1: o['kl'] += v * q[k]
            elif k == 2: o['ks'] += v * q[k]
        o['play'] += v * q[4]; o['play0'] += v * q[4] * (s < 2); o['hb'] += v * q[5]
        if b < 3: n[b + 1, s] += v * q[0]
        else: o['bb'] += v * q[0]
    o['k'] = o['kl'] + o['ks']; return {k: 100 * v for k, v in o.items()}
P5 = ['places'] + PARTS
def rates(d, F):                                                       # F: the four chances at each pitch
    sw, cs, m, f = (F[k] for k in PARTS); hb = d['hbp']; t = (1 - sw); V = [t * (1 - hb) * (1 - cs), t * (1 - hb) * cs, sw * m, sw * (1 - m) * f, sw * (1 - m) * (1 - f), t * hb]
    n = np.bincount(d['c'], minlength=12); return np.array([np.bincount(d['c'], v, 12) / n for v in V]).T
def own(d):
    V = [~d['sw'] & ~d['cs'] & ~d['hb'], d['cs'], d['wh'], d['foul'], d['ip'], d['hb']]; n = np.bincount(d['c'], minlength=12); return np.array([np.bincount(d['c'], v * 1., 12) / n for v in V]).T
def both(E, M, fe, fm, thin=5e5):
    rng = np.random.default_rng(1); R = {}
    for w, d in ((0, E), (1, M)):
        x = sub(d, rng.random(len(d['sw'])) < thin / len(d['sw'])); hb = np.bincount(d['c'], d['hb'] * 1., 12) / np.bincount(d['c'], (~d['sw']) * 1., 12); x['hbp'] = hb[x['c']]; Q = X(x); A = [{k: f[k].predict_proba(Q)[:, 1] for k in PARTS} for f in (fe, fm)]
        for i, (d_, f) in enumerate(((E, fe), (M, fm))):                  # each side's own places: its chances lifted to its own totals by count (odds), the other side's too
            if i == w:
                for k, (wh, y) in ask(d).items():
                    act = np.bincount(d['c'][wh], y[wh] * 1., 12) / np.bincount(d['c'][wh], minlength=12); g = dict(swing=1, call=1 - A[i]['swing'], miss=A[i]['swing'], foul=A[i]['swing'] * (1 - A[i]['miss']))[k] * np.ones(len(x['c'])); got = np.bincount(x['c'], g * A[i][k], 12) / np.bincount(x['c'], g, 12); SH[i, k] = np.log(act / (1 - act)) - np.log(got / (1 - got))
        for c in itertools.product((0, 1), repeat=4): R[(w,) + c] = (x, A)
    out = {}
    for key, (x, A) in R.items(): F = {}; [F.__setitem__(k, 1 / (1 + np.exp(-(np.log(A[i][k] / (1 - A[i][k])) + SH[i, k][x['c']])))) for k, i in zip(PARTS, key[1:])]; out[key] = rates(x, F)
    return out
SH = {}
EARLY = [c for c in range(12) if c % 3 < 2]
def split(R, want=('two', 'play0', 'k', 'kl', 'ks', 'bb')):              # ten parts: five early, five with two strikes; ours (0) to MLB's (1)
    n = 10; val = {}
    for m in itertools.product((0, 1), repeat=n): r = np.array([R[m[:5] if c % 3 < 2 else m[5:]][c] for c in range(12)]); val[m] = np.array([flow(r)[w] for w in want])
    phi = np.zeros((n, len(want)))
    for i in range(n):
        for m in itertools.product((0, 1), repeat=n - 1): k = sum(m); w = math.factorial(k) * math.factorial(n - 1 - k) / math.factorial(n); phi[i] += w * (val[m[:i] + (1,) + m[i:]] - val[m[:i] + (0,) + m[i:]])
    return want, val, phi
if __name__ == '__main__':
    pit, arm, sd, fe, fm, ys = sys.argv[1:7]; a, b = map(int, sd.split('-')); E = eng(pit, arm, range(a, b + 1)); M = mlb([int(y) for y in ys.split(',')]); f = lambda r: ' '.join('%s %.2f' % (k, v) for k, v in flow(r).items())
    print('ours  ', f(own(E))); print('MLB   ', f(own(M))); R = both(E, M, load(fe), load(fm)); print('by the fits: ours', f(R[(0,) * 5])); print('             MLB ', f(R[(1,) * 5])); w, val, phi = split(R); Z, U = (0,) * 10, (1,) * 10; print('\n%s against %s: what switching each part to MLB\'s adds' % (arm, ys)); print('%-22s' % '' + ' '.join('%22s' % x for x in w)); print('%-22s' % 'alone / over all orders')
    for i in range(10): one = val[Z[:i] + (1,) + Z[i + 1:]] - val[Z]; print('%-22s' % (('early ' if i < 5 else 'two strikes ') + P5[i % 5]) + ' '.join('%+11.2f /%+8.2f  ' % (x, y) for x, y in zip(one, phi[i])))
    print('%-22s' % 'all' + ' '.join('%22s' % ('%+.2f' % v) for v in val[U] - val[Z]))
