# R2.4a, after the reach stop: how often does the unchanged engine pass the reach check's gate 3 and hanger lines against itself, three seeds
# against three? And the points pooled. python3 -I placebo.py MLB.json 'HEAD glob (9 seeds)' 'POINT glob'...
import glob, itertools, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reads as R
from gates import HMLB
M = json.load(open(sys.argv[1]))
H = [json.load(open(f)) for f in sorted(glob.glob(sys.argv[2]))]
n = len(H)
cell = lambda j, t, k: np.array([u[k] for u in j['units'] if u['t'] == t], float)
C = {(i, t, k): cell(H[i], t, k) for i in range(n) for t in R.TYPES for k in ('ivb', 'hb')}
def shape(ix, t, k, C=C):  # the mean over units, the SD less each season's mean, and the SD's rough standard error (units as independent)
    v = [C[i, t, k] for i in ix]; r = np.concatenate([x - x.mean() for x in v])
    return np.concatenate(v).mean(), r.std(), r.std() / math.sqrt(2 * len(r))
tot = mean_ok = sd_ok = hang_ok = every = 0; miss = {}
for a in itertools.combinations(range(n), 3):
    for b in itertools.combinations([i for i in range(n) if i not in a], 3):
        tot += 1; m = s = True
        for t in R.TYPES:
            for k in ('ivb', 'hb'):
                A, B = shape(a, t, k), shape(b, t, k)
                if abs(A[0] - B[0]) > .2: m = False; miss[f'mean {t} {k}'] = miss.get(f'mean {t} {k}', 0) + 1
                if abs(B[1] / A[1] - 1) > .05 and abs(B[1] - A[1]) > 2 * math.hypot(A[2], B[2]): s = False; miss[f'SD {t} {k}'] = miss.get(f'SD {t} {k}', 0) + 1
        g = True
        for t, (lo, hi) in HMLB.items():
            x, y = np.mean([H[i]['hanger'][t] for i in a]), np.mean([H[i]['hanger'][t] for i in b])
            if lo <= x <= hi and not lo <= y <= hi: g = False; miss[f'hanger {t}'] = miss.get(f'hanger {t}', 0) + 1
        mean_ok += m; sd_ok += s; hang_ok += g; every += m and s and g
p = lambda x: f'{100 * x / tot:.0f} %'
print(f'the unchanged engine against itself, 3 seeds against 3, every ordered split of {n} seeds ({tot}):')
print(f'  gate 3 means pass {p(mean_ok)}, gate 3 SDs {p(sd_ok)}, hanger rows {p(hang_ok)}, all of them together {p(every)}')
print('  lines missed most: ' + ', '.join(f'{k} {p(v)}' for k, v in sorted(miss.items(), key=lambda x: -x[1])[:10]))
print('hanger rows by seed, the head: ' + '; '.join(f"{t} mean {np.mean([j['hanger'][t] for j in H]):.2f}, seed SD {np.std([j['hanger'][t] for j in H], ddof=1):.2f}" for t in HMLB))
P = [json.load(open(f)) for g in sys.argv[3:] for f in sorted(glob.glob(g))]
if P:
    D = {(i, t, k): cell(P[i], t, k) for i in range(len(P)) for t in R.TYPES for k in ('ivb', 'hb')}
    print(f'the near-identical points pooled ({len(P)} seasons) less the head ({n} seasons, and its 104-106 alone):')
    for t in R.TYPES:
        for k in ('ivb', 'hb'):
            a, h, h3 = shape(range(len(P)), t, k, D), shape(range(n), t, k), shape(range(3), t, k)
            print(f'  {t} {k}: mean {a[0]-h[0]:+.2f} ({a[0]-h3[0]:+.2f}), SD {100*(a[1]/h[1]-1):+.1f} % ({100*(a[1]/h3[1]-1):+.1f} %)')
    print('  hangers: ' + ', '.join(f"{t} {np.mean([j['hanger'][t] for j in P]):.2f} (seed SD {np.std([j['hanger'][t] for j in P], ddof=1):.2f})" for t in HMLB))
