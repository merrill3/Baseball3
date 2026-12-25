# What the levers can reach, by arithmetic on p2c's recorded swings: each place's misses, how much they move for a wider spread, and the shape the uppercut needs.   python3 reach.py ARM SEED,SEED
import sys; from lib14 import *
d = ours(sys.argv[1], [int(x) for x in sys.argv[2].split(',')]); d['p'] = pm(d); e = .02; d['s'] = (pm(d, np.exp(e)) - pm(d, np.exp(-e))) / (2 * e)
print(len(d), 'swings, misses %.2f, by the formula %.2f; centre of heights %.2f ft; Swing Path sd %.2f, high-low sd %.2f; mistimed past reach %.2f %%' % (d.miss.mean(), d.p.mean(), d.z.mean(), d.groupby('id').sp.first().std(), d.groupby('id').hl.first().std(), 100 * (d.R <= 0).mean()))
g = d.groupby('pl'); W = g.size().values / len(d); sens = g.s.mean().values; need = MLBD * AA
print('place            share  misses  formula  mean ft  mean in  spread in  points for +10 % spread   MLB points an SD   lever an SD')
for i, n in enumerate(PL): q = d[d.pl == i]; print('%-14s %6.1f%% %7.1f %8.1f %8.2f %8.2f %8.2f %14.2f %22.2f %17.3f' % (n, 100 * W[i], q.miss.mean(), q.p.mean(), q.z.mean(), q['mean'].mean(), q.sd.mean(), sens[i] / 10, need[i], need[i] / sens[i]))
print('all: the six at our shares give %+.2f an SD; one number for all places that gives 2.4: %.3f ->' % ((W * need).sum(), 2.4 / d.s.mean()), ' '.join('%s %+.2f' % (n, 2.4 / d.s.mean() * x) for n, x in zip(PL, sens)))
f = lambda q: q.groupby(['id', 'b']).r.mean().unstack()
d['b'] = np.where(d.h > .667, 'hi', np.where(d.h < .333, 'lo', 'mid')); key = [d.t, pd.cut(d.h, [-9, -.3, 0, .2, .4, .6, .8, 1, 1.3, 9], labels=False), pd.cut(d.ins, [-9, -1, -.5, 0, .5, 1, 9], labels=False), d.k, d.seed]
d['r'] = d.p - d.p.groupby(key).transform('mean'); G = d.groupby('id').agg(n=('r', 'size'), g=('r', 'mean'), con=('con', 'first'), sp=('sp', 'first')); a = f(d); a = a[G.n >= 400]; G = G[G.n >= 400]; x = a.hi - a.lo
print('gap up less down by the formula (no luck in it): spread %.2f, with general misses r %+.2f, slope %+.3f; with Contact r %+.2f; general spread %.2f; hitters %d' % (x.std(), x.corr(G.g), np.polyfit(G.g, x, 1)[0], x.corr(np.log(G.con)), G.g.std(), len(x)))
for b in ('hi', 'mid', 'lo'): print('  a hitter who misses a point more in general, %-3s: %+.2f' % (b, np.polyfit(G.g, a[b], 1)[0]))
