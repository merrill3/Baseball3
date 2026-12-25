# Balls in play by launch alone: grounders under 10 degrees, liners to 25, flies to 50, pop-ups 50 and up. Shares and hits per ball in play (homers are hits), the league and each type, beside MLB 2024 to 2026 (bunts out).
# The error in brackets: ours between seasons, MLB's binomial.   SCR= python3 classes.py today:116,117 k4:116,117
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); A = sys.argv[1:]; sys.argv = sys.argv[:1]; exec(open(H + '/priceus.py').read()); T8 = 'FF SI FC SL ST CU CH FS'.split(); C = 'grounders liners flies pop-ups'.split()
m = pd.read_pickle(os.environ['SCR'] + '/tab.pkl'); m = m[(m.bunt != 1) & m.description.eq('hit_into_play')]; l = pd.to_numeric(m.la, errors='coerce').astype(float).values; g = ~np.isnan(l); h = m.events.astype(str).isin(['single', 'double', 'triple', 'home_run']).values
mt = m.pitch_type.map({k: i for i, k in enumerate(T8)}).fillna(9).astype(int).values[g]; cl = lambda x: np.digitize(x, [10, 25, 50]); mc, mh = cl(l[g]), h[g]
def tab(c, h): n = np.bincount(c, minlength=4); return np.r_[100 * n / n.sum(), 1000 * np.bincount(c, h, minlength=4) / n], n
D = {}
for q in A:
    a, s = q.split(':'); D[a] = []
    for x in s.split(','): r = np.fromfile(f'{P}/{a}-{x}.rec', RT); r = r[(r['f'] & 4) > 0]; k = r['evt'].astype(int); D[a].append((r['t'].astype(int), cl(r['la'].astype(float)), (k >= 4) & (k <= 7)))
print('%-14s' % '' + ''.join('%14s' % x for x in C) + ' |' + ''.join('%14s' % x for x in C) + '\n%-14s%34s%60s' % ('', 'share of balls in play, %', 'hits in 1,000 balls'))
for i, T in enumerate(['all'] + T8):
    z = mt < 99 if i == 0 else mt == i - 1; v, n = tab(mc[z], mh[z]); p, w = v[:4] / 100, v[4:] / 1000; e = np.r_[100 * (p * (1 - p) / n.sum()) ** .5, 1000 * (w * (1 - w) / n) ** .5]
    show = lambda k, v, e: print('%-3s %-10s' % (T, k) + ''.join('%8.1f (%3.1f)' % x for x in zip(v[:4], e[:4])) + ' |' + ''.join('%8.0f (%3.0f)' % x for x in zip(v[4:], e[4:]))); show('MLB', v, e)
    for a in D: q = np.array([tab(c[t < 99 if i == 0 else t == i - 1], h[t < 99 if i == 0 else t == i - 1])[0] for t, c, h in D[a]]); show(a, q.mean(0), q.std(0, ddof=1) / len(q) ** .5)
