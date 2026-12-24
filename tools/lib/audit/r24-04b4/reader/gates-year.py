# The eight gates with another year's umpires and hitters as MLB (surface1.py's file).   python3 gates-year.py PIT_DIR SURFACE.json ARM:SEEDS ...
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); import sum as S4; from lib import *
J = json.load(open(sys.argv[2])); S4.C.p = np.array([np.nan if x is None else x for x in J['calls']]); S4.S.A, S4.S.B = np.array(J['level']), np.array(J['place']); print('MLB', J['seasons'], ':', ' '.join(f'{g[0]:>6s}' for g in GATES))
for a in sys.argv[3:]:
    n, s = a.split(':'); o = [S4.sums(pit([f'{sys.argv[1]}/{n}-{x}.pit'])) for x in s.split(',')]; print(f'{n:8s}', ' '.join('%+6.2f' % (100 * (lambda q: (q[1] - q[2]) / q[0])(np.sum([j[g[0]] for j in o], 0))) for g in GATES))
