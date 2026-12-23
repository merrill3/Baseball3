# For steps 12 and 4c: what our short other-side matchups do. python3 matchups.py   (seasons 110-121, both arms, the owners' pitches)
import json, sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from target import *
D = os.path.dirname(os.path.abspath(__file__)) + '/out/seasons/'
for a in ('head', 'build'):
    C = [json.load(open(f'{D}{a}-{s}.json'))['choice'] for s in range(110, 122)]; S = {k: sum(np.array(c[k]) for c in C) for k in ('O', 'E', 'Os', 'Es')}; m = lambda k: np.mean([c[k] for c in C])
    print(f"{a}: other side, % of pitches: right-handers {m('oppR'):.1f} (MLB 51.3), left-handers {m('oppL'):.1f} (69.3), all {m('opp'):.1f} (56.3)")
    print("  MLB's ratios weighted by our cells (1 = they can hold): " + ' '.join(f'{t} {x:.3f}' for t, x in zip(T, (MLB * S['E']).sum(1) / S['E'].sum(1))))
    print("  the same at MLB's matchups:                             " + ' '.join(f'{t} {x:.3f}' for t, x in zip(T, (MLB * S['Es']).sum(1) / S['Es'].sum(1))))
    u, v = S['O'].sum(1) / S['O'].sum() * 100, S['Os'].sum(1) / S['Os'].sum() * 100
    print("  season use, %, now -> with MLB's matchups and the same choice: " + ', '.join(f'{t} {x:.1f} -> {y:.1f}' for t, x, y in zip(T, u, v)))
