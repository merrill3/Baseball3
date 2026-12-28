# 7b2f6c (574): four more words for a scratch copy made by copy66.sh and up.py.   python3 -I chopfix.py COPY/js/core/ball.js
#   spinTo: [la, most]    the topspin off the bat grows with launch only down to la degrees, and never past `most` rpm on balls launched under la
#   run: {in, first, third, back}   seconds a foot run past onRunFree costs, by the way he went (quarters, from straight home), in place of onRun, on throws to first only; third short second (first base as today)
#   home: share    up's number inside 13 ft of home alone (the plate's dirt)
#   high: { P: ft, C: ft }   how high the pitcher's or the catcher's glove takes a bouncing ball (fieldHeight for the rest)
#   keepOn: [most, share]   keep's numbers with a man on first and under two out
#   yield: s       the pitcher leaves a grounder to an infielder who has it no more than this many seconds after he would
#   early: { P: s, C: s }    his first step on a grounder, that much sooner
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("Q.spin[0] + Q.spin[1] * c.la + Q.spin[2] * (c.aa === undefined ? 4 + 0.3 * c.la : c.aa) + Q.spin[3] * c.ev))","Q.spin[0] + Q.spin[1] * (B.way && B.way.spinTo ? Math.max(B.way.spinTo[0], c.la) : c.la) + Q.spin[2] * (c.aa === undefined ? 4 + 0.3 * c.la : c.aa) + Q.spin[3] * c.ev, B.way && B.way.spinTo && c.la < B.way.spinTo[0] ? B.way.spinTo[1] : 1e9))")
r("    const ready0 = (b) => (b === 2","    const wr = wy.run && (fd.pos === '2B' || fd.pos === '3B' || fd.pos === 'SS') ? wy.run : null, rq = wr ? Math.atan2((Q0[0] - fd.at[0]) * -fd.at[1] + (Q0[1] - fd.at[1]) * fd.at[0], -(Q0[0] - fd.at[0]) * fd.at[0] - (Q0[1] - fd.at[1]) * fd.at[1]) / D2R : 0;\n    const byWay = wr ? ((Math.abs(rq) <= 45 ? wr.in : Math.abs(rq) >= 135 ? wr.back : rq < 0 ? wr.first : wr.third) - B.onRun) * Math.max(0, dist(fd.at, Q0) - B.onRunFree) : 0;\n    const ready0 = (b) => (b === 2")
r("up + fd.xfer + ran);","up + fd.xfer + ran + (b === 1 ? byWay : 0));")
r("j = keepAt(path, D[pos], j, W.keep);","j = keepAt(path, D[pos], j, W.keepOn && g.bases[0] && g.outs < 2 ? W.keepOn : W.keep);")
r("    return A ? Object.assign({}, fd, { react: fd.react + A[0]","    return A ? Object.assign({}, fd, { react: fd.react + A[0] - (W && W.early && W.early[fd.pos] || 0)")
r("      const fd = after(D[pos]);\n      let first = null;","      const fd = after(D[pos]), top = W.high && W.high[pos] || B.fieldHeight;\n      let first = null;")
r("        if (p[3] > B.fieldHeight) continue;\n        if (pos === 'C'","        if (p[3] > top) continue;\n        if (pos === 'C'")
r("    return Math.hypot(x, y) < 13 || m < 9","    if (B.way.home !== undefined && Math.hypot(x, y) < 13) return B.way.home;\n    return Math.hypot(x, y) < 13 || m < 9")
r("if (!best || q[0] < best.t) best = { fd: fd, t: q[0], p: [q[1], q[2]], k: j, dive: false };","const lag = pos === 'P' && W.yield || 0; if (!best || q[0] + lag < best.t + (best.fd.pos === 'P' && W.yield || 0)) best = { fd: fd, t: q[0], p: [q[1], q[2]], k: j, dive: false };")
open(p,'w').write(s)
