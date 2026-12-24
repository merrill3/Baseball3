# What everyone missed: (1) sliders by place; (2) the high edge: does moving the middle of the bat's error with height (not its spread) mend misses and fouls together? Arithmetic on the point's swings, level only as an illustration.   SCR=.. python3 high.py PIT_DIR SEED
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/..', H]
import arith9 as A; import numpy as np
d = A.eng(sys.argv[1], 'jbuild', [int(sys.argv[2])]); A.REACH = np.ones(8); A.SHARE = np.ones(3); o = A.Swings(d, 2); d = o.d; P = A.places(d)
def go(): return o.run(side=(-.4967, -.2648), height=(-.1524, -.1322), round=1.2689, share=np.ones(3))
m, f = go(); print('misses, ours less MLB at like places, points: every type | sliders | changeups | four-seamers (share of that type\'s swings)')
for k, z in P.items(): print('%-22s' % k + ' | '.join('%+5.1f (%4.1f %%)' % (100 * (m - o.pm)[z & q].mean(), 100 * z[q].mean()) for q in [d['t'] >= 0, d['t'] == 3, d['t'] == 6, d['t'] == 0]))
mu = d['mean'].copy(); print('mean error now (engine units): all %.3f, |mean| %.3f; bat reach %.3f, spread about %.3f' % (mu.mean(), abs(mu).mean(), d['r0'][d['r0'] > 0].mean(), np.abs(d['off']).mean()))
KS = ['high, just off', 'high, just in', 'far high', 'low, just off', 'low, just in', 'far low', 'middle']; print('\nshift of the middle, in shares of the bat\'s reach a foot above the zone\'s middle'); R = d['r0'][d['r0'] > 0].mean()
for sgn in (1, -1):
  for a in (0, .1, .2, .3, .4):
    d['mean'] = mu + sgn * a * R * np.maximum(0, d['z_'] - 2.55); m, f = go(); c = 1 - m; print('%+.1f  ' % (sgn * a) + ' | '.join('%s miss %+.1f foul %+.1f' % (k, 100 * (m - o.pm)[P[k]].mean(), 100 * (c * (f - o.pf))[P[k]].sum() / c[P[k]].sum()) for k in KS) + ' | all misses %.2f' % (100 * m.mean()))
