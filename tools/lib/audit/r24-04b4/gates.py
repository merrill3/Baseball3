# The gates and plain rates of stored seasons, one line an arm.   python3 gates.py 104-109 ARM ...
import sys, json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); a, b = map(int, sys.argv[1].split('-')); W = {'1': 'calls off two', '2': 'calls off one', '3': 'calls in corner', '4': 'swings off two', '5': 'swings off one', '6': 'swings in corner', '7a': 'chase', '7b': 'zone swing'}
print(f"{'ours (MLB at the same places) miss':34s}" + ' '.join(f'{w:>21s}' for w in W.values()) + '   whiffs/swing off two, off one, in corner')
for arm in sys.argv[2:]:
    J = [json.load(open(f'{H}/out/seasons/{arm}-{s}.corner.json')) for s in range(a, b + 1)]; X = {g: np.sum([j[g] for j in J], 0) for g in W}; Q = {r: np.sum([j['whiffs'][r] for j in J], 0) for r in ('off2', 'off1', 'inc')}
    print(f'{arm:34s}' + ' '.join(f'{100 * v[1] / v[0]:6.2f} ({100 * v[2] / v[0]:5.2f}) {100 * (v[1] - v[2]) / v[0]:+6.2f}' for v in X.values()) + '   ' + ' '.join(f'{100 * v[1] / v[0]:.1f}' for v in Q.values()))
