# What else the set moves: hits by kind of ball, a steep swing's cost by place (4b14's gate), how much a flat, a mid and a steep hitter miss.   SCR=.. python3 side21.py TAG ..
from places21 import *
for tag in sys.argv[1:]:
    d = gO(ours(tag)); b = d['ip'] & (d['code'] < 12) & np.isfinite(d['la']); la = d['la']; hr = d['code'] == 11; f = lambda m: (d['hit'] & ~0 & m & b).sum() / (m & b).sum()
    k = [('grounders', la < 10), ('liners', (la >= 10) & (la < 25)), ('flies', (la >= 25) & (la <= 50)), ('pop-ups', la > 50)]; print(tag, 'hits in 1,000, homers counted:', ' '.join('%s %.0f' % (n, 1000 * f(m)) for n, m in k), '| BABIP %.4f' % ((d['hit'] & ~hr & b).sum() / (b & ~hr).sum()))
    W = lib9.want9(d); fast = d['t'] < 3; hh = (d['z'] - 1.6) / 1.9; r = 100 * (d['wh'] - W[0]); out = []
    for nm, m in (('fast high', fast & (hh > .667)), ('fast middle', fast & (hh > .333) & (hh <= .667)), ('fast low', fast & (hh <= .333)), ('slow high', ~fast & (hh > .667)), ('slow middle', ~fast & (hh > .333) & (hh <= .667)), ('slow low', ~fast & (hh <= .333)), ('all', fast | True)): x, y = d['spath'][m], r[m]; s = np.cov(x, y)[0, 1] / x.var(); out.append('%s %+.2f' % (nm, s * d['spath'].std()))
    print('   misses for one SD of Swing Path:', ', '.join(out)); lo = d['h'] < 0; print('   swings %d' % len(la))
