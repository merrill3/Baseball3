# A point of the swing moved by hand, scored by fitj's arithmetic on an arm's swings.   SCR=.. ARM=j4 SEEDS=.. python3 hand.py POINT.json OUT.json NUMBER=+x ..     (reach, scatter: in logs)
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); from fitj import *
L = json.load(open(sys.argv[1])); L = L if 'SWING.meet' in L else list(L.values())[-1]; p = read(L); tell(p, 'the point')
for a in sys.argv[3:]: k, v = a.split('='); p[k] += float(v)
tell(p, 'by hand'); A, B, w = state(p); print('whiffs by type less MLB', (w - MW).round(2), 'room each way', RW.round(2)); m0, m1 = model(q0)[0].mean(), model(p)[0].mean(); print('misses, all: %.3f -> %.3f points; with two strikes %.3f -> %.3f' % (100 * m0, 100 * m1, 100 * model(q0)[0][d['s'] == 2].mean(), 100 * model(p)[0][d['s'] == 2].mean())); json.dump(write(p, P0), open(sys.argv[2], 'w'), indent=1)
