# Two-strike breaking balls off the plate: where they go, and how often MLB's hitters chase there. Why the point's are easier to chase than MLB's.   python3 -I breaking.py PIT_DIR MLB.pkl
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
D, P = sys.argv[1:3]; X = {a: engine(D, a, range(104, 110)) for a in ('today', 'point')}; X['MLB'] = mlb(P, (2024, 2025)); sm = surface3(X['MLB']); Q = {}
for a, d in X.items():
    m = ~d['zone'] & (d['s'] == 2) & (d['g'] == 1); v, u, e = d['v'][m], d['u'][m], d['edge'][m]; arm = np.where(d['same'][m], u, -u)  # + to the arm side
    r = np.select([v > 1, (v < -1) & (abs(u) <= W), (v < -1) & (arm < 0), (v < -1)], [0, 1, 2, 3], np.where(arm < 0, 4, 5)); Q[a] = (np.bincount(r, minlength=6) / len(r), np.bincount(r, sm[cell2(d)][m], 6) / np.bincount(r, minlength=6), np.bincount(r, d['sw'][m], 6) / np.bincount(r, minlength=6))
print('place: share of them, %: today, the point, MLB | MLB\'s hitters chase there, %: today\'s, the point\'s, MLB\'s | our hitters at the point')
for i, n in enumerate(('above the zone', 'below, over the plate', 'below and glove side', 'below and arm side', 'glove side only', 'arm side only')): print(f'  {n:24s}', ' '.join(f'{100*Q[a][0][i]:5.1f}' for a in Q), '|', ' '.join(f'{100*Q[a][1][i]:5.1f}' for a in Q), '|', f"{100*Q['point'][2][i]:.1f}")
s, m = Q['point'], Q['MLB']; print('the point less MLB, chase by MLB\'s hitters: from the shares of the six places', round(100 * float(((s[0] - m[0]) * m[1]).sum()), 2), ', from where inside each', round(100 * float((s[0] * (s[1] - m[1])).sum()), 2))
