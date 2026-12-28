# 7b2r5b: part B (hits) of clock75.py on a copy whose js/ already holds part A and the second try (7b2r5j). BALL.clock.hits absent: off.   python3 -I hits84.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
A=[
# B: every runner's start and his turn at a base
("    return t0 + runTime(d, rn.run.speed, v0) + Math.max(0, b - rn.from - 1) * B.turn;","""    const K = B.clock, H = K && K.hits;
    // The batter's way to first stays as long as it was (boxTime was fitted on it), so his tau - speed / (2 accel) comes off.
    if (H) return t0 + clockRun(d, rn.run.speed, v0, K.tau) - (rn.from ? 0 : K.tau - rn.run.speed / (2 * B.accel)) + Math.max(0, b - rn.from - 1) * H.round;
    return t0 + runTime(d, rn.run.speed, v0) + Math.max(0, b - rn.from - 1) * B.turn;"""),
("runDist(out.t - t0, rn.run.speed, v0) :","(T().BALL.clock && T().BALL.clock.hits ? clockDist(out.t - t0, rn.run.speed, v0, T().BALL.clock.tau) : runDist(out.t - t0, rn.run.speed, v0)) :"),
# B: the outfielder's throw on a hit; `home` only at a runner who started on second, the plays that measured it (570j; b5 was played with it at every runner)
("    const readyFor = (b, who) => (","""    const CK = B.clock && B.clock.hits ? B.clock : null, H = CK && CK.hits, CO = OUTF[fd.pos] ? CK : null;
    const readyFor = (b, who) => (CO ? tp + fd.xfer + H.pick + clockTurn(fd.at, pp, base(b), CO.turn) + (b === 4 && who === 2 ? CO.home : 0) :
      """),
("    const eff = (d) => (OUTF[fd.pos] ?","    const eff = (d) => (OUTF[fd.pos] && !CO ?"),
# B: the runner on second waits (in the air), leaves sooner (a grounder in front), sees it through (any other)
("return { t: rn.run.read * B.airRead, s: rn.s0, v: 0 };","return { t: rn.run.read * B.airRead + (H && rn.from === 2 ? H.wait : 0), s: rn.s0, v: 0 };"),
("return { t: landT + rn.run.read * B.dropRead, s:","return { t: landT + rn.run.read * B.dropRead + (H && rn.from === 2 ? H.wait : 0), s:"),
("return { t: Math.max(rn.run.read, passT + rn.run.read), s: rn.s0, v: 0 };\n","return { t: Math.max(rn.run.read, passT + rn.run.read - (H ? H.front : 0)), s: rn.s0, v: 0 };\n      if (H && rn.from === 2) return { t: rn.run.read + H.see, s: rn.s0, v: rn.v0 };\n"),
# B: his error and what he asks
("    const plans = [];\n    let aheadEnd = 5;","""    // Two out and one base ahead he is sure; else less so, and he takes care at third.
    const sdOf = (rn, nb) => (g.outs < 2 || nb - rn.from === 3 ? H.unsure : CK.sure);
    const askOf = (rn, nb) => clockAsk(nb, g.outs, sdOf(rn, nb)) + (nb === 3 && g.outs < 2 ? H.care : 0);
    const plans = [];
    let aheadEnd = 5;"""),
("- at(nb) + g.rng.normal(0, rn.run.judge);","- at(nb) + g.rng.normal(0, H ? clockErr(rn.run, sdOf(rn, nb)) : rn.run.judge);"),
("        if (est > dareFor(nb, g.outs)) to = nb; else break;","        if (est > (H ? askOf(rn, nb) : dareFor(nb, g.outs))) to = nb; else break;"),
("      const dB = nb === 3","""      if (H) { // the batter: sure at second and home, unsure and careful at third, with any outs
        const sd = nb === 3 ? H.unsure : CK.sure;
        if (margin + g.rng.normal(0, clockErr(bt.run, sd)) > clockAsk(nb, g.outs, sd) + (nb === 3 ? H.care : 0)) { bTo = nb; continue; }
        break;
      }
      const dB = nb === 3"""),
]
for a,b in A: assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
open(p,'w').write(s)
