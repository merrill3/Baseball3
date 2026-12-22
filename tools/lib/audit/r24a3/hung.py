# R2.4a's measuring pass: the replay's hanger by arm (fork.md section 4), paired by league. python3 hung.py DIR SEEDS H,B,...
# Weights: each side's own pitchers and counts ("as thrown"); the head's for both; and the head's and the arm's added for both ("same pitchers").
import json, sys
import numpy as np
d, seeds, names = sys.argv[1], sys.argv[2].split(','), sys.argv[3].split(',')
L = {n: [json.load(open(f'{d}/{n}-{s}.json')) for s in seeds] for n in names}
f = lambda v: f'{v.mean():+.3f} +- {v.std(ddof=1) / len(v) ** .5:.3f}'
def tot(o, w):
    W, S = 0, np.zeros((2, 11))
    for k, v in o.items():
        if 'sum' in v and w.get(k): S += w[k] * np.array(v['sum']) / v['sum'][0][0]; W += w[k]
    return 100 * S / W
def reads(n, W): return np.array([tot(L[n][i], W[i]) for i in range(len(seeds))])
wH = [{k: v['w'].get('H', 0) for k, v in o.items()} for o in L['H']]
own = {n: wH if n == 'H' else [{k: v['w'].get('X', 0) for k, v in o.items()} for o in L[n]] for n in names}
h = lambda x: x[:, 0, 1] - x[:, 1, 1]
C = ('n', 'runs', 'balls', 'called', 'whiffs', 'fouls', 'in play', 'runs in play', 'chases', '95+', 'inches x100')
print('the replay\'s hanger, runs per 100 | arm, own pitchers | arm less head: as thrown | the head\'s weights | same pitchers')
D = {}
for n in names:
    x = reads(n, own[n])
    if n == 'H': base = x; print(f'  H: {f(h(x))}'); continue
    # an id only one side threw has no replay on the head: the head's file holds only its own pitchers, so "same pitchers" keeps those both have
    both = [{k: wH[i][k] + own[n][i].get(k, 0) for k in wH[i] if k in L[n][i] and 'sum' in L[n][i][k]} for i in range(len(seeds))]
    p, q = reads(n, both), reads('H', both); D[n] = (x - base, p - q)
    print(f"  {n}: {f(h(x))} | {f(h(x) - h(base))} | {f(h(reads(n, wH)) - h(base))} | {f(h(p) - h(q))}")
if 'B' in names:
    xb = reads('B', own['B'])
    for n in names:
        if n != 'B': print(f'  build less {n}, as thrown: {f(h(xb) - h(reads(n, own[n])))}')
for n in D:
    for j, w in ((0, 'as thrown'), (1, 'same pitchers')):
        print(f'{n} less head, {w}: ' + '; '.join(f'{t} ' + ', '.join(f'{C[i]} {D[n][j][:, k, i].mean():+.2f}+-{D[n][j][:, k, i].std(ddof=1) / len(seeds) ** .5:.2f}' for i in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)) for k, t in ((0, 'HUNG'), (1, 'SHARP'))))
