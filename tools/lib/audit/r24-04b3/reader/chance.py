# Question 3: the chance that an arm passes each season line, and all, on twelve fresh seasons.   python3 chance.py MLB_DIR PIT_DIR ARM ...   [walks=8.13] MLB's walks for the line, e.g. walks=8.40
# Seeds drawn twice with replacement (six for what we don't know of the mean, twelve for the judge), the same seeds for both sides. Levels of walks, strikeouts and runs are put on the 24 judge seasons after step 4b
# (drift.md: 8.29, 22.66, 4.417), as 104 to 109 walk and strike out a little more. The numbers were fitted on these six seeds, so read the chance as an upper limit. The place gates aren't in it.
import sys; from arms import *
op = dict(a.split('=') for a in sys.argv[3:] if '=' in a); arms_ = [a for a in sys.argv[3:] if '=' not in a]; T0 = vals('today'); R = np.random.default_rng(5); band = {l['id']: l['band'] for l in RU if l['id'] in T0}; skip = [k for k in T0 if k.startswith('g4b 2')]
if 'walks' in op: band['g BB%'] = {**band['g BB%'], 'mlb': float(op['walks'])}
sh = {'g BB%': 8.29 - T0['g BB%'].mean(), 'g K%': 22.66 - T0['g K%'].mean(), 'g runs': 4.417 - T0['g runs'].mean()}
for a in arms_:
    V = vals(a); N = 4000; ok = {k: np.zeros(N, bool) for k in T0 if k not in skip}
    for n in range(N):
        i = R.choice(R.integers(0, 6, 6), 12)
        for k in ok: h = T0[k][i].mean() + sh.get(k, 0); lo, hi = limits(band[k], h); ok[k][n] = lo <= V[k][i].mean() + sh.get(k, 0) <= hi
    al = np.all(list(ok.values()), 0).mean(); print(f'{a:7s} every line {100 * al:3.0f} %; the tight ones: ' + ', '.join(f'{k[2:]} {100 * v:.0f}' for k, v in sorted(((k, v.mean()) for k, v in ok.items()), key=lambda x: x[1]) if v < .97))
