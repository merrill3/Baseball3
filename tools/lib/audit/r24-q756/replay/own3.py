# own check: MLB's out-at-home rows with and without the 9 outs at home that followed a first throw or step elsewhere
import numpy as np, pandas as pd
q = pd.read_pickle('/root/w/r738.pkl'); M = q[q.occ == 7]
def cnt(h):
    c = np.array([h[M.y == y].sum() for y in sorted(M.y.unique())]) * 30 / 29; return c.mean(), max(c.std(ddof=1) / 3 ** .5, (c.mean() / 3) ** .5), c
ours = np.array([81, 103, 85, 91.])  # read below from my own reader's printed seasons, then recomputed exactly
import sys; sys.argv = ['x']
x = []
for s in (631, 632, 633, 634):
    a = np.fromfile('/root/w/n738/home-%d.h3' % s, dtype='<f4').reshape(-1, 30)
    x.append((s, a))
import json, subprocess
P = json.loads(subprocess.run(['node', '-e', "const {loadCore}=require('/root/w/c738/tools/lib/load.js');const B=loadCore();console.log(JSON.stringify(B.teams.list.map((t,i)=>[i,t.park.name||t.park])))"], capture_output=True, text=True).stdout)
BAD = [i for i, n in P if n in ('Parc du Vieux-Port', 'Arroyo Field')]
c = np.array([((a[:, 23] < 9.5) & ~np.isin(a[:, 28], BAD) & (a[:, 1] == 7) & (a[:, 20] == 4) & (a[:, 25] == 0)).sum() for s, a in x]) * 30 / 28
o = (c.mean(), max(c.std(ddof=1) / 2, (c.mean() / 4) ** .5))
for nm, h in (('every out at home on the runner from third', M.x3 == 4), ('only after a first throw home', (M.x3 == 4) & (M['first'] == 4))):
    m = cnt(h); print('%-44s MLB %.1f (%.1f) [%s] | candidate %.1f (%.1f) | gap %+.2f errors' % (nm, m[0], m[1], ' '.join('%.0f' % v for v in m[2]), o[0], o[1], (o[0] - m[0]) / np.hypot(o[1], m[1])))
for u in (0, 1):
    k = (M.outs_when_up == u); a = (M.x3 == 4) & k; b = a & (M['first'] == 4)
    print('home then another, %d out: MLB %.1f of %d outs at home; only after a first throw home %.1f of %d' % (u, 100 * (M.got[a] > 1).mean(), a.sum(), 100 * (M.got[b] > 1).mean(), b.sum()))
