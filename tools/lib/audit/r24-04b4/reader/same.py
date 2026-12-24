# The replays against the stored seasons, every number but `rule`; and the gates' sums rebuilt by the step's own sum.py arithmetic.   python3 same.py PIT_DIR ARM-SEED ...
import sys, json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); from lib import *; import sum as S4
def flat(o, p=''):
    if isinstance(o, dict): return {k2: v2 for k, v in o.items() if not (p == '' and k == 'rule') for k2, v2 in flat(v, p + '/' + k).items()}
    if isinstance(o, list): return {k2: v2 for i, v in enumerate(o) for k2, v2 in flat(v, p + '/' + str(i)).items()}
    return {p: o}
for n in sys.argv[2:]:
    a, b = flat(json.load(open(f'{sys.argv[1]}/{n}.json'))), flat(json.load(open(f'{H}/../out/seasons/{n}.json'))); bad = [k for k in a.keys() | b.keys() if a.get(k, 'x') != b.get(k, 'x')]
    c = json.load(open(f'{H}/../out/seasons/{n}.corner.json')); s = S4.sums(pit([f'{sys.argv[1]}/{n}.pit'])); print(n, len(a), 'values,', len(bad), 'differ', bad[:3], '| gate sums', 'the same' if all(c[g] == s[g] for g in s) else 'DIFFER')
