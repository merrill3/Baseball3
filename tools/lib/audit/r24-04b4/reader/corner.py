# The step's own gate sums (sum.py) for the reader's seasons, written beside them.   python3 corner.py FILE.pit ...
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); import sum as S4; from lib import *
for p in sys.argv[1:]:
    d = pit([p]); o = S4.sums(d); G = regions(d); wh = (np.fromfile(p, DT)['f'] & 2) > 0; o['whiffs'] = {r: [int((G[r] & d['sw']).sum()), int((G[r] & wh).sum())] for r in ('off2','off1','inc')}; o['pitches'] = len(d['a']); json.dump(o, open(p[:-4] + '.corner.json', 'w'))
