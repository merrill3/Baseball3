# What brings w1's homers down, by arithmetic on w1's own balls: a little less bat speed, launch, or a smaller hidden trait. Each beside flies, grounders, pitch types and the launch gates.   ARM22="w1 104,105,106" PIT=.. python3 second22.py
from reach22 import *
import subprocess
q0 = t.ev.values; b0 = res(la, q0); T_ = t.t.values; lost = np.clip(1 - q0 / t.top.values, 0, 1); keep = 1 - lost
def show(n, x, e):
    r = res(x, e); d = lambda k: (r[k] - b0[k]); f = lambda lo, hi: 1000 * (r['hit'][(x >= lo) & (x < hi)].mean() - b0['hit'][(la >= lo) & (la < hi)].mean()); r_ = lambda i: 100 * d('hr')[T_ == i].mean(); g = lambda i: 100 * ((x[T_ == i] < 10).mean() - (la[T_ == i] < 10).mean())
    print('%-28s homers %+.4f, doubles %+.4f, BABIP %+.5f, runs %+.3f, flies %+.2f, liners %+.2f, grounders %+.2f (in 1,000) | homers a 100, FF %+.3f CU %+.3f FS %+.3f | under 10 deg, FF %+.2f SI %+.2f | exit speed %+.3f, 95+ %+.2f' % (n, NB * d('hr').mean(), NB * d('dbl').mean(), ((r['hit'] - r['hr']).sum() / (1 - r['hr']).sum() - (b0['hit'] - b0['hr']).sum() / (1 - b0['hr']).sum()), NB / 1.2 * d('woba').mean(), f(25, 50.0001), f(10, 25), f(-91, 10), r_(0), r_(5), r_(7), g(0), g(1), (e - q0).mean(), 100 * ((e >= 95).mean() - (q0 >= 95).mean())))
_res = res
def res(x, e): o = _res(x, e); o['hit'] = o['babip']; return o
b0 = res(la, q0)
for m in (.1, .15, .2): show('usual swing -%.2f mph' % m, la - .45 * m, q0 - 1.224 * m * keep)
for a_ in (.2, .4, .6): show('attack -%.1f' % a_, la - a_, q0)
for a_ in (.2, .4): show('four-seamers -%.1f' % a_, la - a_ * (T_ == 0), q0)
