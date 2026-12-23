# Gate 1 for the shared judge: the share of pitches off MLB's table on the POOLED pitches of each set of seasons (a mean of seasons would add each season's own noise).
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from target import *
q = json.load(sys.stdin); W = np.array(q['sets'], float); r = {}
for arm in ('build', 'head'):
    C = [json.load(open(f"{q['dir']}/{q[arm]}-{s}.json"))['choice'] for s in q['seeds']]; O, E = (np.array([c[k] for c in C]).reshape(len(C), -1) for k in ('Os', 'Es'))
    r[arm] = [round(float(x), 4) for x in move((W @ O).reshape(-1, 8, 24), (W @ E).reshape(-1, 8, 24))]
print(json.dumps({'1 table': r}))
