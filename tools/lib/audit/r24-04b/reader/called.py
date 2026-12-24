# Where MLB's umpires really call strikes: the half-way lines by season (is 2026's lower recorded top real?), and the same place by count.
#   python3 -I called.py CACHE OUT.json
import sys, glob, json, re, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
R = 1.45 / 12; COL = ['balls', 'strikes', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'description']
def load(f):
    d = pd.read_csv(f, sep='\t', usecols=COL, dtype={'description': str}); d['y'] = int(re.search(r'(\d{4})-\d\d\.tsv', f).group(1)); return d.dropna()
def half(v, s, lo, hi, up):   # the place where half the taken pitches are called, by a straight line through 0.05 ft bins
    b = np.arange(lo, hi, .05); m = np.array([s[(v >= a) & (v < a + .05)].mean() for a in b]); c = b + .025
    for i in range(len(b) - 1):
        a, e = m[i], m[i + 1]
        if (up and a < .5 <= e) or (not up and a >= .5 > e): return float(c[i] + .05 * (a - .5) / (a - e))
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as p: d = pd.concat([x for x in p.map(load, sorted(glob.glob(sys.argv[1] + '/pitches-20*.tsv.gz'))) if len(x)], ignore_index=True)
    allp = d; d = d[d.description.isin(['ball', 'blocked_ball', 'called_strike'])].copy(); d['s'] = d.description == 'called_strike'; d['ax'] = d.plate_x.abs(); out = {'season': {}, 'count': {}, 'whole': {}}
    def lines(g):
        m, w = g[g.ax < .5], g[(g.plate_z > 2) & (g.plate_z < 3)]
        return dict(bottom=half(m.plate_z, m.s, 1, 2.2, True), top=half(m.plate_z, m.s, 2.9, 4.1, False), side=half(w.ax, w.s, .5, 1.3, False))
    for y, g in d.groupby('y'):
        l = lines(g); a = allp[allp.y == y]; out['season'][int(y)] = {**l, 'recorded_padded': [float(a.sz_bot.mean() - R), float(a.sz_top.mean() + R)], 'pitches_in_called_box': 100 * float(((a.plate_x.abs() <= l['side']) & (a.plate_z >= l['bottom']) & (a.plate_z <= l['top'])).mean())}
    q = d[d.y.isin([2024, 2025])].copy(); a = allp[allp.y.isin([2024, 2025])]; L = lines(q); out['L'] = L
    # the edge's distance from the league's own called box: taken pitches within 0.2 ft of it, called %, by count, in 4 slices so place is held
    e = lambda x: np.maximum(np.maximum(x.plate_x.abs() - L['side'], L['bottom'] - x.plate_z), x.plate_z - L['top'])
    q['e'] = e(q); q['c'] = q.balls * 3 + q.strikes; q = q[q.e.abs() < .2]; q['b'] = np.floor((q.e + .2) / .1).clip(0, 3); w = q.groupby('b').size() / len(q)
    t = q.groupby(['c', 'b']).s.mean().unstack(); out['edge_called_by_count'] = (100 * (t * w).sum(axis=1)).tolist()
    a = a.assign(c=a.balls * 3 + a.strikes, i=e(a) <= 0); out['called_box_by_count_2024_25'] = (100 * a.groupby('c').i.mean()).tolist(); out['called_box_all'] = 100 * float(a.i.mean())
    # each count's own called box: the zone the pitcher really had there
    out['count'] = {f'{c // 3}-{c % 3}': lines(d[d.y.isin([2024, 2025]) & (d.balls * 3 + d.strikes == c)]) for c in range(12)}
    json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out, indent=0))
