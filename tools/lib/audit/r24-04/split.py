# Where the walks and strikeouts move: arms with parts of the build, seasons 104-109, each step paired by seed. python3 split.py DIR
import json, sys, numpy as np
from target import *
D = sys.argv[1]; A = [('head', "today's engine"), ('sp_count', 'counts only (the table averaged over the sides)'), ('sp_table', '+ the sides (the whole table)'), ('r2', '+ runners and times through (the build)'), ('weak', 'the build with the put-away at 1.20')]
g = lambda a, k: np.array([json.load(open(f'{D}/{a}-{s}.json'))['line']['league.' + k] for s in range(104, 110)]); ci = lambda e: f'{e.mean():+.2f} +- {2.571 * e.std(ddof=1) / 6 ** .5:.2f}'
for k in ('bb_pct', 'k_pct', 'runs'):
    print(k)
    for i, (a, w) in enumerate(A): print(f"  {w:48s} {g(a, k).mean():6.2f}  from today {ci(g(a, k) - g('head', k))}" + (f"  this step {ci(g(a, k) - g(A[i - 1][0], k))}" if i else ''))
# fastballs by how far behind the pitcher is: today's engine and the build (MLB's table on our own use)
for a in ('head', 'r2'):
    C = [json.load(open(f'{D}/{a}-{s}.json'))['choice'] for s in range(104, 110)]; O = sum(np.array(c['O']) for c in C); n = O.sum(0); f = O[:3].sum(0); q = lambda b, s: 100 * (f[b * 3 + s] + f[12 + b * 3 + s]) / (n[b * 3 + s] + n[12 + b * 3 + s])
    print(a, 'fastballs, % by count:', ' '.join(f'{b}-{s} {q(b, s):.0f}' for b in range(4) for s in range(3)))
