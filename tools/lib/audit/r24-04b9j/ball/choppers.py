# Balls hit steeply down: share of balls in play, hits and errors by launch and by exit speed, ours beside MLB's.   SCR= python3 choppers.py today:116,117 k4:116,117
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); A = sys.argv[1:]; sys.argv = sys.argv[:1]; exec(open(H + '/priceus.py').read())
m = pd.read_pickle(os.environ['SCR'] + '/tab.pkl'); m = m[(m.bunt != 1) & m.description.eq('hit_into_play')]; f = lambda c: pd.to_numeric(m[c], errors='coerce').astype(float).values; e, l = f('launch_speed'), f('la'); g = ~np.isnan(e + l); ev = m.events.astype(str)
D = {'MLB': (e[g], l[g], ev.isin(['single', 'double', 'triple', 'home_run']).values[g], ev.eq('field_error').values[g])}
for q in A: a, s = q.split(':'); r = np.concatenate([np.fromfile(f'{P}/{a}-{x}.rec', RT) for x in s.split(',')]); r = r[(r['f'] & 4) > 0]; k = r['evt'].astype(int); D[a] = (r['ev'].astype(float), r['la'].astype(float), (k >= 4) & (k <= 7), k == 9); print(a, 'event codes', np.bincount(k))
LB = [(-91, -60), (-60, -40), (-40, -30), (-30, -20)]; EB = [(0, 60), (60, 75), (75, 85), (85, 95), (95, 130)]
def row(n, z): print('%-22s' % n + ' | '.join('%-5s %5.2f %5.1f %5.1f' % (d, 100 * z(*D[d][:2]).mean(), 100 * D[d][2][z(*D[d][:2])].mean(), 100 * D[d][3][z(*D[d][:2])].mean()) for d in D))
print('each: share of balls in play %, hits %, errors %'); row('launch under -20', lambda e, l: l < -20)
for a, b in LB: row('launch %d to %d' % (a, b), lambda e, l: (l >= a) & (l < b))
for a, b in EB: row('under -20, %d to %d mph' % (a, b), lambda e, l: (l < -20) & (e >= a) & (e < b))
for a, b in EB: row('-20 to -5, %d to %d mph' % (a, b), lambda e, l: (l >= -20) & (l < -5) & (e >= a) & (e < b))
