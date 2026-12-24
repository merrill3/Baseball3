# Do hitters sit on fastballs? Swings at pitches 0.4 ft or more inside the zone, where neither a lean nor a blur changes much, by type and count, MLB 2024-25 (r24-04b5/reader/mlb.py's pack) and ours; then the best by arithmetic with a take a type.   python3 heart.py MLB.npz PIT_DIR SEEDS
from lib8 import *; import importlib.util; from scipy.optimize import least_squares
s_ = importlib.util.spec_from_file_location('L5', H + '/../r24-04b5/reader/lib.py'); L5 = importlib.util.module_from_spec(s_); s_.loader.exec_module(L5)
M = L5.mlb(sys.argv[1], [2024, 2025]); d = rec(sys.argv[2], 'today', [int(x) for x in sys.argv[3].split(',')], True); print('swings at pitches 0.4 ft or more inside, %'); G = [('0-0', lambda x: x['c'] == 0), ('0-1, 1-1, 1-0', lambda x: np.isin(x['c'], (1, 3, 4))), ('2-0, 2-1, 3-1', lambda x: np.isin(x['c'], (6, 7, 10))), ('two strikes', lambda x: x['s'] == 2)]
for n, f in G:
    for a, x in (('MLB', M), ('ours', d)): print(f'  {n:14s} {a:5s}', ' '.join('%s %5.1f' % (T[t], 100 * x['sw'][k].mean()) for t in range(8) for k in [f(x) & (x['e'] < -.4) & (x['t'] == t)]))
w = want8(d); two = d['s'] == 2; E0 = d['line'] - edge(d['sx'], d['sz']) - d['o'] + .097
print('\nthe best by arithmetic: off / in before two strikes, off / in with two (each count\'s level left as it is)')
KN = {'lean + blur': (1, 1, 0, 0), 'lean + take': (1, 0, 1, 0), 'lean + blur + take': (1, 1, 1, 0), 'lean + take + two-strike lean': (1, 0, 1, 1), 'all four': (1, 1, 1, 1)}
for nm, on in KN.items():
    on = np.array(on, bool); print(' ', nm); tot = np.zeros(4)
    for t in range(8):
        k = np.where(d['t'] == t)[0][::3]; W, q2, o, E, sd, tk = w[k], two[k], d['off'][k], E0[k], d['nsd'][k], d['tk'][k]; m4 = [o & ~q2, ~o & ~q2, o & q2, ~o & q2]; nn = np.sqrt([x.mean() for x in m4])
        def f(z): v = np.zeros(4); v[on] = z; p = (1 - np.minimum(1, tk * np.exp(v[2]))) * Phi((E + v[0] + v[3] * q2) / (sd * np.exp(v[1]))); return np.r_[np.array([100 * (p - W)[x].mean() for x in m4]) * nn, .02 * z]
        r = least_squares(f, np.zeros(on.sum()), diff_step=.01, max_nfev=25, bounds=(-1.6, 1.6)).x; g = f(r)[:4] / nn; v = np.zeros(4); v[on] = r; tot += abs(g) * nn ** 2 * len(k); print(f'    {T[t]}  lean {v[0]:+.3f}  blur x {np.exp(v[1]):.2f}  take x {np.exp(v[2]):.2f}  two strikes {v[3]:+.3f}  |', row(g))
    print('    average', ' off %.2f, in %.2f' % ((tot[0] + tot[2]) / (d['off'].sum() / 3), (tot[1] + tot[3]) / (d['zone'].sum() / 3)))
