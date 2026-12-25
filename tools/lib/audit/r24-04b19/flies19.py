# Why flies fall in as they do: shares and hits by exit speed and by launch, two arms beside MLB; and each arm's flies at the other's shares.   SCR=.. python3 flies19.py ARM ARM SEED,SEED
from lib13 import *
A, B = sys.argv[1:3]; sd = sys.argv[3].split(','); M = mlb('mlball'); EB_ = [0, 60, 70, 75, 80, 85, 90, 95, 100, 105, 130]; LB_ = [25, 28, 31, 35, 40, 45, 50.0001]
def f(d): d = d[(d.la >= 25) & (d.la <= 50)].copy(); d['h'] = np.isin(d.k, (1, 2, 3, 4)) * 1000.; d['hr'] = (d.k == 4) * 1000.; d['e'] = cuts(d.ev, EB_); d['l'] = cuts(d.la, LB_); d['s'] = np.clip(np.digitize(d.pull, [-25, -8, 8, 25]), 0, 4); return d
X = {n: f(pd.concat([bip(f'{S}/pit/{n}-{s}.bip') for s in sd], ignore_index=True)) for n in (A, B)}; X['MLB'] = f(M)
for n, d in X.items():
    print('%s: hits %.1f, homers %.1f, the rest %.1f' % (n, d.h.mean(), d.hr.mean(), 1000 * (d.h - d.hr).sum() / (1000 - d.hr).sum()))
    for nm, c in (('exit speed', 'e'), ('launch', 'l'), ('side, pull last', 's')): g = d.groupby(c); print('  %-16s share %s\n  %-16s hits  %s' % (nm, ' '.join('%5.1f' % v for v in 100 * g.size() / len(d)), '', ' '.join('%5.0f' % v for v in g.h.mean())))
a, b = X[A], X[B]
for nm, c in (('speed', ['e']), ('launch', ['l']), ('side', ['s']), ('speed x launch', ['e', 'l']), ('all three', ['e', 'l', 's'])): ra = a.groupby(c).h.mean(); w = b.groupby(c).size() / len(b); wa = a.groupby(c).size() / len(a); t = pd.concat([ra, w, wa], axis=1).fillna(0); print('  %s to %s from shares by %-15s %+.1f in 1,000' % (A, B, nm, (t.iloc[:, 0] * (t.iloc[:, 1] - t.iloc[:, 2])).sum()))
