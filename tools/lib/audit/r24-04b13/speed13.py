# Exit speed's spread by launch, ours beside MLB's, and what a ball's hits would be at MLB's rates.   SCR=.. python3 speed13.py BALLS.pkl
from lib13 import *; M = mlb('mlball'); B = pd.read_pickle(S + '/' + sys.argv[1]); Q = (5, 10, 25, 50, 75, 90, 95); print('launch     ' + ' '.join('%5d%%' % q for q in Q) + '    sd  share')
for a, b in zip(LB, LB[1:]):
    for n, d in (('MLB', M), ('ours', B)): z = d.ev[(d.la >= a) & (d.la < b)]; print('%-10s' % ('%d to %d' % (a, b) if n == 'MLB' else '   ours') + ' '.join('%6.1f' % x for x in np.percentile(z, Q)) + ' %5.1f %6.2f' % (z.std(), 100 * len(z) / len(d)))
