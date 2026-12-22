# R2.4a, the re-run: gate 3's mean line under four readings, on the same seeds with different sets of own draws (season.js's SALT copies).
# python3 means.py DIR SEED[,SEED...] HEAD:BUILD [HEAD:BUILD ...]   -> build less head, inches, one column a set
#   both: a unit (250+ pitches, 80+ swings) on both sides, the same pitcher (fork.md's line)   any: any pitcher of the type on both sides (the first run's 0.07)
#   units: each side's own units (the first run's gate)   thrown: every pitch of the type thrown in the league
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'r24a'))
import reads as R
d, seeds, sets = sys.argv[1], sys.argv[2].split(','), [x.split(':') for x in sys.argv[3:]]
L = lambda n, s: json.load(open(f'{d}/{n}-{s}.json'))['units']
P = [[(L(h, s), L(b, s)) for s in seeds] for h, b in sets]
alln = lambda u, t: [r for r in u if r['t'] == t]


def pair(p, t, k, use):
    v = []
    for h, b in p:
        x, y = {r['id']: r[k] for r in use(h, t)}, {r['id']: r[k] for r in use(b, t)}
        v += [y[i] - x[i] for i in x if i in y]
    return np.mean(v), np.std(v, ddof=1) / math.sqrt(len(v))


def units(p, t, k):
    a, b = [np.array([r[k] for q in p for r in R.use(q[i], t)]) for i in (0, 1)]
    return b.mean() - a.mean(), math.hypot(a.std() / math.sqrt(len(a)), b.std() / math.sqrt(len(b)))


def thrown(p, t, k):
    a, b = [np.array([(r['n'], r['n'] * r[k]) for q in p for r in alln(q[i], t)]).sum(axis=0) for i in (0, 1)]
    return b[1] / b[0] - a[1] / a[0], float('nan')


print('sets: ' + ' '.join(':'.join(x) for x in sets) + ' | in each cell, a set a number; (SE) the first set\'s standard error over pitchers')
miss = {k: [0] * len(P) for k in ('both', 'any', 'units', 'thrown')}
for t in R.TYPES:
    for k in ('ivb', 'hb'):
        o = []
        for n, f in (('both', lambda p: pair(p, t, k, R.use)), ('any', lambda p: pair(p, t, k, alln)), ('units', lambda p: units(p, t, k)), ('thrown', lambda p: thrown(p, t, k))):
            v = [f(p) for p in P]
            for i, x in enumerate(v):
                miss[n][i] += abs(x[0]) > .10
            o.append(f"{n} " + ' '.join(f'{x[0]:+.2f}' for x in v) + ('' if math.isnan(v[0][1]) else f' ({v[0][1]:.2f})'))
        print(f'  {t} {k}: ' + ' | '.join(o))
print('lines of 14 past 0.10 in: ' + ' | '.join(f'{n} ' + ' '.join(str(int(x)) for x in v) for n, v in miss.items()))
