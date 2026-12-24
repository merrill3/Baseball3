# Question 5: why our starters go deeper, MLB beside the stored seasons.   python3 starts.py MLB_DIR PIT_DIR ARM ...
import sys, json; from lib5 import *
md, pd, arms = sys.argv[1], sys.argv[2], sys.argv[3:]; OUT = {}
for y in range(2022, 2027):                                            # pitches and batters of each game's first two pitchers, one a side
    Z = np.load(f"{md}/{y}.npz"); o = np.argsort(Z["pa"], kind="stable"); z = {k: Z[k][o] for k in ("gm","pid","inn","last","pa","o")}; gm, pid, inn = z['gm'], z['pid'], z['inn']
    side = z['pa']; first = {}; key = gm.astype(np.int64) * 10 ** 7 + pid; u, i, n = np.unique(key, return_index=True, return_counts=True); g = gm[i]; e = np.lexsort((i, g)); rank = {}; ini = inn[i][e]; ge = g[e]; ne = n[e]; ue = u[e]; st = []
    bat = np.bincount(np.searchsorted(u, key), z['last'])[e]; s = 0
    for a in np.r_[np.flatnonzero(np.r_[True, ge[1:] != ge[:-1]])]: st += [a, a + 1]                       # the first two pitchers seen: each side's starter
    st = np.array([x for x in st if ini[x] == 1]); OUT[y] = (ne[st].mean(), bat[st].mean(), len(st), len(z['o']) / z['last'].sum())
for y, v in OUT.items(): print(f'MLB {y}: pitches a start {v[0]:.1f}, batters a start {v[1]:.2f} ({v[2]} starts), pitches a batter all pitchers {v[3]:.3f}')
for a in arms: L = [json.load(open(f'{pd}/{a}-{s}.json'))['line'] for s in range(104, 110)]; print(a, ' '.join(f"{k.split('.')[1]} {np.mean([l[k] for l in L]):.3f}" for k in ('league.starter_pitches_per_start', 'league.pitches_per_pa', 'league.starter_ip_per_start', 'league.runs', 'league.obp', 'league.errors')))
