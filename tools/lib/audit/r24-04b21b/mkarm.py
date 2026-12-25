# A fit (aimn.py's OUT) as an arm's levers on w2: w2's own levers and the fit's.   SCR=.. [SQ=.22] python3 mkarm.py FIT.json ARM.json
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); out = sys.argv[2]; sys.argv = [sys.argv[0], sys.argv[1], '-']
from aimn import *
p = {k: np.array([v[t] for t in T] if isinstance(v, dict) else v, float) for k, v in N0['by'].items()}; q = {**W2, **arm(p, N0.get('up', 0.))}; q['SWING.near']['at'] = {t: [round(x, 3) for x in v] for t, v in q['SWING.near']['at'].items()}; q['SWING.near']['sd'] = [round(x, 3) for x in q['SWING.near']['sd']]; json.dump(q, open(out, 'w'), indent=1); print(len(W2), 'levers of w2,', len(q), 'in all')
