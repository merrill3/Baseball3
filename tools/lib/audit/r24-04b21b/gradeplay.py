# A better pitch of a type, on the same swings of loose games where that type is really thrown: misses and mean exit speed, one spread of grade up less down, over 2.   python3 gradeplay.py TAG ..
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from libn import *; from lib21 import *
for a in sys.argv[1:]:
    d = ours(a); u, n = d['sets']['up'], d['sets']['dn']; t = d['t']; print('%-5s misses' % a, ' '.join('%s %+.2f' % (T[i], 50 * ((u['res'] == 0) * 1. - (n['res'] == 0))[t == i].mean()) for i in range(8)), '  exit speed', ' '.join('%+.2f' % (.5 * (np.nanmean(u['ev'][(t == i) & (u['res'] == 2)]) - np.nanmean(n['ev'][(t == i) & (n['res'] == 2)]))) for i in range(8)))
