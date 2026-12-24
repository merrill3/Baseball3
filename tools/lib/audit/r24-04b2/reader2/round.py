# Question 5(c): scratch copies where a pitch off two edges is as far off as it really is (the straight-line distance), for the hitter's eye and the umpire;
# and where breaking balls and cutters are aimed at a corner as often as MLB's land there.   python3 round.py COPY OUT_COPY POINT.json CORNER.json
import sys, json, shutil
C, O, A, B = sys.argv[1:5]; shutil.copytree(C, O); p = O + '/js/core/pitch.js'; j = open(p).read()
f = '''  function roundEdge(x, z) { const Z = B3.data.ZONE, a = Math.abs(x) - Z.halfWidth, b = Math.max(Z.bottom - z, z - Z.top); return a > 0 && b > 0 ? Math.hypot(a, b) : Math.max(a, b); }\n'''
for a, b in (('  function look(g, pitch) {', f + '  function look(g, pitch) {'), ('edge: B3.data.zoneEdge(x, z) + lay', 'edge: roundEdge(x, z) + lay'), ('const d = B3.data.zoneEdge(pitch.x, pitch.z) - frame', 'const d = roundEdge(pitch.x, pitch.z) - frame')):
    assert j.count(a) == 1, a; j = j.replace(a, b)
open(p, 'w').write(j); p = O + '/js/core/manager.js'; j = open(p).read(); a = 'if (r.chance(W.across))'; assert j.count(a) == 1
open(p, 'w').write(j.replace(a, "const cn = P.spots.corner && P.spots.corner[type]; if (cn && r.chance(cn[d.strikes === 2 ? 1 : 0])) return { type: type, x: s * (Z.halfWidth + 0.8 * o), z: low ? Z.bottom - 0.8 * o : Z.top + 0.8 * o };\n        " + a))
L = json.load(open(A)); L['CPU.pitch.spots']['corner'] = {'SL': [.2, .33], 'ST': [.2, .35], 'CU': [.16, .28], 'FC': [.07, .15]}; json.dump(L, open(B, 'w'))
