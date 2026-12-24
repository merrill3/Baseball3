# How far each MLB season itself sits from the 2024-25 fit, by strikes: is a gap of ours bigger than MLB's own wobble?   SCR=.. python3 years.py swing|call|miss|foul
from fits import *
F = load('mlb24-25')
for y in range(2022, 2026):
    d = mlb([y]); d = sub(d, np.random.default_rng(0).random(len(d['c'])) < .6); w, t = ask(d)[sys.argv[1]]; g = 100 * (t[w] - F[sys.argv[1]].predict_proba(X(d)[w])[:, 1]); s = d['s'][w]; c = d['c'][w]; off = (d['e'] > 0)[w]
    print(sys.argv[1], y, 'strikes', ' '.join('%+.2f' % g[s == k].mean() for k in range(3)), '| in', '%+.2f' % g[~off].mean(), 'off', '%+.2f' % g[off].mean(), '| counts', ' '.join('%+.1f' % g[c == k].mean() for k in range(12)))
