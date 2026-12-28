#!/bin/sh
# 7b2r (549), Part 3: a scratch copy where each cause can be moved on its own (BALL.r49; nothing in the repository's js/ changes), to tell sizes.   arms49.sh COPY
#   r49: { lead1, lead2 feet off the bag at contact; turn: seconds a RUNNER loses at a base he rounds (the batter keeps BALL.turn); hold2: seconds more before a runner on second goes with fewer than two out; wait [from first, second, third] seconds more on every runner's clock on a hit; a13 a24 a14 [by outs] seconds asked, from base to base, on a hit; tag4, tag3: seconds the throw home, to third on a tag-up is slower than ours; need3, need4 seconds asked there; know: seconds more by which a runner on a hit misjudges; thr14: seconds the throw home behind a runner from first is slower on a double; pop: launch up to which an outfielder's catch can be tagged on; full: with two out and a full count the forced runners go with the pitch }
set -e; cd "$(dirname "$0")"; sh copy49.sh $1; python3 -I - $1/js/core <<'P'
import sys; D=sys.argv[1]
def ed(f,L):
    p=D+'/'+f; s=open(p).read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
ed('tune.js',[("    pickTurn: null,","    pickTurn: null,\n    r49: null, // lead1 lead2 turn hold2 wait a13 a24 a14 tag4 tag3 need3 need4 pop full know thr14")])
ed('ball.js',[("      let s0 = lead + B.shuffle[i], v0 = B.shuffleV;","      const X = B.r49 || {}, L49 = [X.lead1, X.lead2, undefined][i]; let s0 = lead + (L49 === undefined ? B.shuffle[i] : L49 - B.lead[i]), v0 = B.shuffleV;"),
 ("Math.max(0, b - rn.from - 1) * B.turn;","Math.max(0, b - rn.from - 1) * (rn.from > 0 && B.r49 && B.r49.turn !== undefined ? B.r49.turn : B.turn);"),
 ("function dareFor(b, outs) {","function dareFor(b, outs, frm) {"),("est > dareFor(nb, g.outs)","est > dareFor(nb, g.outs, rn.from)"),
 ("    const B = T().BALL, be = B.breakEven && B.breakEven[b];","    const B = T().BALL, be = B.breakEven && B.breakEven[b], A49 = B.r49 && B.r49['a' + frm + b]; if (A49) return A49[Math.min(2, outs)];"),
 ("      const at = (b) => arrive(rn, b, st.t, st.s, st.v);","      if (B.r49 && B.r49.wait) st.t += B.r49.wait[rn.from - 1]; if (B.r49 && B.r49.hold2 && !twoOut && !rn.going && rn.from === 2) st.t += B.r49.hold2;\n      const at = (b) => arrive(rn, b, st.t, st.s, st.v);"),
 ("    const tRel = free.t + fd.xfer;\n    const tBall = Math.max(tRel","    const X49 = T().BALL.r49, tRel = free.t + fd.xfer + (X49 ? (from === 3 ? X49.tag4 : X49.tag3) || 0 : 0);\n    const tBall = Math.max(tRel")])
 
ed('ball.js',[("rn.from) + B.tag - at(nb) + g.rng.normal(0, rn.run.judge);","rn.from) + B.tag - at(nb) + g.rng.normal(0, B.r49 && B.r49.know ? Math.hypot(rn.run.judge, B.r49.know) : rn.run.judge);"),
 ("(who === 1 && b === 4) ? ready : tp","(who === 1 && b === 4) ? ready + (who === 1 && b === 4 && B.r49 && B.r49.thr14 || 0) : tp")])
ed('game.js',[("const play = B3.ball.inPlay(g, out.contact, g.steal);","const F49 = B3.tune.BALL.r49, st49 = F49 && F49.full && g.balls === 3 && g.strikes === 2 && g.outs === 2 && g.bases[0] ? [0, 1, 2].filter((i) => g.bases[0] && (i < 1 || g.bases[1]) && (i < 2 || g.bases[2])).map((i) => ({ from: i, runner: g.bases[i] })) : g.steal;\n          const play = B3.ball.inPlay(g, out.contact, st49);")])
s=open(D+'/ball.js').read(); s=s.replace('dare: dareFor(nb, g.outs),','dare: dareFor(nb, g.outs, rn.from),'); open(D+'/ball.js','w').write(s)
ed('manager.js',[("      if (d.code === 'PO' || !g.play || !g.play.meta) return { go: false };","      const X = B3.tune.BALL.r49; if ((d.code === 'PO' && !(X && X.pop && g.play && g.play.meta && ['LF', 'CF', 'RF'].indexOf(g.play.fielder) >= 0)) || !g.play || !g.play.meta) return { go: false };"),
 ("      const need = C().tagup.need[d.from];","      const n49 = X && (d.from === 3 ? X.need4 : X.need3), need = n49 !== undefined && n49 !== null ? 1 / (1 + Math.exp(-n49 / B3.tune.BALL.playSd)) : C().tagup.need[d.from];")])
P
