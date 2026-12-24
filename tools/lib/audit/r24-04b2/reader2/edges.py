# Which counts' balls are easier to chase than MLB's: how far off the plate they are.   python3 -I edges.py PIT_DIR MLB.pkl
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
D, P = sys.argv[1:3]; X = {a: engine(D, a, range(104, 110)) for a in ('today', 'point')}; X['MLB'] = mlb(P, (2024, 2025)); sm = surface3(X['MLB']); pr = {a: sm[cell2(X[a])] for a in X}
print("Pitches off the plate by count: share within 0.3 ft of the edge | a foot or more off (% of them) | how often MLB's hitters would chase them; today, the point, MLB")
for i in range(12):
    m = {a: ~d['zone'] & (d['c'] == i) for a, d in X.items()}; print(f"  {CNT[i]} ", ' '.join(f"{100*(X[a]['edge'][m[a]] < .3).mean():5.1f}" for a in X), ' | ', ' '.join(f"{100*(X[a]['edge'][m[a]] > 1).mean():5.1f}" for a in X), ' | ', ' '.join(f"{100*pr[a][m[a]].mean():5.1f}" for a in X))
print('the same by type at two strikes'); 
for t in range(8): m = {a: ~d['zone'] & (d['s'] == 2) & (d['t'] == t) for a, d in X.items()}; print(f"  {T[t]}  ", ' '.join(f"{100*(X[a]['edge'][m[a]] < .3).mean():5.1f}" for a in X), ' | ', ' '.join(f"{100*(X[a]['edge'][m[a]] > 1).mean():5.1f}" for a in X), ' | ', ' '.join(f"{100*pr[a][m[a]].mean():5.1f}" for a in X))
