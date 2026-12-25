# Misses a swing by the pitcher's own fastball speed, ours beside MLB's pitchers at the same speeds: his fastball and all his pitches.   SCR=.. python3 speeds.py ARM:SEEDS ..   (MLB from tab.py's file. Starters: MLB's face a hitter 1.35 times on average or more, ours throw half their pitches or more as the starter)
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); A = sys.argv[1:]; sys.argv = sys.argv[:1]; exec(open(H + '/priceus.py').read()); E = [0, 90.5, 92, 93.5, 95, 96.5, 98, 120]
def table(d, n):
    f = d[d.fb]; c = f.groupby(['pid', 'y', 't']).agg(m=('t', 'size'), v=('spd', 'mean')).reset_index().sort_values('m').groupby(['pid', 'y']).tail(1).set_index(['pid', 'y']); g = d.groupby(['pid', 'y']).agg(n=('sw', 'size'), sw=('sw', 'sum'), ms=('ms', 'sum'), tto=('tto', 'mean')); h = f.groupby(['pid', 'y']).agg(fsw=('sw', 'sum'), fms=('ms', 'sum')); g = g.join(h).join(c).dropna(); g = g[(g.n >= 300) & (g.m >= 75)]; g['b'] = np.digitize(g.v, E) - 1; g['S'] = g.tto >= (1.35 if n[:3] == 'MLB' else .5)
    def rate(x, a, b): r = x[a].sum() / x[b].sum(); return 100 * r, 100 * np.sqrt(((x[a] - r * x[b]) ** 2).sum()) / x[b].sum()
    print('%-22s pitchers %5d, mean speed %.1f (spread %.2f)' % (n, len(g), np.average(g.v, weights=g.n), g.v.std()))
    for w, q in (('all', g), ('starters', g[g.S]), ('relievers', g[~g.S])):
        for l, a, b in (('fastball', 'fms', 'fsw'), ('all pitches', 'ms', 'sw')): print('   %-10s %-12s' % (w, l) + ' '.join('%6.1f (%.1f)' % rate(q[q.b == i], a, b) if (q.b == i).sum() > 3 else '      .     ' for i in range(7)))
print('own fastball, mph        under 90.5      to 92     to 93.5      to 95     to 96.5      to 98     98 and up')
m = pd.read_pickle(os.environ['SCR'] + '/tab.pkl'); m = m[(m.bunt != 1)] if 'bunt' in m else m
table(pd.DataFrame(dict(y=m.y, pid=m.pitcher, t=m.pitch_type, spd=m.release_speed, sw=m.swing == 1, ms=m.whiff == 1, tto=m.n_thruorder_pitcher, fb=m.hv)), 'MLB 2024-26')
for q in A: a, s = q.split(':'); d = pd.concat([one(a, int(x)) for x in s.split(',')]); d['fb'] = d.t < 2; table(d, a)
