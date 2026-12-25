# The ball levers of packet 2 in a salted copy made by ../copy.sh (never in js/ here).   python3 ballever.py COPY        Off until set, and a copy with them unset plays as before.
#   SWING.offCore { share, ref }: launch angle reads the offset counted in shares of the fair core, by this share (0: inches, as today; 1: all of it), ref the core inches are measured against
#   SWING.early { bar, time, from }: a swing that is early (the ball met out front) loses exit speed along the bat only by `bar` of its timing and by `time` of the timing loss, up to `from` ms early; past `from` the rest counts in full
#   SWING.rollOver { from, per, most }: a bat over a ball met more than `from` inches in front rolls over it: a loss of `per` for each inch past it and each inch the bat is over the middle, at most `most`
import sys
p = sys.argv[1] + '/js/core/pitch.js'; j = open(p).read()
def ed(a, b, n=1):
    global j; assert j.count(a) == n, (j.count(a), a); j = j.replace(a, b)
ed('const offLA = offQ / Math.pow(e.cost, S.costLA || 0),', 'const offLA = offQ / Math.pow(e.cost, S.costLA || 0) * (S.offCore ? Math.pow(S.offCore.ref / fair, S.offCore.share) : 1),')
ed('uLA = offLA / fair;', 'uLA = offQ / Math.pow(e.cost, S.costLA || 0) / fair;')
ed('      const barErr = B.perFt * inside + B.perMs * tm + nBar;', '      const E = S.early, tB = E && tm < 0 ? -(E.bar * Math.min(-tm, E.from) + Math.max(0, -tm - E.from)) : tm, vT = E && tm < 0 ? (E.time * Math.min(-tm, E.from) + Math.max(0, -tm - E.from)) / S.missMs : v, RO = S.rollOver;\n      const roll = RO && depth !== null ? 1 - Math.min(RO.most, RO.per * Math.max(0, depth - RO.from) * Math.max(0, offQ)) : 1;\n      const barErr = B.perFt * inside + B.perMs * tB + nBar;')
ed('1 - sq * S.timeLoss * v * v * (v > 0 ? 1 + S.lateLoss : 1)', '(1 - sq * S.timeLoss * vT * vT * (v > 0 ? 1 + S.lateLoss : 1)) * roll', 2)
open(p, 'w').write(j); t = sys.argv[1] + '/js/core/tune.js'; s = open(t).read(); a = '    depthBat: null, offInches: null,'; assert s.count(a) == 1; open(t, 'w').write(s.replace(a, a + ' offCore: null, early: null, rollOver: null,'))
