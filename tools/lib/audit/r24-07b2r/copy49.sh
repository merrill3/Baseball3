#!/bin/sh
# 7b2r (549): rec48's copy of the engine, with three places in ball.js that hand their numbers out (B3.hook49, tagTimes).   copy49.sh COPY
set -e; cd "$(dirname "$0")"; sh ../r24-07b2f2-turn/rec48.sh $1; mkdir -p $1/tools/lib/audit/r24-07b2r $1/tools/lib/audit/r24arch; cp rec49.js $1/tools/lib/audit/r24-07b2r/; cp ../r24arch/tweak.js $1/tools/lib/audit/r24arch/
python3 -I - $1/js/core/ball.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("        if (est > dareFor(nb, g.outs)) to = nb; else break;","        if (B3.hook49 && OUTF[fd.pos]) { const q = tBall(nb, false, rn.from); B3.hook49({ kind: 0, from: rn.from, nb: nb, est: est, dare: dareFor(nb, g.outs), true: q + B.tag - at(nb), atnb: at(nb), atprev: at(nb - 1), t0: st.t, s0: st.s, v0: st.v, speed: rn.run.speed, sk: st.k, airm: airMargin, ball: q, tp: tp, ready: readyFor(nb, rn.from), p: pp, at: fd.at, pos: fd.pos, arm: fd.arm, armSeen: fd.armSeen }); }\n        if (est > dareFor(nb, g.outs)) to = nb; else break;")
put("      const st = start(rn);","      const st = start(rn); st.k = rn.going ? 0 : twoOut ? 1 : inAir ? (st.t < landT ? 2 : 3) : rn.from === 2 && !forced[1] && dir < B.frontSp ? 4 : 5;")
put("      const ahead = plan[i + 1];","      const ahead = plan[i + 1]; if (B3.hook49) { const q = ballAt(i + 2, false); B3.hook49({ kind: 2, from: i + 1, nb: i + 2, est: est, dare: B.dare, true: q + B.tag - runT(rn, i + 2), atnb: runT(rn, i + 2), atprev: NaN, t0: tGo(rn), s0: rn.s0, v0: rn.v0, speed: rn.run.speed, sk: 5, airm: NaN, ball: q, tp: T0, ready: ready(i + 2), p: P0, at: fd.at, pos: fd.pos, arm: fd.arm, armSeen: fd.armSeen }); }")
put("    tagupOdds: tagupOdds,","    tagupOdds: tagupOdds, tagTimes: tagTimes, defense: defense, offense: offense, firstToBall: firstToBall, runDist: runDist, bestCatch: bestCatch, spread: spread, hit: hit, Script: Script, arrive: arrive,")
open(p,'w').write(s)
P
