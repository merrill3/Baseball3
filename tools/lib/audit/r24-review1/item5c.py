# What takes our .300 hitters away: qualified hitters' averages with one thing changed at a time.   python3 item5c.py -> out/item5c.txt
import lib, numpy as np
M = [lib.mlb(y)['bat'] for y in lib.YEARS]; O = [lib.our(s)['bat'] for s in lib.SEEDS]; q = lambda d: d[d.PA >= 502]; lg = lambda D: np.mean([d.H.sum() / d.AB.sum() for d in D]); gap = lg(M) - lg(O); r = np.random.default_rng(5); o = []
def say(n, V): o.append('%-72s %6.1f %6.1f %7.3f %7.3f %7.4f' % (n, np.mean([(v >= .3).sum() for v in V]), np.mean([(v < .22).sum() for v in V]), np.mean([v.max() for v in V]), np.mean([v.mean() for v in V]), np.mean([v.std() for v in V])))
o.append('qualified hitters (502+ plate appearances), a season'.ljust(72) + '  .300+  <.220    best    mean      sd')
say('MLB', [q(d).AVG for d in M]); say('ours', [q(d).AVG for d in O]); say('ours, everybody raised by the league\'s gap (%.4f)' % gap, [q(d).AVG + gap for d in O]); m = np.mean([q(d).AVG.mean() for d in M])
say('ours, only the 134 busiest', [d.nlargest(134, 'PA').AVG for d in O]); say('ours, the 134 best bats among the busy (wOBA)', [q(d).nlargest(134, 'wOBA').AVG for d in O]); say('  the same, raised by the league\'s gap', [q(d).nlargest(134, 'wOBA').AVG + gap for d in O])
tr = lambda D: np.sqrt(max(0, np.mean([q(d).AVG.var() - (q(d).AVG * (1 - q(d).AVG) / q(d).AB).mean() for d in D]))); o.append('true spread of average among qualified hitters (luck taken out): MLB %.4f, ours %.4f' % (tr(M), tr(O))); t = '\n'.join(o); print(t); open('out/item5c.txt', 'w').write(t + '\n')
