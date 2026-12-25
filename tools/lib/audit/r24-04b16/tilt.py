# Step 4b16, arithmetic: one hidden number a hitter, the bat's *where* spread wider up and tighter down (or the other way round). SKL=.. python3 -I tilt.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
import json
hh = np.tile(np.repeat([1., 0, -1], 2), 2); z = np.random.default_rng(1).normal(0, 1, 20001); z = (z - z.mean()) / z.std(); M = np.load(f'{T}/h-mlb-batter-miss-A.npz'); ev = {}
for l, f in (("today's engine", 'today'), ('k4', 'k4')):
    J = json.load(open(os.path.expanduser(f'~/b3-audit/engt/{f}/arith.json'))); c = J['cells']; n = np.array([x['n'] for x in c]); q = n / n.sum(); p = 100 * np.array([x['spread'] for x in c]) / n[:, None]; D = J['TIL']
    print(f'== {l}: points of misses for +0.2 a foot'); print(pd.DataFrame({'now': p[:, 3], '+0.2': p[:, 4] - p[:, 3], '-0.2': p[:, 2] - p[:, 3]}, index=AN).round(1).T.to_string())
    for s in (.1, .15, .2, .25, .3):
        X = np.array([np.interp(z * s, D, p[a]) for a in range(12)]) - p[:, [3]]; C = np.cov(X); P = np.eye(12) - np.outer(np.ones(12), q); H = P @ C @ P.T; w, wl = np.maximum(q * hh, 0), np.maximum(-q * hh, 0)
        print(f'   SD {s} a foot: holes from it {size(H,q):.2f} points; high less low {np.std(w@X/w.sum()-wl@X/wl.sum()):.1f} a SD; moves a hitter\'s own misses by SD {np.sqrt(q@C@q):.2f}, the league\'s by {q@X.mean(1):+.2f}')
