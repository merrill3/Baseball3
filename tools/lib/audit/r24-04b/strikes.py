# Strikes % by count (a swing or a called strike) beside MLB 2024-25 (reader/out/zones.json), paired by season.   python3 strikes.py DIR SEEDS HEAD BUILD
import sys, json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from target import WEIGHT, COUNTS
d, sd, h, b = sys.argv[1:5]; x, y = map(int, sd.split('-')); M = np.array(json.load(open(H + '/reader/out/zones.json'))['rates_2024_25']['strike']); R = []; rng = np.random.default_rng(7)
for a in (h, b):
    C = [json.load(open(f'{d}/{a}-{s}.json'))['count'] for s in range(x, y + 1)]; n, sw, cs = (np.array([c[k] for c in C], float) for k in ('n', 'swing', 'cstake')); R.append((n, n * (sw + (100 - sw) * cs / 100)))
miss = lambda i, w: (WEIGHT * abs((w @ R[i][1]) / (w @ R[i][0]) - M)).sum(-1); k = len(R[0][0]); one = np.ones((1, k))
print('count  MLB   today  build  | less MLB: today, build')
for i, c in enumerate(COUNTS): u, v = (r[1][:, i].sum() / r[0][:, i].sum() for r in R); print(f'{c}  {M[i]:5.1f}  {u:5.1f}  {v:5.1f}  | {u - M[i]:+.2f} {v - M[i]:+.2f}')
W = rng.multinomial(k, np.ones(k) / k, 4000).astype(float); q = miss(1, W) - miss(0, W); print(f'mean miss: today {miss(0, one)[0]:.2f}, build {miss(1, one)[0]:.2f}, more by {miss(1, one)[0] - miss(0, one)[0]:.2f} [{np.percentile(q, 2.5):.2f}, {np.percentile(q, 97.5):.2f}]')
