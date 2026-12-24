# Pitches off two edges at once (past a side and over or under the zone).   python3 -I corner.py PIT_DIR MLB.pkl [ARM ...]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
D, P = sys.argv[1:3]; X = {a: engine(D, a, range(104, 110)) for a in (sys.argv[3:] or ('today', 'point'))}; X['MLB'] = mlb(P, (2024, 2025)); C = {a: (abs(d['u']) > W) & (abs(d['v']) > 1) for a, d in X.items()}; O = {a: ~d['zone'] for a, d in X.items()}; pc = lambda x: f'{100*x.mean():5.1f}'
print('of the pitches off the plate, % off two edges:', ', '.join(X)); 
for k, n in ((False, 'before two strikes'), (True, 'two strikes')): print(' ', n, ' | '.join(T[t] + ' ' + ' '.join(pc(C[a][O[a] & (d['t'] == t) & ((d['s'] == 2) == k)]) for a, d in X.items()) for t in range(8)), '| all', ' '.join(pc(C[a][O[a] & ((d['s'] == 2) == k)]) for a, d in X.items()))
print('swings at them, %: off two edges, then off one, by how far off the farther edge')
for lo, hi in ((0, .3), (.3, .6), (.6, 1), (1, 9)): f = lambda a, c: X[a]['sw'][O[a] & (C[a] == c) & (X[a]['edge'] > lo) & (X[a]['edge'] <= hi)]; print(f'  {lo}-{hi} ft: ', ' '.join(pc(f(a, True)) for a in X), ' | ', ' '.join(pc(f(a, False)) for a in X))
t = {a: X[a]['cs'][O[a] & C[a] & ~X[a]['sw'] & (X[a]['edge'] < .3)] for a in X}; u = {a: X[a]['cs'][O[a] & ~C[a] & ~X[a]['sw'] & (X[a]['edge'] < .3)] for a in X}; print('called strikes on takes within 0.3 ft, %: two edges', ' '.join(pc(t[a]) for a in X), '| one', ' '.join(pc(u[a]) for a in X))
