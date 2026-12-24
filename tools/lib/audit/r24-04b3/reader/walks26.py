# Question 4: which part of MLB's play moved the walks, season to season: a chain through the 12 counts with plain rates, one part taken from the later year.   python3 walks26.py MLB_DIR
import sys; from lib5 import *
def parts(d): c = d['c']; r = lambda v, m: np.bincount(c[m], v[m], 12) / np.bincount(c[m], minlength=12); a = np.ones(len(c), bool); t = ~d['sw']; return dict(swings=r(d['sw'], a), calls=r(d['o'] == 1, t), hbp=r(d['o'] == 6, t), whiffs=r(d['miss'], d['sw']), fouls=r(d['o'] == 4, d['sw'] & ~d['miss']))
def chain(p):
    s, q, h, w, f = (p[k] for k in ('swings', 'calls', 'hbp', 'whiffs', 'fouls')); F = np.zeros((5, 4)); F[0, 0] = 1; bb = k = 0
    for b in range(4):
        for t in range(3):
            i = 3 * b + t; ball = (1 - s[i]) * (1 - q[i] - h[i]); st = (1 - s[i]) * q[i] + s[i] * w[i]; fo = s[i] * (1 - w[i]) * f[i]; a = F[b, t] / (1 - fo if t == 2 else 1)
            if b == 3: bb += a * ball
            else: F[b + 1, t] += a * ball
            if t == 2: k += a * st
            else: F[b, t + 1] += a * (st + fo)
    return np.array([100 * bb, 100 * k])
P = {y: parts(mlb(sys.argv[1], (y,))) for y in range(2021, 2027)}; print('walks and strikeouts by the chain:', {y: np.round(chain(p), 2).tolist() for y, p in P.items()})
for a, b in ((2024, 2025), (2025, 2026)): print(f'{a} -> {b}: ' + '; '.join(f'{k} {x[0]:+.2f} walks {x[1]:+.2f} strikeouts' for k in P[a] for x in [chain({**P[a], k: P[b][k]}) - chain(P[a])]) + '   all ' + str(np.round(chain(P[b]) - chain(P[a]), 2)))
# The challenge system's own flips in 2026 (Baseball-Reference, friv/abs-challenges: 2,328 strikes turned to balls, 3,357 balls to strikes): undone, spread evenly over the takes.
d = mlb(sys.argv[1], (2026,)); t = (~d['sw']).sum(); p = P[2026]; q = dict(p); q['calls'] = p['calls'] - (3357 - 2328) / t; print(f'2026 without the flips: {np.round(chain(q) - chain(p), 2)} (walks, strikeouts); takes {t}')
