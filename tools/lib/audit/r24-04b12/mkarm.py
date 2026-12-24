# An arm's levers: a base file (or none), the fitted launch numbers (la-*.json) and the lever.   mkarm.py BASE.json|none LA.json PER INCH COLLISION OUT.json
import json, sys
b, la, per, inch, col, out = sys.argv[1:]; L = json.load(open(b)) if b != 'none' else {}; q = json.load(open(la)); T = 'FF SI FC SL ST CU CH FS'.split(); L0 = dict(zip(T, [6, -6, 1, 0, 0, -1, -4, -8]))
for i, t in enumerate(T): L[f'TYPE.{t}.lift'] = round(L.get(f'TYPE.{t}.lift', L0[t]) + q['q'][8 + i], 2)
L['SWING.heightLA'] = round(q['q'][7], 2); L['SWING.depthLA'] = dict(at=q['at'], deg=[round(x, 2) for x in q['q'][:7]]); L['SWING.depthLoss'] = None; L['SWING.collision'] = float(col)
L['SWING.depthBat'] = dict(per=float(per), usual=dict(zip(T, [26.7, 26.9, 30.5, 32.2, 33.6, 33.5, 32.2, 32.9])), back=14, front=8)
if float(inch): L['SWING.offInches'] = dict(share=float(inch), ref=1.65)
json.dump(L, open(out, 'w'), indent=1)
