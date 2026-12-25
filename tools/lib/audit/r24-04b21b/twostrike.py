# Two-strike pitches: fouls of contact and misses against MLB's hitters at the same places, counts and types, by strikes; and how two-strike pitches end, ours and MLB's, in all places as they come.   SCR=.. python3 twostrike.py ARM SEED,SEED
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from libn import *; os.environ.setdefault('PIT', os.environ['SCR'] + '/pit'); import lib9
a, S = sys.argv[1], [int(x) for x in sys.argv[2].split(',')]; d = lib9.eng(os.environ['PIT'], a, S); W0, W1 = lib9.want9(d); s = d['s']; con = ~d['wh']; print(a, 'swings', len(s)); z = d['e'] <= 0
for k in (0, 1, 2):
    print('strikes', k, ' '.join('%s: misses %+.2f fouls of contact %+.2f (%.1f %%) ;' % (n, 100 * (d['wh'][m] - W0[m]).mean(), 100 * (d['foul'][m & con] - W1[m & con]).mean(), 100 * d['foul'][m & con].mean()) for n, m in (('all', s == k), ('in', (s == k) & z), ('off', (s == k) & ~z))))
