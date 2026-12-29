# 7b2u6: the steal's race in MLB's pieces, levers on a COPY of js/ (never the repository's own), on top of 7b2u4's patch662.py: STEAL.clock, run, try, after, level. All off: nothing changes and nothing is drawn.   python3 -I patch668.py COPY
import sys; r=sys.argv[1]+'/js/core/'
def put(f,a,b,n=1):
    s=open(r+f).read(); assert s.count(a)==n,(f,s.count(a),a); open(r+f,'w').write(s.replace(a,b))
put('tune.js',"    luck: null,        // the same step, a lever, off: in place of sd\n","""    luck: null,        // the same step, a lever, off: in place of sd
    // Step 7b2u6 (state.md 668), levers, all off:
    clock: false,      // a stealing runner runs on BALL.clock's curve (tau), not runTime's steady push
    run: null,         // [second, third]: seconds he has run when the ball is let go, for the middle jump; his secondLead is part of that ground, so it goes
    try: null,         // { sd, seen }: a jump drawn on each pitch, seconds; `seen` is the share of its variance he knows before he decides
    after: null,       // [second, third]: one normal spread after the catch, seconds, in place of sd (or luck) and BALL.playSd
    level: [0, 0],     // with `after`: seconds given to the runner (below 0: taken), what the pieces leave over
""")
put('ball.js',"  function stealMargin(g, from, ms, seen) {","""  // early (STEAL.try, step 7b2u6): seconds he is off sooner than his own usual jump on this pitch.
  function stealMargin(g, from, ms, seen, early) {""")
put('ball.js',"    const st = stealStart(run), lead = B.lead[from - 1] + ST.secondLead[from - 1] + st.lead;\n","""    const st = stealStart(run), lead = B.lead[from - 1] + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead;
    const rt = (v) => (ST.clock ? clockRun(90 - lead, v, 0, B.clock.tau) : runTime(90 - lead, v, 0));
    const start = stealBegin(from, st) - (early || 0);
""")
put('ball.js',"    const tFlat = st.jump + runTime(90 - lead, run.speed, 0);\n    const tRun = tFlat + ST.adapt * (st.jump + runTime(90 - lead, T().RUN.speed, 0) - tFlat);","    const tFlat = start + rt(run.speed);\n    const tRun = tFlat + ST.adapt * (start + rt(T().RUN.speed) - tFlat);")
put('ball.js',"    return tBall + B.tag - tRun;\n  }\n","""    if (B3.hook668) B3.hook668({ lead: lead, start: start, flight: ms / 1000, xfer: c.xfer, arm: c.arm, seen: !!seen, thrown: throwTime(dist(c.at, base(from + 1)), seen ? c.armSeen : c.arm), cov: cv.t, margin: tBall + B.tag - tRun, run: run, catcher: c.id, runner: rn.id });
    return tBall + B.tag - tRun + (ST.after ? ST.level[from - 1] : 0);
  }
  // When he breaks, seconds after the pitcher's first move: his jump; with STEAL.run, late enough that the middle jump runs `run` before release.
  function stealBegin(from, st) { const ST = T().STEAL; return ST.run ? ST.delivery - ST.run[from - 1] + st.jump - T().RUN.jump : st.jump; }
  // The part of this pitch's jump he knows (g.stealJump: drawn by the game before each pitch he could go on).
  function stealKnown(g) { const Y = T().STEAL.try; return Y ? Y.sd * Math.sqrt(Y.seen) * (g.stealJump || 0) : 0; }
  function below(z) { // a normal's share below z (Abramowitz and Stegun 26.2.17)
    const t = 1 / (1 + 0.2316419 * Math.abs(z)), q = Math.exp(-z * z / 2) * 0.3989422804 * t * (0.31938153 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429))));
    return z > 0 ? 1 - q : q;
  }
""")
put('ball.js',"    const m = stealMargin(g, from, pitch ? pitch.ms : 400);\n","""    const Y = ST.try, m = stealMargin(g, from, pitch ? pitch.ms : 400, false, Y ? stealKnown(g) + Y.sd * Math.sqrt(1 - Y.seen) * g.rng.normal(0, 1) : 0);
    if (ST.after) return m + g.rng.normal(0, ST.after[from - 1]) > 0;
""")
put('ball.js',"p.ext), true) + (err || 0);\n","p.ext), true, stealKnown(g)) + (err || 0);\n    if (ST.after) return below(m / Math.hypot(ST.after[from - 1], ST.try ? ST.try.sd * Math.sqrt(1 - ST.try.seen) : 0));\n")
put('ball.js',"        const st = stealStart(inp), tRun = T().STEAL.delivery + (pitch ? pitch.ms / 1000 : 0.4) - st.jump;\n        s0 = Math.min(80, B.lead[i] + st.lead + T().STEAL.secondLead[Math.min(i, 1)] + runDist(tRun, inp.speed));\n        v0 = inp.speed;\n","""        const ST = T().STEAL, k = Math.min(i, 1), st = stealStart(inp), tRun = ST.delivery + (pitch ? pitch.ms / 1000 : 0.4) - stealBegin(k + 1, st) + stealKnown(g);
        s0 = Math.min(80, B.lead[i] + st.lead + (ST.run ? 0 : ST.secondLead[k]) + (ST.clock ? clockDist(tRun, inp.speed, 0, B.clock.tau) : runDist(tRun, inp.speed)));
        v0 = ST.clock ? inp.speed * (1 - Math.exp(-Math.max(0, tRun) / B.clock.tau)) : inp.speed;
""")
put('game.js',"    if (runners.length) g.pending = { kind: 'steal'","    if (runners.length && B3.tune.STEAL.try) g.stealJump = g.rng.normal(0, 1); // step 7b2u6: this pitch's jump\n    if (runners.length) g.pending = { kind: 'steal'")
