# Scratch copies with MLB's round corners (radius.py): the umpire's zone, and the zone the hitter's eye works with.   python3 radcopy.py COPY OUT_COPY RADIUS_UMPIRE RADIUS_HITTER(0: as today) [UMPIRE_EDGE, feet]
import sys, shutil
C, O, u, h = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); e = float(sys.argv[5]) if len(sys.argv) > 5 else 0.; shutil.copytree(C, O); p = O + '/js/core/pitch.js'; j = open(p).read()
f = '''  function radEdge(x, z, r) { const Z = B3.data.ZONE, a = Math.abs(x) - Z.halfWidth, b = Math.max(Z.bottom - z, z - Z.top); return r > 0 && a > -r && b > -r ? Math.hypot(a + r, b + r) - r : Math.max(a, b); }\n'''
for a, b in (('  function look(g, pitch) {', f + '  function look(g, pitch) {'), ('edge: B3.data.zoneEdge(x, z) + lay', f'edge: radEdge(x, z, {h}) + lay'), ('const d = B3.data.zoneEdge(pitch.x, pitch.z) - frame', f'const d = radEdge(pitch.x, pitch.z, {u}) - {e} - frame')):
    assert j.count(a) == 1, a; j = j.replace(a, b)
open(p, 'w').write(j)
