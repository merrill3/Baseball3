# Strikeouts by arithmetic: the chance of each outcome at each count from an arm's own pitches, run through a plate appearance; then the swing's change (misses and fouls by strikes, from the fit's model) put in.   SCR=.. ARM=j2 SEEDS=.. THIN=2 python3 chain.py POINT.json ..
import sys, json, os; H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H0); from fitj import *
a = lib9.eng(os.environ['PIT'], ARM, SD, swings=False); a['hb'] = a['hb'] & ~a['sw']; n = np.bincount(a['c'], minlength=12); f = lambda m: np.bincount(a['c'][m], minlength=12) / n; W, F, I = f(a['wh'] & a['sw']), f(a['foul']), f(a['ip'] & a['sw']); C = f(~a['sw'] & a['cs_']); HB = f(a['hb']); BL = 1 - W - F - I - C - HB; SW = W + F + I
def K(W, F, I):
    v = np.zeros((5, 4))
    for b in (3, 2, 1, 0):
        for s in (2, 1, 0): c = 3 * b + s; up = 1. if s == 2 else v[b, s + 1]; ball = 0. if b == 3 else v[b + 1, s]; x = (W[c] + C[c]) * up + BL[c] * ball; v[b, s] = (x / (1 - F[c])) if s == 2 else x + F[c] * v[b, s + 1]
    return 100 * v[0, 0]
k0 = K(W, F, I); print('%s: chain %.2f, played %.2f' % (ARM, k0, np.mean([json.load(open(f"{HJ}/out/seasons/{ARM}-{s}.json"))['line']['league.k_pct'] for s in SD]))); m0 = model(q0); by = lambda y: np.array([y[d['c'] == c].mean() for c in range(12)])
for q in sys.argv[1:]: m1 = model(read(json.load(open(q)))); dw, df = by(m1[0]) - by(m0[0]), by(m1[1]) - by(m0[1]); print('%s: strikeouts %+.2f' % (os.path.basename(q), K(W + SW * dw, F + SW * df, I - SW * (dw + df)) - k0))
