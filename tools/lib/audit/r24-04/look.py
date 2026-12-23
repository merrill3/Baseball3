# The choice of stored arms beside MLB's. python3 look.py DIR SEEDS(104-109) ARM...
import sys, json, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from target import *
d, sd, arms = sys.argv[1], sys.argv[2], sys.argv[3:]; a, z = (sd.split('-') * 2)[:2]
for arm in arms:
    J = [json.load(open(f'{d}/{arm}-{s}.json')) for s in range(int(a), int(z) + 1)]; C = [j['choice'] for j in J]
    O, E, R, V = (sum(np.array(c[k]) for c in C) for k in ('Os', 'Es', 'O', 'E')); one = [float(move(np.array(c['Os']), np.array(c['Es']))) for c in C]
    print(f'{arm} {sd}: off the table {move(O, E):.2f} % pooled (one season at a time {np.mean(one):.2f}); counted at our own matchups {move(R, V):.2f} % (other side {np.mean([c["opp"] for c in C]):.1f} % of pitches, MLB 56.3)')
    M = 100 * (O - MLB * E) / O.sum(); k = np.argsort(-np.abs(M).ravel())[:8]
    print('   largest: ' + ', '.join(f'{T[i // 24]} {CELLS[i % 24]} {M.ravel()[i]:+.2f}' for i in k))
    print('   use by side, same | opposite (MLB): ' + ', '.join(f"{t} {np.mean([j['types'][t + '|same']['usage'] for j in J]):.1f} ({USE['same'][i]:.1f}) | {np.mean([j['types'][t + '|opp']['usage'] for j in J]):.1f} ({USE['opp'][i]:.1f})" for i, t in enumerate(T)))
    f = lambda g, dg=2: (lambda v: f'{np.mean(v):.{dg}f} ({np.std(v, ddof=1) / len(v) ** .5:.{dg}f})')([g(c) for c in C])
    for h in ('whiff', 'last', 'rated'):
        if h in C[0]['put']: print(f'   best pitch by {h}: two strikes x {f(lambda c: c["put"][h]["two"])}, before x {f(lambda c: c["put"][h]["before"])}, n {np.mean([c["put"][h]["n"] for c in C]):.0f}')
    print(f"   fastballs: runner in scoring position {f(lambda c: c['risp'])}, 2nd time {f(lambda c: c['tto2'])}, 3rd {f(lambda c: c['tto3'])}")
    print('   by time through, wOBA: ' + ' '.join(f"{np.mean([c['byTime'][k]['woba'] for c in C]):.3f}" for k in '123') + ' | K % ' + ' '.join(f"{np.mean([c['byTime'][k]['k'] for c in C]):.1f}" for k in '123'))
