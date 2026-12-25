# Where doubles land: a team-game's doubles by kind of ball and by third of the field (pulled 30 degrees or more, the middle, the other line), MLB's own, ours, ours with MLB's directions.   SCR=.. python3 dbl13.py OWN_TOSS MLBDIR_TOSS
from lib13 import *; A = [('MLB', mlb('mlb')), ('ours', toss(sys.argv[1])), ("MLB's directions", toss(sys.argv[2]))]; N = 25.85; print('%-10s %-18s doubles: pull line, middle, other line | %% of these balls there | doubles in 1,000 of them' % ('', ''))
for t, a, b in (('all', -91, 91), ('grounders', -91, 10), ('liners', 10, 25), ('flies', 25, 50.0001)):
    for n, d in A:
        g = d[(d.la >= a) & (d.la < b)]; q = np.where(g.L > 0, g.sp, -g.sp); D = (g.k == 2).values; Z = (q >= 30, abs(q) < 30, q <= -30); print('%-10s %-18s ' % (t, n) + ' '.join('%6.3f' % (N * (D & z).sum() / len(d)) for z in Z) + '   | ' + ' '.join('%5.1f' % (100 * z.mean()) for z in Z) + '   | ' + ' '.join('%4.0f' % (1000 * D[z].mean()) for z in Z))
