# The draw's weights, fitted on exact sums over every set (no sampling): python3 -I fitdraw.py FEATURES.json OUT_fit.json [START_fit.json]
# Targets: r24-02's tables, MLB 2024-26 (ownership by role and hand, five lifts by role) and front.txt's slopes.
import sys, json, os, itertools
import numpy as np
T = ['FF','SI','FC','SL','ST','CU','CH','FS']; IX = {t: i for i, t in enumerate(T)}
P1 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r24-02/out/part1.json')))
F = json.load(open(sys.argv[1]))
SIZE = {'SP': {2: .1, 3: 5.4, 4: 29.7, 5: 37.7, 6: 22.7, 7: 4.4}, 'RP': {2: 9.0, 3: 28.9, 4: 37.0, 5: 20.1, 6: 4.8, 7: .2}}
PAIRS = ['CH+FS','SL+ST','FC+SL','SI+ST','FC+ST']
SHAPE = {'SI': [-.03,-1.00,.01,-.77], 'SL': [.31,.41,-.02,.03], 'ST': [-.13,-.53,.26,-.12], 'FS': [.27,.26,-.30,.23]} # speed, arm, spin, ride (front.txt)
own = {(r, h): np.array([P1['own'][f'{r}|{h}|{t}|3']['2024-26']['est'] for t in T]) / 100 for r in SIZE for h in 'RL'}
def lift(r, p):
    a, b = p.split('+'); k = f'{r}|{a}+{b}|3'; k = k if k in P1['pairs'] else f'{r}|{b}+{a}|3'; c = P1['pairs'][k]; return c['2021-26' if c['sort']['class'] == 'steady' else '2024-26']['lift']['est'] # as the gates
LIFT = {(r, p): lift(r, p) for r in SIZE for p in PAIRS}
SETS = np.array([[m >> i & 1 for i in range(8)] for m in range(256) if m & 3 and 2 <= bin(m).count('1') <= 7], float); N = SETS.sum(1).astype(int)
PM = {p: SETS[:, IX[p[:2]]] * SETS[:, IX[p[3:]]] for p in PAIRS}
for r in SIZE: # a hand's mean size follows from its ownership; the size itself is drawn by role, so each hand's ownership is scaled to the role's
    m = sum(k * v for k, v in SIZE[r].items()) / sum(SIZE[r].values())
    for h in 'RL': 
        o = own[r, h]; lo = np.log(o / (1 - o)); d = 0
        for _ in range(60): q = 1 / (1 + np.exp(-(lo + d))); d += (m - q.sum()) / (q * (1 - q)).sum()
        own[r, h] = q
G = {(r, h): np.array(F[r][h][:1100]) for r in SIZE for h in 'RL'}
SH = {'R': .72, 'L': .28}
if len(sys.argv) > 3: # go on from a fit
    S0 = json.load(open(sys.argv[3])); lw = {(r, h): np.log([S0['types'][r][h][t] for t in T]) for r in SIZE for h in 'RL'}; lp = {(r, p): np.log(S0['pairs'][r][p]) for r in SIZE for p in PAIRS}; sh = {t: np.array(S0['shape'][t]) for t in SHAPE}
else: lw = {k: np.log(v / (1 - v)) for k, v in own.items()}; lp = {k: 1.5 * np.log(v) for k, v in LIFT.items()}; sh = {t: np.array(v) for t, v in SHAPE.items()}
def probs(r, h):
    X = G[r, h]; s = np.tile(lw[r, h], (len(X), 1))
    for t in SHAPE: s[:, IX[t]] += X @ sh[t]
    e = s @ SETS.T + sum(lp[r, p] * PM[p] for p in PAIRS); P = np.zeros_like(e); tot = sum(SIZE[r].values())
    for n, v in SIZE[r].items():
        j = N == n; q = np.exp(e[:, j] - e[:, j].max(1, keepdims=True)); P[:, j] = v / tot * q / q.sum(1, keepdims=True)
    return P
def logit(X, y, w):
    b = np.zeros(X.shape[1])
    for _ in range(9): p = 1 / (1 + np.exp(-X @ b)); b += np.linalg.solve((X * (w * p * (1 - p))[:, None]).T @ X + 1e-6 * np.eye(len(b)), X.T @ (w * (y - p)))
    return b
for it in range(260):
    PR = {k: probs(*k) for k in G}; M = {k: PR[k] @ SETS for k in G}; err = 0
    for k in G: m = M[k].mean(0); e = np.log(own[k] / (1 - own[k])) - np.log(m / (1 - m)); err = max(err, abs(m - own[k]).max()); lw[k] = lw[k] + .8 * (e - e.mean())
    LF = {}
    for r in SIZE:
        mm = sum(SH[h] * M[r, h].mean(0) for h in 'RL')
        for p in PAIRS: j = sum(SH[h] * (PR[r, h] @ PM[p]).mean() for h in 'RL'); LF[r, p] = j / mm[IX[p[:2]]] / mm[IX[p[3:]]]; lp[r, p] += .7 * np.log(LIFT[r, p] / LF[r, p])
    if it % 5 == 4: # the slopes, as part2.py reads them: role, hand, both, four features, the ride 0 for one without a four-seamer
        SL = {}
        for t in SHAPE:
            X, y, w = [], [], []
            for (r, h), Z in G.items():
                P = PR[r, h]; ff = P @ SETS[:, 0]; both = P @ (SETS[:, 0] * SETS[:, IX[t]]); one = P @ SETS[:, IX[t]]; c = np.tile([1, r == 'RP', h == 'L', r == 'RP' and h == 'L'], (len(Z), 1)).astype(float); wt = SH[h] / len(Z) * (717 if r == 'SP' else 986)
                X += [np.hstack([c, Z]), np.hstack([c, Z * [1, 1, 1, 0]])]; y += [both / ff, (one - both) / np.maximum(1 - ff, 1e-9)]; w += [ff * wt, (1 - ff) * wt]
            SL[t] = logit(np.vstack(X), np.concatenate(y), np.concatenate(w))[4:]; sh[t] = sh[t] + .6 * (np.array(SHAPE[t]) - SL[t])
print('largest miss in ownership %.2f points' % (100 * err))
for r in SIZE: print(r, 'lifts', ', '.join(f'{p} {LF[r, p]:.2f} (MLB {LIFT[r, p]:.2f})' for p in PAIRS))
for t in SHAPE: print(t, 'slopes', SL[t].round(2), 'MLB', SHAPE[t], '-> pulls', sh[t].round(2))
R = lambda x: float('%.3g' % x)
json.dump({'size': SIZE, 'types': {r: {h: {t: R(np.exp(lw[r, h][i] - lw[r, h].mean())) for i, t in enumerate(T)} for h in 'RL'} for r in SIZE}, 'pairs': {r: {p: R(np.exp(lp[r, p])) for p in PAIRS} for r in SIZE},
  'shape': dict({'at': [94.1, 38.1, 2280], 'sd': [2.46, 13.1, 146, 1.66], 'ride': [9.417, .154]}, **{t: [round(float(x), 2) for x in sh[t]] for t in SHAPE})}, open(sys.argv[2], 'w'), indent=1)
