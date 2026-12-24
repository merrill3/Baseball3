# The two strikeout lines unrounded, straight from the rule's own reader.   python3 exact.py HEAD BUILD SEEDS[,SEEDS] [HEAD2 ..: a second head for the second range]     from the repo's root
import json, sys, subprocess
from collections import OrderedDict
def ex(h, b, r):
    lo, hi = map(int, r.split('-')); S = list(range(lo, hi + 1)); q = dict(dir='tools/lib/audit/r24-04b9/out/seasons', head=h, build=b, seeds=S, sets=[[1] * len(S)])
    o = json.loads(subprocess.run(['python3', 'tools/lib/audit/r24-04b9/reader9.py'], input=json.dumps(q), text=True, capture_output=True, check=True).stdout); return {k: (o[k]['build'][0], o[k]['head'][0]) for k in ('k together', 'k looking')}
if __name__ == '__main__':
    h, b, r = sys.argv[1:4]; o = ex(h, b, r); [print(f'{b} {r} {k}: %.4f, today %.4f, difference %+.4f' % (*v, v[0] - v[1])) for k, v in o.items()]
