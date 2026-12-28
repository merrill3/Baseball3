# 7b2r5p: hits.jump, hits.tight on the merged js/. Absent: as it was.   python3 -I build96.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("return { t: rn.run.read * B.airRead + (H && rn.from === 2 ? H.wait : 0), s: rn.s0, v: 0 };","return { t: Math.max(0, rn.run.read * B.airRead + (H && rn.from === 2 ? H.wait : 0) - (H && rn.from === 1 ? H.jump || 0 : 0)), s: rn.s0, v: 0 };")
put("    const askOf = (rn, nb) => clockAsk(nb, g.outs, CK.sure) + ","    // From first to third he asks more, but not on a ball in the air under two out.\n    const askOf = (rn, nb) => (H.tight && nb === 3 && rn.from === 1 && !(inAir && g.outs < 2) ? H.tight : 0) + clockAsk(nb, g.outs, CK.sure) + ")
open(p,'w').write(s)
