# A salted copy as a probe: every swing that meets the ball leaves each part of its exit speed (B3.s12, 24 float32 a swing, blank for a miss). After 4b9's probe9.py. No random number is drawn: the season is the same.   python3 probe12.py COPY
#   offQ in, fair core in (the loss is counted in its shares), bat, top, along, sq (Barrel and familiarity x soft), inside ft, bar's noise in, timing ms, depth in, factors kept: off centre, bar, time, place, depth; noise mph, exit speed (unrounded), feet off the zone, Barrel's part, swing path, foul 1, launch from the offset, off (raw), core
import sys
p = sys.argv[1] + '/js/core/pitch.js'; j = open(p).read()
def ed(a, b):
    global j; assert j.count(a) == 1, (j.count(a), a); j = j.replace(a, b)
ed('      return top * (1 - lossOff) *', "      B3.d12 = [offQ, fair, bat, top, along, sq, inside, nBar, tm, depth === null ? NaN : depth, 1 - lossOff, 1 - lossBar, 1 - sq * S.timeLoss * v * v * (v > 0 ? 1 + S.lateLoss : 1), 1 - S.locLoss * away, dLoss, nEv, 0, outside, w.b.bat.square, w.b.bat.swingPath || 0, foul ? 1 : 0, 0, off, core];\n      B3.d12[16] = top * B3.d12[10] * B3.d12[11] * B3.d12[12] * B3.d12[13] * B3.d12[14] + nEv;\n      return top * (1 - lossOff) *")
ed("    const lift = -w.b.bat.launchK * offLA", "    B3.d12[21] = -w.b.bat.launchK * offLA * (1 + (offLA < 0 && S.launchCurveUnder !== undefined ? S.launchCurveUnder : S.launchCurve) * offLA * offLA);\n    const lift = -w.b.bat.launchK * offLA")
ed('B3.c9 = null; const o = resolve9(g, pitch, swing), c = B3.c9;', 'B3.c9 = null; B3.d12 = null; const o = resolve9(g, pitch, swing), c = B3.c9;\n    if (c) { const A = B3.s12 = B3.s12 || []; const e = B3.d12 || BLANK12; for (let i = 0; i < 24; i++) A.push(e[i]); }')
ed("  const MPH = 5280 / 3600;", "  const BLANK12 = new Array(24).fill(NaN);\n  const MPH = 5280 / 3600;")
open(p, 'w').write(j)
