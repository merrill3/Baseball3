# Settings side by side on MLB's balls: ours less MLB's on the very same balls, hits (and doubles) in 1,000, by launch.   SCR=.. python3 lev13.py DIR NAME ..      The error of a cell is about 1000 * sqrt(.2 / its balls), less between two settings (the same random numbers).
from lib13 import *
M = pd.read_pickle(S + '/mlb.pkl'); K = M.events.map(EV).fillna(0).astype(int).values; O = sys.argv[1]; hit = lambda k: (k >= 1) & (k <= 4)
B = [-91, -40, -20, -12, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 50, 91]
def line(t, x, y, d, n=0): c = cuts(d.la, B); N = np.bincount(c, minlength=15); g = cuts(d.la, CL); G = np.bincount(g, minlength=4); v = np.bincount(c, x - y, 15) / N * 1000; w = np.bincount(g, x - y, 4) / G * 1000; print('%-16s' % t + ' '.join('%+4.0f' % q for q in v) + ' | ' + ' '.join('%+4.0f' % q for q in w) + ' | %+5.1f' % (1000 * (x - y).mean()))
print('%-16s' % 'from degrees' + ' '.join('%4d' % b for b in B[:-1]) + ' |  gr   li   fl   po  |  all')
for n in sys.argv[2:]:
    d = toss(f'{O}/{n}.bip'); k, m = d.k.values, K[d.i]; line(n, hit(k) * 1., hit(m) * 1., d); line('   2B', (k == 2) * 1., (m == 2) * 1., d); line('   3B', (k == 3) * 1., (m == 3) * 1., d); line('   err', (k == 5) * 1., (m == 5) * 1., d)
    z = (k != 4) & (m != 4); print('   not homers: hits %.4f MLB %.4f' % (hit(k)[k != 4].mean(), hit(m)[m != 4].mean()))
