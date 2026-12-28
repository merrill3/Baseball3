# 7b2f6c (574): four more words for a scratch copy made by copy66.sh and up.py.   python3 -I chopfix.py COPY/js/core/ball.js
#   spinTo: [la, most]    the topspin off the bat grows with launch only down to la degrees, and never past `most` rpm on balls launched under la
#   run: {in, first, third, back}   seconds a foot run past onRunFree costs, by the way he went (quarters, from straight home), in place of onRun; third short second (first base as today)
#   home: share    up's number inside 13 ft of home alone (the plate's dirt)
#   high: { P: ft, C: ft }   how high the pitcher's or the catcher's glove takes a bouncing ball (fieldHeight for the rest)
#   early: { P: s, C: s }    his first step on a grounder, that much sooner
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("Q.spin[0] + Q.spin[1] * c.la + Q.spin[2] * (c.aa === undefined ? 4 + 0.3 * c.la : c.aa) + Q.spin[3] * c.ev))","Q.spin[0] + Q.spin[1] * (B.way && B.way.spinTo ? Math.max(B.way.spinTo[0], c.la) : c.la) + Q.spin[2] * (c.aa === undefined ? 4 + 0.3 * c.la : c.aa) + Q.spin[3] * c.ev, B.way && B.way.spinTo && c.la < B.way.spinTo[0] ? B.way.spinTo[1] : 1e9))")
r("    const ran = B.onRun * Math.min(","    const wr = B.way && B.way.run && (fd.pos === '2B' || fd.pos === '3B' || fd.pos === 'SS') ? B.way.run : null, rq = wr ? Math.atan2((Q0[0] - fd.at[0]) * -fd.at[1] + (Q0[1] - fd.at[1]) * fd.at[0], -(Q0[0] - fd.at[0]) * fd.at[0] - (Q0[1] - fd.at[1]) * fd.at[1]) / D2R : 0;\n    const ran = (wr ? (Math.abs(rq) <= 45 ? wr.in : Math.abs(rq) >= 135 ? wr.back : rq < 0 ? wr.first : wr.third) : B.onRun) * Math.min(")
r("    return A ? Object.assign({}, fd, { react: fd.react + A[0]","    return A ? Object.assign({}, fd, { react: fd.react + A[0] - (W && W.early && W.early[fd.pos] || 0)")
r("      const fd = after(D[pos]);\n      let first = null;","      const fd = after(D[pos]), top = W.high && W.high[pos] || B.fieldHeight;\n      let first = null;")
r("        if (p[3] > B.fieldHeight) continue;\n        if (pos === 'C'","        if (p[3] > top) continue;\n        if (pos === 'C'")
r("    return Math.hypot(x, y) < 13 || m < 9","    if (B.way.home !== undefined && Math.hypot(x, y) < 13) return B.way.home;\n    return Math.hypot(x, y) < 13 || m < 9")
open(p,'w').write(s)
