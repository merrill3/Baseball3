# Can it be done? The brief's fade (by the off-centre share) and a fade by all the exit speed the ball lost, on v2's recorded balls, by arithmetic; then what is left; the league's results through our own field's table; how far apart hitters' mean launch is.   PIT=.. python3 reach22.py     launch = v2's + (tilt x (1 - fade x lost) - 3.2) x path;  exit speed x (1 + sq x path)
from ours22 import *; from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
t, u = balls(); la, e0, p = t.la.values, t.ev.values, t.path.values; a = np.minimum(1, t.u.abs().values)
GT = dict(f1=(.12, 1.32), f2=(1.25, 2.45), f3=(2.15, 3.35), f4=(2.71, 3.91), f5=(2.89, 4.09), neg=(-4.03, -2.63), pop=(.75, 1.55), evair=(.75, 1.15), h95air=(1.9, 3.5))
def go(T, F, sq=0., how='lost'): e = e0 * (1 + sq * p); s = np.clip(1 - e / t.top.values, 0, 1) if how == 'lost' else a; return la + (T * (1 - F * s) - 3.2) * p, e
ER, LR = np.arange(20, 126, 2.), np.arange(-80, 92, 4.)
def tab(v): n = np.histogram2d(e0, la, [ER, LR])[0]; s = np.histogram2d(e0, la, [ER, LR], weights=t.evt.isin(v) * 1.)[0]; return gf(s, .6) / np.maximum(gf(n, .6), 1e-9)
TB = dict(hr=tab([7]), hit=tab([4, 5, 6, 7]), dbl=tab([5])); at = lambda k, x, e: mc(TB[k], [(e - 21) / 2, (np.clip(x, -80, 89) + 78) / 4], order=1, mode='nearest')
V = {4: .88, 5: 1.25, 6: 1.58, 7: 2.03}; WT = sum(V[k] * tab([k]) for k in V); NB = len(t) / 3 / 4860
def res(x, e): h, k, d = (at(n, x, e) for n in ('hr', 'hit', 'dbl')); w = mc(WT, [(e - 21) / 2, (np.clip(x, -80, 89) + 78) / 4], order=1, mode='nearest'); return dict(hr=h, babip=k, dbl=d, woba=w)
def spread(i, v): s = pd.Series(v).groupby(np.asarray(i)).agg(['mean', 'var', 'size']); s = s[s['size'] >= 150]; return np.sqrt(max(0, s['mean'].var() - (s['var'] / s['size']).mean())), s['mean'].std()
if __name__ == '__main__':
    head(); print("the brief's fade, by the off-centre share"); f = lambda n, x, e: (lambda o: (line(n, o), print('      out: ' + (', '.join(k for k in GT if not GT[k][0] <= o[k] <= GT[k][1]) or 'none'))))(table(t, u, x, e))
    for T, F in ((3.2, 0), (3.6, 1), (4., 1.3), (4.4, 1.6), (4.8, 2)): f('tilt %.1f, fade %.1f' % (T, F), *go(T, F, how='off'))
    print('\nby all the exit speed lost');  [f('tilt %.1f, fade %.1f' % (T, F), *go(T, F)) for T, F in ((3.2, 3), (3.5, 3.5), (3.6, 3.6), (3.8, 3.8))]
    print('\nthe same, and .1 to .3 % more exit speed a SD (MLB: .19 points of the most, bat speed held)'); [f('tilt %.1f, fade %.1f, +%.2f %%' % (T, F, 100 * s), *go(T, F, s)) for T, F, s in ((3.5, 3.5, .001), (3.5, 3.5, .0022), (3.6, 3.6, .0022), (3.4, 3.6, .0022), (3.5, 3.5, .003))]
    b = res(la, e0); print('\nThrough our own field, by arithmetic (a table by exit speed and launch; direction not moved):'); O = {'v2': (3.2, 0, 0.), 'fade only': (3.5, 3.5, 0.), 'fade and exit speed': (3.5, 3.5, .0022)}
    for n, (T, F, s) in O.items():
        x, e = go(T, F, s); r = res(x, e); print('  %-20s homers a 100 balls a SD %+.2f (MLB +1.05), a team-game %+.3f; hits in 1,000 balls %+.1f; doubles a team-game a SD %+.3f; value a ball a SD %+.4f | league, less v2: homers %+.3f, hits in 1,000 %+.2f, doubles %+.3f, launch %+.2f | under 0 %.1f %%, 50 on %.1f %%' % (n, per(t, u, 100 * r['hr']), NB * per(t, u, r['hr']), 1000 * per(t, u, r['babip']), NB * per(t, u, r['dbl']), per(t, u, r['woba']), NB * (r['hr'] - b['hr']).mean(), 1000 * (r['babip'] - b['babip']).mean(), NB * (r['dbl'] - b['dbl']).mean(), (x - la).mean(), 100 * (x < 0).mean(), 100 * (x >= 50).mean()))
    print('  what the levers add to a SD, in runs a team-game (value a ball x balls / 1.2): ' + ', '.join('%s %+.3f' % (n, NB / 1.2 * (per(t, u, res(*go(*O[n]))['woba']) - per(t, u, b['woba']))) for n in ('fade only', 'fade and exit speed')))
    m = pd.read_pickle('/root/b3-audit/mlbsw.pkl'); m = m[(m.inplay == 1) & m.launch_angle.notna()]; i = m.batter * 10 + m.y - 2020; print("\nHow far apart hitters' own mean launch is, chance out (as seen), hitters of 150 balls: MLB %.2f (%.2f)" % spread(i.values, m.launch_angle.values)); [print('   %-22s %.2f (%.2f)' % (n, *spread(t.id.values, go(*O[n])[0]))) for n in O]
    r = pd.DataFrame(dict(id=i.values, la=m.launch_angle.values, h=np.random.default_rng(1).random(len(m)) < .5)); q = r.groupby(['id', 'h']).la.mean().unstack(); q = q[r.groupby('id').size() >= 150]; print('   MLB by split halves: %.2f' % np.sqrt(q.cov().iloc[0, 1]))
    for y in (2024, 2025, 2026): k = m.y == y; print('   MLB %d %.2f' % (y, spread(i[k].values, m.launch_angle[k].values)[0]))
