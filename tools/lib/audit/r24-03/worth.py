# The worth guard (r24-03/fork.md 6): build / head in runs, with a 95 % interval from resampling the staff pairs.
# python3 worth.py DIR HEAD BUILD FIRST-LAST
import json, sys
import numpy as np
d, hn, bn = sys.argv[1:4]; a, z = map(int, sys.argv[4].split('-'))
U = [[u for s in range(a, z + 1) for u in json.load(open(f'{d}/{n}-{s}.json'))['units']] for n in (hn, bn)]
rng = np.random.default_rng(1)
for k in ('mastery', 'velocity', 'mastery_whiff', 'velocity_whiff'):
    h, b = [np.array([u[k] for u in x]) for x in U]; ix = rng.integers(0, len(h), (10000, len(h))); r = b[ix].mean(1) / h[ix].mean(1); lo, hi = np.percentile(r, [2.5, 97.5])
    v = '' if 'whiff' in k else ('  FAIL' if lo > 1.2 or hi < .8 else '  not decidable' if hi - lo > .4 else '  pass')
    print(f"{k:14s} head {h.mean():.3f} (SE {h.std(ddof=1) / len(h) ** .5:.3f})  build {b.mean():.3f}  ratio {b.mean() / h.mean():.2f} [{lo:.2f}, {hi:.2f}]{v}")
