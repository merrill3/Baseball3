# Point 3: the ladder's moved rows, worked out again over many seasons. Hitters of 250 plate appearances or more (the ladder also takes 300 competitive swings).   SCR=SCRATCH python3 p3.py SEEDS(305-316)
from com import *; a, z = map(int, sys.argv[1].split('-')); SD = list(range(a, z + 1)); Q = [5, 25, 50, 75, 95]
def rows(d):
    i = np.unique(d['bid'], return_inverse=True)[1]; pa = np.bincount(i, d['evt'] > 0); K = pa >= 250; o = d['off']; f = d['cl'] == 0; b, s = d['b'], d['s']
    def r(m, y=None, k=1): n = np.bincount(i, m); return np.where(n >= k, 100 * np.bincount(i, m & d['sw']) / np.maximum(n, 1), np.nan)[K]
    cf, co = r(o & f, k=30), r(o & ~f, k=30); cu = r(o & (d['cl'] == 2), k=20); cb = r(o & (d['cl'] == 1), k=30); zs = r(~o); ch = r(o); ip = d['ip'] & np.isfinite(d['ev']); ev = (np.bincount(i, np.where(ip, d['ev'], 0)) / np.maximum(1, np.bincount(i, ip)))[K]
    R = {'chase, fastballs': cf, 'chase, changeups and splitters': cu, 'chase, breaking': cb, 'chase, all but fastballs': co, 'off-speed less fastballs': co - cf, 'zone swing': zs, 'zone swing, same hand': r(~o & d['same'], k=100), 'zone swing, ahead': r(~o & (b > s) & (s < 2), k=30), 'zone swing, behind': r(~o & (s > b), k=30), 'zone swing, two strikes': r(~o & (s == 2), k=30), 'chase, all': ch, 'exit speed': ev}
    out = {k: np.nanpercentile(v, Q) for k, v in R.items()}; out['link zone swing and chase'] = np.array([np.corrcoef(zs, ch)[0, 1]] * 5); return out
MY = {y: rows(mlb([y])) for y in (2021, 2022, 2023, 2024, 2025, 2026)}; E = {k: [rows(eng(k, [s])) for s in SD] for k in ('head', 'point')}
print('5th, 25th, 50th, 75th, 95th hitter: today > the point (se of the point) | MLB 24-26 [its range over 2021-26]. ~ the point inside MLB\'s range; n nearer the MLB mean than today; F farther by over two se')
for k in MY[2025]:
    h, p = (np.array([x[k] for x in E[a_]]) for a_ in ('head', 'point')); M = np.array([MY[y][k] for y in MY]); m = M[3:].mean(0); n = 1 if k.startswith('link') else 5
    for j in range(n): dh, dp = abs(h[:, j].mean() - m[j]), abs(p[:, j].mean() - m[j]); se = (p[:, j] - h[:, j]).std(ddof=1) / len(SD) ** .5; f = '%.3f' if n == 1 else '%.1f'; print(f'  {k:31s} {"" if n == 1 else "p%d" % Q[j]:4s}', f'{f} > {f} (%.2f) | {f} [{f}, {f}]' % (h[:, j].mean(), p[:, j].mean(), se, m[j], M[:, j].min(), M[:, j].max()), '~' if M[:, j].min() <= p[:, j].mean() <= M[:, j].max() else ' ', 'n' if dp < dh else 'F' if dp - dh > 2 * se else '-')
