# R2.4a, the noise stop: how much noise gate 3's SD lines really carry when head and build share seeds and own draws.
# python3 paired.py DIR HEAD:BUILD[,HEAD:BUILD...] seed,seed,...   (played on 104-106 under three sets of own draws)
# fork.md section 6 counts a build-less-head part as sqrt(2) x the head's seed noise, i.e. as if the two were independent.
import json, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gates  # (puts r24a/ on the path)
import reads as R
d, prs, seeds = sys.argv[1], [p.split(':') for p in sys.argv[2].split(',')], sys.argv[3].split(',')
L = lambda n, s: json.load(open(f'{d}/{n}-{s}.json'))['units']
J = [(L(h, s), L(b, s)) for h, b in prs for s in seeds]
print(f'{len(J)} pairs of seasons. SD between units, head and build: the head\'s seed SD, the SD of build less head, their ratio (the rule takes 1.41), the correlation')
r = []
for t in R.TYPES:
    for k in ('ivb', 'hb'):
        a = np.array([[R.shape(u, t, k, 1)['sd'] for u in p] for p in J])
        s, e = a[:, 0].std(ddof=1), (a[:, 1] - a[:, 0]).std(ddof=1)
        r.append(e / s)
        print(f'  {t} {k}: {s:.3f}  {e:.3f}  {e/s:.2f}  {np.corrcoef(a.T)[0, 1]:.2f}')
print(f'ratio: median {np.median(r):.2f}, largest {max(r):.2f}')
