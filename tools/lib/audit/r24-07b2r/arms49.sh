#!/bin/sh
# 7b2r (549), Part 3: a scratch copy where each cause can be moved on its own (BALL.r49; nothing in the repository's js/ changes), to tell sizes.   arms49.sh COPY
#   r49: { lead1, lead2 feet off the bag at contact; turn: seconds a RUNNER loses at a base he rounds (the batter keeps BALL.turn); hold2: seconds more before a runner on second goes with fewer than two out; ask3 [by outs], ask4 [by outs] seconds asked on a hit; tag4, tag3: seconds the throw home, to third on a tag-up is slower than ours; need3, need4 seconds asked there; pop: launch up to which an outfielder's catch can be tagged on; full: with two out and a full count the forced runners go with the pitch }
set -e; cd "$(dirname "$0")"; sh copy49.sh $1; python3 -I - $1/js/core <<'P'
import sys; D=sys.argv[1]
def ed(f,L):
    p=D+'/'+f; s=open(p).read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
ed('tune.js',[("    pickTurn: null,","    pickTurn: null,\n    r49: null, // lead1 lead2 turn hold2 ask3 ask4 tag4 tag3 need3 need4 pop full")])
ed('ball.js',[("      let s0 = lead + B.shuffle[i], v0 = B.shuffleV;","      const X = B.r49 || {}, L49 = [X.lead1, X.lead2, undefined][i]; let s0 = lead + (L49 === undefined ? B.shuffle[i] : L49 - B.lead[i]), v0 = B.shuffleV;"),
 ("Math.max(0, b - rn.from - 1) * B.turn;","Math.max(0, b - rn.from - 1) * (rn.from > 0 && B.r49 && B.r49.turn !== undefined ? B.r49.turn : B.turn);"),
 ("    const B = T().BALL, be = B.breakEven && B.breakEven[b];","    const B = T().BALL, be = B.breakEven && B.breakEven[b], A49 = B.r49 && B.r49['ask' + b]; if (A49) return A49[Math.min(2, outs)];"),
 ("      const st = start(rn);","      const st = start(rn); if (B.r49 && B.r49.hold2 && !twoOut && !rn.going && rn.from === 2 && !(!inAir && dir < B.frontSp && !forced[1])) st.t += B.r49.hold2;") if False else ("      const at = (b) => arrive(rn, b, st.t, st.s, st.v);","      if (B.r49 && B.r49.hold2 && !twoOut && !rn.going && rn.from === 2) st.t += B.r49.hold2;\n      const at = (b) => arrive(rn, b, st.t, st.s, st.v);"),
 ("    const tRel = free.t + fd.xfer;\n    const tBall = Math.max(tRel","    const X49 = T().BALL.r49, tRel = free.t + fd.xfer + (X49 ? (from === 3 ? X49.tag4 : X49.tag3) || 0 : 0);\n    const tBall = Math.max(tRel")])
ed('manager.js',[("      if (d.code === 'PO' || !g.play || !g.play.meta) return { go: false };","      const X = B3.tune.BALL.r49; if ((d.code === 'PO' && !(X && X.pop && g.play && g.play.meta && ['LF', 'CF', 'RF'].indexOf(g.play.fielder) >= 0)) || !g.play || !g.play.meta) return { go: false };"),
 ("      const need = C().tagup.need[d.from];","      const n49 = X && (d.from === 3 ? X.need4 : X.need3), need = n49 !== undefined && n49 !== null ? 1 / (1 + Math.exp(-n49 / B3.tune.BALL.playSd)) : C().tagup.need[d.from];")])
P
