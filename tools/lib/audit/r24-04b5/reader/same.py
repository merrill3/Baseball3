# Do my replays give the trial's saved seasons?   python3 same.py SEASONS_DIR
import json, sys, os
O = os.path.dirname(os.path.abspath(__file__)) + '/../out/seasons'; SKIP = {'made', 'seconds', 'rule', 'stamp', 'root', 'levers'}
def flat(x, p=''):
    if isinstance(x, dict): return {k: v for a, b in x.items() if a not in SKIP for k, v in flat(b, f'{p}/{a}').items()}
    if isinstance(x, list): return {k: v for a, b in enumerate(x) for k, v in flat(b, f'{p}/{a}').items()}
    return {p: x}
for a, b in (('today', 'jhead'), ('point', 'jbuild')):
    for s in (257, 258):
        for e in ('json', 'cells.json'):
            x, y = (flat(json.load(open(f))) for f in (f'{sys.argv[1]}/{a}-{s}.{e}', f'{O}/{b}-{s}.{e}')); d = [k for k in x.keys() | y.keys() if x.get(k) != y.get(k)]; print(b, s, e, len(y), 'values,', len(d), 'differ', d[:6])
