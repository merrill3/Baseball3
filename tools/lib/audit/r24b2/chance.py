# R2.4b, fork.md section 7: each line on the fitting seasons, and the chance that a judge of 6, 12 or 24 seasons passes them all.
# python3 chance.py DIR HEAD BUILD FIRST-LAST [bands.json]   (bands.json: written; only from the last round's 45)
import json, sys
import numpy as np
import lines as L
d, hn, bn, (a, z) = *sys.argv[1:4], map(int, sys.argv[4].split('-')); seeds = range(a, z + 1); n = len(seeds)
H, B = L.load(d, hn, seeds), L.load(d, bn, seeds); K = L.bands(H, B)
if len(sys.argv) > 5: assert n == 45; json.dump(K, open(sys.argv[5], 'w'), indent=1)
mean = lambda X, w=None: {k: (v.mean() if w is None else w @ v) for k, v in X.items()}
at, T, rng, ch = L.judge(K, mean(H), mean(B)), 10000, np.random.default_rng(1), {}
for m in (6, 12, 24):
    for how in ('two-stage', 'direct'):
        pool = rng.integers(0, n, (T, n)) if how == 'two-stage' else np.tile(np.arange(n), (T, 1))
        ix = np.take_along_axis(pool, rng.integers(0, n, (T, m)), 1); w = np.zeros((T, n)); np.add.at(w, (np.arange(T)[:, None], ix), 1 / m)
        r = L.judge(K, mean(H, w), mean(B, w)); ok = np.array([r[k][0] for k in r]); ch[m, how] = (100 * ok.all(0).mean(), {k: 100 * r[k][0].mean() for k in r}, 100 * ok[[k in ('2 ST whiff', '3 SL whiff') or k[0] in '456' for k in r]].all(0).mean())
print(f'{n} seasons {a}-{z}, {bn} against {hn}. alone: the chance of that line, two-stage, at 6 / 12 / 24')
for k, (ok, b, h, lo, hi) in at.items():
    f = '.4f' if 'BABIP' in k else '.3f' if 'rv' in k or 'HR' in k else '.2f'; c = [ch[m, 'two-stage'][1][k] for m in (6, 12, 24)]
    print(f"{k:14s} {b:8{f}}  head {h:8{f}}  [{lo:{f}}, {hi:{f}}]  {'in ' if ok else 'OUT'}  " + ' '.join(f'{x:5.1f}' for x in c) + ('   no lever, under 95' if k in L.NOLEVER and c[2] < 95 else ''))
for m in (6, 12, 24): print(f"judge of {m:2d}: all lines {ch[m, 'two-stage'][0]:.1f} % two-stage (decides), {ch[m, 'direct'][0]:.1f} % direct; gates 2 to 6 {ch[m, 'two-stage'][2]:.1f} %")
D = {k: B[k] - H[k] for k in B}; print('build less head, SD a season: ' + ', '.join(f'{k} {D[k].mean():+.3f} ({np.std(D[k], ddof=1):.3f})' for k in ('runs', 'hr', 'k', 'bb', 'whiff')))
print(f"read: SL platoon gap {B['gap SL'].mean():.2f} (head {H['gap SL'].mean():.2f})")
