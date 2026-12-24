# MLB's rates by place (2024-25), stored so the reader needs no raw pitches: called strikes by place; swings by count, type group and place (lib.py).   python3 -I surface1.py MLB_PACK.npz OUT.json YEARS
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..'); from lib import *
d = mlb(sys.argv[1], tuple(int(v) for v in sys.argv[3].split(','))); C, S = Calls(d), Swings(d); r = lambda v: [None if np.isnan(x) else round(float(x), 4) for x in v]
json.dump(dict(seasons=sys.argv[3], pitches=len(d['a']), calls=r(C.p), level=r(S.A), place=r(S.B)), open(sys.argv[2], 'w')); G = regions(d)
for g, rg, k in GATES: f = G[rg] & (d['take'] if k == 'cs' else True); p = (C if k == 'cs' else S).at(d)[f]; print(g, WORDS[g], f"{100 * d[k][f].mean():.2f}, the surface {100 * p.mean():.2f}")
