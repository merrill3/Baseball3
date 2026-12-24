# The lever in a salted copy (never in js/ here).   python3 lever.py COPY        Off until its levers are set, so a copy with it plays as before.
#   SWING.depthBat { per, usual: { FF .. FS }, back, front }: a bat is `per` faster for each inch farther out front than that type is usually met, from `back` inches behind it to `front` before it; with SWING.depthLoss null there is no other loss by depth
#   SWING.offInches { share, ref }: the loss off centre counted in inches (ref: the core that inches are measured against), by this share; 0: in shares of the type's fair core, as today
import sys
p = sys.argv[1] + '/js/core/pitch.js'; j = open(p).read()
def ed(a, b):
    global j; assert j.count(a) == 1, (j.count(a), a); j = j.replace(a, b)
ed('    const dLoss = depth === null || !DL ? 1 :', '    const DB = S.depthBat, OI = S.offInches;\n    const dBat = depth === null || !DB ? 1 : 1 + DB.per * clamp(depth - DB.usual[pitch.type], -DB.back, DB.front);\n    const dLoss = dBat * (depth === null || !DL ? 1 :'); ed(': knots(DL.at, DL.mul, depth);', ': knots(DL.at, DL.mul, depth));')
ed('Math.pow(Math.abs(u), S.offPow)', 'Math.pow(Math.abs(S.offInches ? u * Math.pow(fair / S.offInches.ref, S.offInches.share) : u), S.offPow)')
j = j.replace(', OI = S.offInches;', ';'); open(p, 'w').write(j); t = sys.argv[1] + '/js/core/tune.js'; s = open(t).read(); a = '    depthDeep: 1.04,'; assert s.count(a) == 1; open(t, 'w').write(s.replace(a, a + '\n    depthBat: null, offInches: null,'))
