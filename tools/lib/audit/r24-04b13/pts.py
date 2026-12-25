# Settings of the field by name for levers.sh.   python3 pts.py < lines of NAME {numbers of fitf.py's point}
from fitf import *
for l in sys.stdin:
    n, j = l.split(None, 1); q = json.loads(j); x = q.pop('x', {}); print(n, json.dumps(lev(P0 | q) | x).replace(' ', ''))
