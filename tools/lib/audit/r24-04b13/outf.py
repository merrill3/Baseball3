# Flies and liners by launch and speed, and all by kind: hits in 1,000 of the same balls through several fields.   SCR=.. python3 outf.py mlb|own NAME=TOSS ..
from lib13 import *; import glob; own = sys.argv[1] == 'own'; A = [(q.split('=')[0], pd.concat([toss(f) for f in sorted(glob.glob(q.split('=')[1]))])) for q in sys.argv[2:]]; M = mlb('mlb')
A = [('MLB', M)] + A; print('%-22s %7s ' % ('', 'n MLB') + ' '.join('%7s' % n for n, _ in A))
def line(t, f, ks=(1, 2, 3, 4)): print('%-22s %7d ' % (t, f(M).sum()) + ' '.join('%7.0f' % (1000 * np.isin(d.k.values[f(d)], ks).mean()) for _, d in A))
for a, b in ((10, 25), (25, 35), (35, 50.0001)):
    for u, v in ((0, 75), (75, 85), (85, 90), (90, 95), (95, 100), (100, 105), (105, 125)): line('%d-%d deg, %d-%d mph' % (a, b, u, v), lambda d: ((d.la >= a) & (d.la < b) & (d.ev >= u) & (d.ev < v)).values)
for n, a, b in (('grounders', -91, 10), ('liners', 10, 25), ('flies', 25, 50.0001), ('pop-ups', 50.0001, 91)): line(n, lambda d: ((d.la >= a) & (d.la < b)).values)
line('flies 75-90', lambda d: ((d.la >= 25) & (d.la <= 50) & (d.ev >= 75) & (d.ev < 90)).values)
for n, k in (('doubles', 2), ('triples', 3), ('homers', 4)): print('%-30s ' % (n + ' in 1,000 balls') + ' '.join('%7.1f' % (1000 * (d.k == k).mean()) for _, d in A))
print('%-30s ' % 'BABIP' + ' '.join('%7.4f' % (np.isin(d.k, (1, 2, 3)).sum() / (d.k != 4).sum()) for _, d in A))
