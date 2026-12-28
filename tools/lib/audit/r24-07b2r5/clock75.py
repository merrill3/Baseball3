# 7b2r5: the runner's clock, as one patch on a copy of the game (never js/ here). clock62.py brought up to 566a, 570a and 570h, in two parts under one lever:
#   BALL.clock (null: off, byte for byte) is part A, caught flies; BALL.clock.hits (null or absent: off) is part B, hits. B can't be on without A.
#   python3 -I clock75.py COPY      COPY: any folder with the game's js/ in it, clean or with the season recorders' hooks (copy75.sh)
import sys
R=sys.argv[1]+'/js/core/'
def ed(f,L):
    s=open(R+f).read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(R+f,'w').write(s)
ed('tune.js',[("    pickTurn: null,","    pickTurn: null,\n    clock: null,")])
A=[
# the clocks and the price (both parts)
("  // Seconds for a runner who starts at time t0 (at s feet past his base, moving at v0) to reach base b.\n","""  // The runner's clock (BALL.clock). clockRun: seconds for d feet, getting up to speed v by a curve of tau seconds from v0 (no closed form:
  // Newton's steps). clockDist: feet in t seconds, its inverse.
  function clockDist(t, v, v0, tau) { v0 = Math.min(v0 || 0, v); return t <= 0 ? 0 : v * t - tau * (v - v0) * (1 - Math.exp(-t / tau)); }
  function clockRun(d, v, v0, tau) {
    if (d <= 0) return 0;
    v0 = Math.min(v0 || 0, v);
    let t = d / v + tau * 0.8;
    for (let i = 0; i < 12; i++) t -= (clockDist(t, v, v0, tau) - d) / Math.max(1e-6, v - (v - v0) * Math.exp(-t / tau));
    return t;
  }
  // The seconds to spare he asks for base b: his error (sd seconds; the play's own .12 with it) times how sure he must be, as a normal's z:
  // BALL.breakEven's chances by outs, and .72 for second.
  const SURE = { 2: [0.583, 0.583, 0.583], 3: [0.613, 0.613, 1.282], 4: [1.476, 0.674, -0.202] };
  function clockAsk(b, outs, sd) { return Math.hypot(sd, 0.12) * SURE[b][Math.min(2, outs)]; }
  function clockErr(run, sd) { return run.judge / T().RUN.judge * sd; }
  // An outfielder's turn before his throw.
  function clockTurn(at, p, b, W) { return W.least + (W.most - W.least) * turnShare(at, p, b, W); }

  // Seconds for a runner who starts at time t0 (at s feet past his base, moving at v0) to reach base b.
"""),
# A: the tag-up
("    const tRun = leave + runTime(90, run.speed, 0);","    const CK = T().BALL.clock, tRun = leave + (CK ? clockRun(90, run.speed, 0, CK.tau) : runTime(90, run.speed, 0));"),
("    const tRel = free.t + fd.xfer + (PT ? PT.least + (PT.most - PT.least) * turnShare(fd.at, free.at, base(4), PT) : 0);",
"""    const own = OUTF[free.pos] && free.pos === m.fielder;
    const tRel = CK ? free.t + fd.xfer + (own ? clockTurn(fd.at, free.at, base(from + 1), CK.turn) : 0) + (from === 3 && OUTF[free.pos] ? CK.home : 0) :
      free.t + fd.xfer + (PT ? PT.least + (PT.most - PT.least) * turnShare(fd.at, free.at, base(4), PT) : 0);"""),
("  function tagup(g, play, from) {\n","""  // What a runner on `from` asks before he tags up: { ask: seconds to spare, sd: his own error }. By the outs after the catch.
  function tagupAsk(g, from, run) {
    const K = T().BALL.clock;
    return { ask: clockAsk(from + 1, g.outs + 1, K.sure) + (from === 2 ? K.third : 0), sd: clockErr(run, K.sure) };
  }

  function tagup(g, play, from) {\n"""),
("Math.min(88.5, runDist(end - leave, run.speed, 0))","Math.min(88.5, B.clock ? clockDist(end - leave, run.speed, 0, B.clock.tau) : runDist(end - leave, run.speed, 0))"),
("tagupOdds: tagupOdds,","tagupOdds: tagupOdds, tagupAsk: tagupAsk,"),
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
ed('ball.js',A)
ed('manager.js',[("      return { go: B3.ball.tagupOdds(g, g.play, d.from, g.rng.normal(0, run.judge)) >= need };","""      if (B3.tune.BALL.clock) {
        const q = B3.ball.tagupAsk(g, d.from, run);
        return { go: B3.ball.tagupOdds(g, g.play, d.from, g.rng.normal(0, q.sd)) >= 1 / (1 + Math.exp(-q.ask / B3.tune.BALL.playSd)) };
      }
      return { go: B3.ball.tagupOdds(g, g.play, d.from, g.rng.normal(0, run.judge)) >= need };""")])
