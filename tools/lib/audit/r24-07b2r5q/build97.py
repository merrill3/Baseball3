# 7b2r5q: hits.jump, hits.quick, hits.tight for the runner on first, on the merged js/. Absent: as it was.   python3 -I build97.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("      if (twoOut) return { t: rn.run.read, s: rn.s0, v: rn.v0 };","      if (twoOut) return { t: Math.max(0, rn.run.read - (H && rn.from === 1 ? H.quick || 0 : 0)), s: rn.s0, v: rn.v0 };")
put("return { t: rn.run.read * B.airRead + (H && rn.from === 2 ? H.wait : 0), s: rn.s0, v: 0 };","return { t: Math.max(0, rn.run.read * B.airRead + (H && rn.from === 2 ? H.wait : 0) - (H && rn.from === 1 ? H.jump || 0 : 0)), s: rn.s0, v: 0 };")
put("    const askOf = (rn, nb) => clockAsk(nb, g.outs, CK.sure) + (g.outs > 1 ? 0 : nb","    const askOf = (rn, nb) => clockAsk(nb, g.outs, CK.sure) + (g.outs > 1 ? (nb === 3 && rn.from === 1 ? H.tight || 0 : 0) : nb")
open(p,'w').write(s)
