# R2.4a, the re-run's noise check (r24a2/fork.md section 6, fork2.md section 5): python3 noise.py MLB.json 'HEAD-*.json' OUT.json   (107-112 salted, the unchanged engine)
# r24a/noise.py with gates 8, 8b and 9, without gate 3's means, and MLB's intervals never widened.
# Every season-read part per seed, centred on its own six-seed mean; 10,000 sets of six; the share of sets with any part outside its band's
# half-width (a part read against the head carries sqrt(2) x the noise). Over 1 in 10: one common factor on every band.
import glob, json, math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gates as G
import reads as R
M = json.load(open(sys.argv[1]))
J = [json.load(open(f)) for f in sorted(glob.glob(sys.argv[2]))]
U = [u for j in J for u in j['units']]
P = {}  # name -> (six values, half-width, noise multiplier)
put = lambda k, v, half, x=1: P.__setitem__(k, (np.array(v, float), half, x))
half = lambda m: (m['hi'] - m['lo']) / 2
put('1 ride', [R.slope(j['units'], 'FF', *R.RIDE, draws=2)['b'] for j in J], .185)
G.D = 2
for k, (x, h, lo, hi) in G.SPIN.items():
    put(k, [G.per_sd(j['units'], x, h)['b'] for j in J], (hi - lo) / 2)
for t in R.TYPES:
    s, m = R.spread(U, t), M[t]['spread']
    put(f'2 spread {t}', [R.spread(j['units'], t, 1)['sd'] for j in J], max(.15 * m['sd'], 2 * math.hypot(s['se'], m['se'])))
    for k in ('ivb', 'hb'):
        a = R.shape(U, t, k)
        v = [R.shape(j['units'], t, k, 1) for j in J]
        put(f'3 SD {t} {k}', [x['sd'] for x in v], max(.05 * a['sd'], 2 * math.sqrt(2) * a['se']), math.sqrt(2))
for t in ('FF', 'SL'):  # the head has no seam part: the same draw on it is a placebo, with the read's noise
    put(f'4 seam {t}', [R.slope(j['units'], t, *R.SEAM, draws=2)['b'] for j in J], .29)
for k, lo, hi in (('league.runs', 4.3, 4.6), ('league.hr', 1.049, 1.231), ('league.k_pct', 21.85, 23.15)):
    put(f'6 {k}', [j['line'][k] for j in J], (hi - lo) / 2)
drift = {}
for k in ('league.bb_pct', 'whiff', 'babip'):
    v = np.array([j['line'][k] for j in J])
    drift[k] = G.DRIFT[k]
    put(f'6 {k}', v, drift[k], math.sqrt(2))
rng, N = np.random.default_rng(7), 10000
ix = rng.integers(0, 6, (N, 6))
D = {k: np.abs((v - v.mean())[ix].mean(axis=1)) * math.sqrt(6 / 5) * x / h for k, (v, h, x) in P.items()}
mlb = lambda k: k[0] in '1489'
A, F = np.array([v for k, v in D.items() if not mlb(k)]), np.array([v for k, v in D.items() if mlb(k)])
share = lambda f: float(((A > f).any(axis=0) | (F > 1).any(axis=0)).mean())
f = 1.0
while share(f) > .10 and f < 3:
    f = round(f + .05, 2)
print(f'the whole rule on the unchanged engine leaves its bands {100*share(1):.1f} % of the time; the common factor: {f}')
for k, v in sorted(D.items(), key=lambda x: -np.mean(x[1] > 1)):
    if np.mean(v > 1) > .001:
        print(f'  {k}: {100*np.mean(v>1):.1f} % outside at factor 1, half-width {P[k][1]:.3f}, seed SD {P[k][0].std(ddof=1):.3f}')
print(f'MLB\'s intervals alone (1, 4, 8, 8b, 9), never widened: {100*float((F > 1).any(axis=0).mean()):.1f} %')
for t in G.HANG:
    v = np.array([j['hanger'][t] for j in J]); print(f'  hanger {t} (printed only): mean {v.mean():.2f}, seed SD {v.std(ddof=1):.2f}, half-width {(G.HANG[t][1]-G.HANG[t][0])/2:.2f}')
print('drift bands: ' + ', '.join(f'{k} {v:.4f}' for k, v in drift.items()))
json.dump(dict(factor=f, share=share(1), drift=drift, parts={k: dict(half=h, sd=float(v.std(ddof=1)), mean=float(v.mean())) for k, (v, h, x) in P.items()}), open(sys.argv[3], 'w'), indent=1)
