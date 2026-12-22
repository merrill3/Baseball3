# R2.4a, the noise stop taken apart: noise.py's rule over all 46,656 sets of six (no luck of the draw), then with other multipliers for gate 3's SD lines.
# python3 exact.py MLB.json 'HEAD-*.json'   Diagnosis only: the verdict is noise.py's, with fork.md's sqrt(2).
import itertools, os, sys
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'noise.py')
exec(open(F).read().split('rng, N =')[0].replace('__file__', repr(F)))
ix = np.array(list(itertools.product(range(6), repeat=6)))
PAIRED = dict(zip([f'{t} {k}' for t in R.TYPES for k in ('ivb', 'hb')], (.79, .73, .56, .94, 1.32, .82, .75, .50, .60, .89, 1.26, 2.52, .59, .50)))  # out/paired.txt
def run(label, mult):
    D = {k: np.abs((v - v.mean())[ix].mean(axis=1)) * math.sqrt(6 / 5) * (mult(k[5:]) if k.startswith('3 SD') else x) / h for k, (v, h, x) in P.items()}
    a, b = (np.array([v for k, v in D.items() if (k[0] in '1489') == m]) for m in (False, True))
    sh = lambda f: 100 * float(((a > f).any(0) | (b > 1).any(0)).mean())
    f = 1.0
    while sh(f) > 10: f = round(f + .05, 2)
    print(f'{label}: outside at 1 {sh(1):.1f} %, at 1.5 {sh(1.5):.2f} %; factor {f}')
run('as committed, sqrt(2)', lambda k: math.sqrt(2))
run('each line\'s own measured ratio (paired.txt)', lambda k: PAIRED[k])
run('1.0 on every line', lambda k: 1)
