# Step 4b16: the brief's own pairs (496d) read three ways: as spotfake.py read them (raw r), with the noise taken out, and then with the
# pitches taken out too. SKL=.. python3 -I simple.py mlb|our batter|pitcher
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
src, who = sys.argv[1:3]; d = load(src, [who, 'fam', 'h', 'whiff', 'pm', 'game_pk'], '2024-2026' if src == 'mlb' else None); d = d[d.swing == 1]; n = d.groupby([who, 'y']).size(); n = n[n >= 400]
K = {'high fastballs': (d.fam == 0) & (d.h > .66), 'low slow': (d.fam > 0) & (d.h < .33), 'middle': d.h.between(.33, .66), 'low fastballs': (d.fam == 0) & (d.h < .33), 'middle fastballs': (d.fam == 0) & d.h.between(.33, .66), 'middle slow': (d.fam > 0) & d.h.between(.33, .66)}
d['raw'] = 100. * (d.whiff == 1); d['rest'] = d.raw - 100 * d.pm; key = pd.MultiIndex.from_frame(d[[who, 'y']]); d = d[key.isin(n.index)]
def get(v, h=None):
    o = {}
    for a, k in K.items():
        z = d[k.reindex(d.index)] if h is None else d[k.reindex(d.index) & (d.half == h)]; g = z.groupby([who, 'y'])[v].mean(); o[a] = g - g.groupby('y').transform('mean')
    return pd.DataFrame(o).reindex(n.index)
R = get('raw'); rng = np.random.default_rng(1)
H = {v: (get(v, 0), get(v, 1)) for v in ('raw', 'rest')}
ok = R.notna().all(axis=1)
for v in H: ok &= H[v][0].notna().all(axis=1) & H[v][1].notna().all(axis=1)
ids = R.index.get_level_values(0)[ok].values; u, inv = np.unique(ids, return_inverse=True)
def clean(v, w, a, b):
    x, y = H[v][0][ok], H[v][1][ok]; c = lambda p, q: (np.sum(w * x[p].values * y[q].values) + np.sum(w * x[q].values * y[p].values)) / 2 / w.sum(); return c(a, b) / np.sqrt(max(1e-9, c(a, a) * c(b, b)))
one = np.ones(ok.sum()); W = [np.bincount(rng.integers(0, len(u), len(u)), None, len(u))[inv].astype(float) for _ in range(200)]
print(f'== {src} {who}: {ok.sum()} player-seasons of 400 swings or more')
for a, b in (('middle', 'low slow'), ('high fastballs', 'low slow'), ('high fastballs', 'middle'), ('high fastballs', 'low fastballs'), ('low fastballs', 'low slow'), ('middle fastballs', 'middle slow')):
    t = f'  {a} with {b}: raw r {R[a][ok].corr(R[b][ok]):+.2f}'
    for v, l in (('raw', 'noise out'), ('rest', 'noise and pitches out')): z = [clean(v, w, a, b) for w in W]; t += f'; {l} {clean(v, one, a, b):+.2f} ({np.percentile(z,2.5):+.2f} to {np.percentile(z,97.5):+.2f})'
    print(t)
