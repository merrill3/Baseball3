# R2.4a's last reach check: playC of a point by type, once (fork.md section 2.2), with replay4.js.
# python3 refit4.py DIR HEADX SHIPX POINTX FIRSTPASS SEED,SEED,... THROWS TYPES OUT.lev   (DIR: H-, B-, FIRSTPASS-SEED.json, log-SEED.json, FIRSTPASS.lev)
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); d, headx, shipx, px, first, seeds, N, types, out = *sys.argv[1:6], sys.argv[6].split(','), sys.argv[7], sys.argv[8].split(','), sys.argv[9]
C0 = {'FF': -.028, 'SI': .009, 'FC': -.002, 'SL': .011, 'CU': -.028, 'CH': .026, 'FS': .002}  # build2.patch's
lev = json.load(open(f'{d}/{first}.lev'))
def whiff(root, units, l):  # whiffs a swing, %, per type: pooled, and per season
    def one(s):
        r = subprocess.run(['node', here + '/replay4.js', root, s, f'{d}/log-{s}.json', f'{d}/{units}-{s}.json', N, ','.join(types)], capture_output=True, text=True, check=True, env=dict(os.environ, SALT=s + '-', LEVERS=json.dumps(l)))
        return json.loads(r.stdout)
    with ThreadPoolExecutor(4) as p: R = list(p.map(one, seeds))
    return {t: (100 * sum(r[t][1] for r in R) / sum(r[t][2] for r in R), np.array([100 * r[t][1] / r[t][2] for r in R])) for t in types}
at = lambda units, c: whiff(px, units, {**lev, 'playC': c})
head = whiff(headx, 'H', {}); ship = whiff(shipx, 'B', {}); a = at(first, {t: C0[t] for t in types})
C1 = {t: C0[t] + (.02 if a[t][0] > head[t][0] else -.02) for t in types}; b = at(first, C1); ah, bh = at('H', {t: C0[t] for t in types}), at('H', C1)
line = lambda x, y, t, goal: C0[t] + (C1[t] - C0[t]) * (x[t][0] - goal) / (x[t][0] - y[t][0])
c = {t: round(line(a, b, t, head[t][0]), 3) for t in types}; z = at(first, c); se = lambda v: v.std(ddof=1) / len(v) ** .5
print('type | head | build2 less head | point at build2 playC, less head | playC build2 -> point | read at it, less head | second readings: the head\'s pitchers on both sides; to equal build2\'s level')
for t in types:
    f = lambda x: f'{x[t][0] - head[t][0]:+.3f} +- {se(x[t][1] - head[t][1]):.3f}'
    print(f'{t} | {head[t][0]:.3f} | {f(ship)} | {f(a)} | {C0[t]:+.3f} -> {c[t]:+.3f} | {f(z)} | {line(ah, bh, t, head[t][0]):+.4f}; {line(a, b, t, ship[t][0]):+.4f}')
json.dump({**lev, 'playC': c}, open(out, 'w')); print(json.dumps({**lev, 'playC': c}))
