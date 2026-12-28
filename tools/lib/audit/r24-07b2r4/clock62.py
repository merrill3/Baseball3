# 7b2r4 (561): the build as one lever in the scratch copy, to tell what seasons do with it (BALL.clock; null: off, byte for byte). Never js/ here.   cp -r COPY61 COPY62; python3 -I clock62.py COPY62
# {tau, turn: the start's shape and a base's rounding | pick, home: s more on an outfielder's throw after a hit, and on any throw home | sure, unsure: his error | care: s more asked at third | wait, front, see: the runner on second under two out}
import sys
R=sys.argv[1]+'/js/core/'
def ed(f,L):
    s=open(R+f).read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(R+f,'w').write(s)
ed('tune.js',[("    pickTurn: null,","    pickTurn: null,\n    clock: null,")])
ed('ball.js',[
("  function arrive(rn, b, t0, s, v0) {","""  const ZBE = { 2: [0.583, 0.583, 0.583], 3: [0.613, 0.613, 1.282], 4: [1.476, 0.674, -0.202] };
  function clockRun(d, v, v0, K) {
    v0 = Math.min(v0 || 0, v); let t = d / v + K.tau * 0.8;
    for (let i = 0; i < 12; i++) { const e = Math.exp(-t / K.tau); t -= (v * t - K.tau * (v - v0) * (1 - e) - d) / Math.max(1e-6, v - (v - v0) * e); }
    return t;
  }
  function clockAsk(b, outs, uns) { const K = T().BALL.clock, o = Math.min(2, outs); return Math.hypot(uns ? K.unsure : K.sure, 0.12) * ZBE[b][o] + (b === 3 && (uns || o < 2) && !(uns === 1 && o === 2) ? K.care : 0); }
  function clockErr(run, uns) { const K = T().BALL.clock; return run.judge / T().RUN.judge * (uns ? K.unsure : K.sure); }
  function arrive(rn, b, t0, s, v0) {"""),
("    return t0 + runTime(d, rn.run.speed, v0) + Math.max(0, b - rn.from - 1) * B.turn;","    if (B.clock) return t0 + clockRun(d, rn.run.speed, v0, B.clock) - (rn.from ? 0 : B.clock.tau - rn.run.speed / 40) + Math.max(0, b - rn.from - 1) * B.clock.turn;\n    return t0 + runTime(d, rn.run.speed, v0) + Math.max(0, b - rn.from - 1) * B.turn;"),
("    const readyFor = (b, who) => (","    const CK = B.clock, CO = CK && OUTF[fd.pos] ? CK : null;\n    const readyFor = (b, who) => CO ? tp + fd.xfer + CO.pick + (b === 4 ? CO.home : 0) + PT.least + (PT.most - PT.least) * turnShare(fd.at, pp, base(b), PT) : ("),
("    const eff = (d) => (OUTF[fd.pos] ?","    const eff = (d) => (OUTF[fd.pos] && !CK ?"),
("return { t: rn.run.read * B.airRead, s: rn.s0, v: 0 };","return { t: rn.run.read * B.airRead + (CK && rn.from === 2 ? CK.wait : 0), s: rn.s0, v: 0 };"),
("        return { t: landT + rn.run.read * B.dropRead,","        return { t: landT + rn.run.read * B.dropRead + (CK && rn.from === 2 ? CK.wait : 0),"),
("return { t: Math.max(rn.run.read, passT + rn.run.read), s: rn.s0, v: 0 };\n","return { t: Math.max(rn.run.read, passT + rn.run.read - (CK ? CK.front : 0)), s: rn.s0, v: 0 };\n      if (CK && rn.from === 2) return { t: rn.run.read + CK.see, s: rn.s0, v: rn.v0 };\n"),
("- at(nb) + g.rng.normal(0, rn.run.judge);","- at(nb) + g.rng.normal(0, CK ? clockErr(rn.run, unsOf(rn, nb)) : rn.run.judge);"),
("        if (est > dareFor(nb, g.outs)) to = nb; else break;","        if (est > (CK ? clockAsk(nb, g.outs, unsOf(rn, nb)) : dareFor(nb, g.outs))) to = nb; else break;"),
("    const plans = [];\n    let aheadEnd = 5;","    const unsOf = (rn, nb) => (g.outs < 2 || nb - rn.from === 3 ? 1 : 0);\n    const plans = [];\n    let aheadEnd = 5;"),
("      const dB = nb === 3","      if (CK) { if (margin + g.rng.normal(0, clockErr(bt.run, nb === 3)) > clockAsk(nb, g.outs, nb === 3 ? 2 : 0) + (0)) { bTo = nb; continue; } break; }\n      const dB = nb === 3"),
("    const tRun = leave + runTime(90, run.speed, 0);","    const CK = T().BALL.clock, tRun = leave + (CK ? clockRun(90, run.speed, 0, CK) : runTime(90, run.speed, 0));"),
("PT = B.catchTurn && from === 3 && OUTF[free.pos]","PT = (CK || (B.catchTurn && from === 3)) && OUTF[free.pos]"),
("turnShare(fd.at, free.at, base(4), PT) : 0);","turnShare(fd.at, free.at, base(from + 1), PT) : 0) + (CK && from === 3 && OUTF[free.pos] ? CK.home : 0);"),
("    cover: cover, unsure: unsure,","    clockAsk: clockAsk, clockErr: clockErr, cover: cover, unsure: unsure,")])
ed('manager.js',[("      return { go: B3.ball.tagupOdds(g, g.play, d.from, g.rng.normal(0, run.judge)) >= need };","      if (B3.tune.BALL.clock) return { go: B3.ball.tagupOdds(g, g.play, d.from, g.rng.normal(0, B3.ball.clockErr(run, 0))) >= 1 / (1 + Math.exp(-B3.ball.clockAsk(d.from + 1, g.outs, 0) / B3.tune.BALL.playSd)) };\n      return { go: B3.ball.tagupOdds(g, g.play, d.from, g.rng.normal(0, run.judge)) >= need };")])
