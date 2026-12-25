# Our own balls through two fields: hits, doubles, triples in 1,000 by kind, bases empty, with what the games themselves gave.   SCR=.. python3 pair13.py BALLS.pkl NAME=FILE,.. ..
from lib13 import *; B = pd.read_pickle(S + '/' + sys.argv[1]); M = mlb('mlball'); R = {'MLB': M, 'games': B}
for q in sys.argv[2:]: n, f = q.split('='); R[n] = pd.concat([toss(x) for x in f.split(',')])
print('%-10s' % '' + ' '.join('%-26s' % x for x in CN) + ' under -20 |  2B   3B   HR  BABIP'); f = lambda k, a: 1000 * k.isin(a).mean()
for n, d in R.items(): c = cuts(d.la, CL); print('%-10s' % n + ' '.join('%5.1f%%%4.0f 2B%3.0f 3B%2.0f HR%3.0f ' % (100 * (c == i).mean(), f(d.k[c == i], [1, 2, 3, 4]), f(d.k[c == i], [2]), f(d.k[c == i], [3]), f(d.k[c == i], [4])) for i in range(4)) + '  %4.0f |%5.1f%5.1f%5.1f  .%4.0f' % (f(d.k[d.la < -20], [1, 2, 3, 4]), f(d.k, [2]), f(d.k, [3]), f(d.k, [4]), 1e4 * d.k.between(1, 3).sum() / (d.k != 4).sum()))
