# Question 1: replays against the stored seasons, every number but `rule` (and the clock).   python3 same.py REPLAY_DIR ARM-SEED ...
import sys, json, os
H = os.path.dirname(os.path.abspath(__file__)) + '/../out/seasons/'
def flat(x, p=''):
    if isinstance(x, dict): return {k2: v2 for k, v in x.items() for k2, v2 in flat(v, p + '/' + k).items()}
    if isinstance(x, list): return {k2: v2 for i, v in enumerate(x) for k2, v2 in flat(v, f'{p}/{i}').items()}
    return {p: x}
for a in sys.argv[2:]:
    for e in ('.json', '.cells.json'):
        A, B = (flat(json.load(open(d + '/' + a + e))) for d in (sys.argv[1], H)); K = set(A) | set(B); bad = [k for k in K if k not in ('/rule', '/seconds', '/levers') and A.get(k, 'none') != B.get(k, 'none')]
        lev = [json.loads(q.get('/levers') or '{}') for q in (A, B)]; print(a + e, len(K), 'values,', len(bad), 'differ', bad[:4], '' if e != '.json' else 'levers the same' if lev[0] == lev[1] else 'LEVERS DIFFER')
