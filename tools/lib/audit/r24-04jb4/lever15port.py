# For the second port: 514's and 515's levers on 512's copy, without the measuring ones and the recorder (state.md 515). Then lever06.py on the same copy.   python3 lever15port.py COPY
#   BALL.legs: { react, top, accel, back, backPow, in, inPow }: outfielders' legs in place of POS, RUN.speed x route and BALL.accel: start, top speed, feet a second a second, and the seconds more for a way straight back or straight in (x the share of the way^pow).
#   BALL.two: { feed, run, pivot, wide, sd, hurry }: a play at second. The feed's catch-to-throw is `feed` s shorter (at least .3 left), the run's cost x run; the relay's pivot in place of BALL.pivot; `wide` s more for each foot of the feed past 40; `sd` the turn's own spread, s; the pivot makes up only `hurry` of what the fielder at the ball does for the batter's speed (now all).
#   BALL.freeze: { at: [first, second, third], sd }: on a liner an infielder catches, a runner who isn't going turns back `at` seconds after contact (its own error sd); the fielder may step on the base alone, and can be doubled off; before, only a runner who was stealing could.
import sys
C=sys.argv[1]
def f(n,E):
    p=f'{C}/js/core/{n}.js'; j=open(p).read()
    for a,b in E: assert j.count(a)==1,(n,j.count(a),a[:90]); j=j.replace(a,b)
    open(p,'w').write(j)
f('ball',[
 ("  function runTime(d, v, v0) {\n    if (d <= 0) return 0;\n    const a = T().BALL.accel;",
  "  function runTime(d, v, v0, acc) {\n    if (d <= 0) return 0;\n    const a = acc || T().BALL.accel;"),
 ("  function runDist(t, v, v0) {\n    if (t <= 0) return 0;\n    const a = T().BALL.accel;",
  "  function runDist(t, v, v0, acc) {\n    if (t <= 0) return 0;\n    const a = acc || T().BALL.accel;"),
 ("  function reachT(fd, pt) { return fd.react + runTime(dist(fd.at, pt) - T().BALL.glove, fd.speed, 0); }",
  "  function reachT(fd, pt) { return fd.react + wayT(fd, pt) + runTime(dist(fd.at, pt) - T().BALL.glove, fd.speed, 0, fd.acc); }\n  // Seconds more for an outfielder's way straight back or straight in (BALL.legs).\n  function wayT(fd, pt) {\n    const W = fd.legs; if (!W) return 0;\n    const x = pt[0] - fd.at[0], y = pt[1] - fd.at[1], d = Math.sqrt(x * x + y * y), r = len(fd.at[0], fd.at[1]); if (d < 1) return 0;\n    const c = (x * fd.at[0] + y * fd.at[1]) / (d * r), far = Math.min(1, d / 20); return far * (c > 0 ? W.back * Math.pow(c, W.backPow) : W.in * Math.pow(-c, W.inPow));\n  }"),
 ("    return Math.max(0, dist(fd.at, pt) - T().BALL.glove - runDist(t - fd.react, fd.speed, 0));",
  "    return Math.max(0, dist(fd.at, pt) - T().BALL.glove - runDist(t - fd.react - wayT(fd, pt), fd.speed, 0, fd.acc));"),
 ("Math.min(Math.max(0, d - T().BALL.glove), runDist(t - fd.react, fd.speed, 0));",
  "Math.min(Math.max(0, d - T().BALL.glove), runDist(t - fd.react - wayT(fd, pt), fd.speed, 0, fd.acc));"),
 ("        hands: inp.fld.hands\n      };",
  "        hands: inp.fld.hands\n      };\n      const W = T().BALL.legs; if (W && OUTF[pos]) { const o = out[pos], F0 = T().FLD.route; o.legs = W; o.acc = W.accel; o.react = W.react * (isNum(inp.fld.first) ? inp.fld.first : 1) + (pos === 'CF' ? W.cf || 0 : 0); o.speed = W.top * o.speed / (T().RUN.speed * F0); }"),
 ("    // When the ball can be at base b: thrown",
  "    const TW = B.two, runs = B.onRun * Math.min(B.onRunCap, Math.max(0, dist(fd.at, Q0) - B.onRunFree)), readyAt = (b) => (TW && b === 2 ? up + Math.max(0.3, fd.xfer - TW.feed) + TW.run * runs : ready); // the feed to second\n    // When the ball can be at base b: thrown"),
 ("Math.max(ready - (b === 1 ? hurry : 0) + throwTime(",
  "Math.max(readyAt(b) - (b === 1 ? hurry : 0) + throwTime("),
 ("      S.event(ready, 'throw', { pos: fd.pos, base: choice.b });\n      S.ballAt(ready, P0, 4);\n      coverAt(S, cover(D, choice.b, [fd.pos]), choice.b, choice.tBall);\n      S.event(choice.tBall, 'error'",
  "      S.event(readyAt(choice.b), 'throw', { pos: fd.pos, base: choice.b });\n      S.ballAt(readyAt(choice.b), P0, 4);\n      coverAt(S, cover(D, choice.b, [fd.pos]), choice.b, choice.tBall);\n      S.event(choice.tBall, 'error'"),
 ("      S.event(ready, 'throw', { pos: fd.pos, base: choice.b });\n      S.ballAt(ready, P0, 4);\n      S.throwTo(",
  "      S.event(readyAt(choice.b), 'throw', { pos: fd.pos, base: choice.b });\n      S.ballAt(readyAt(choice.b), P0, 4);\n      S.throwTo("),
 ("Math.max(0.2, B.pivot - piv.release - hurry);",
  "Math.max(0.2, (TW ? TW.pivot + TW.wide * Math.max(0, dist(P0, base(choice.b)) - 40) + TW.sd * Math.max(-2.5, Math.min(2.5, g.rng.normal(0, 1))) : B.pivot) - piv.release - (TW ? TW.hurry : 1) * hurry);"),
 ("      const lean = !rn.going && B.ldLean !== undefined && bb === 'line';",
  "      const FZ = !rn.going && B.freeze && bb === 'line' && !OUTF[fd.pos] ? B.freeze : null, lean = !rn.going && (B.ldLean !== undefined || !!FZ) && bb === 'line' && (!B.freeze || !!FZ);\n      const tOff = FZ ? Math.min(tc, Math.max(0.15, FZ.at[rn.from - 1] + FZ.sd * Math.max(-2.5, Math.min(2.5, g.rng.normal(0, 1))))) : tc; // when the runner turns back"),
 ("const sAt = lean ? rn.s0 + B.ldLean :",
  "const sAt = lean ? rn.s0 + (FZ ? 0 : B.ldLean) :"),
 ("const tBack = lean ? tc + backTime(rn, sAt, rn.v0)",
  "const tBack = lean ? tOff + backTime(rn, sAt, rn.v0)"),
 ("      S.put(tr.path, tc, pathPt(rn.from, sAt));\n      if (outs < 3) {",
  "      S.put(tr.path, tOff, pathPt(rn.from, sAt));\n      if (outs < 3) {"),
 ("runDist(tBall + B.tag - tc - 0.3, rn.run.speed, 0));\n          S.put(tr.path, tc + 0.3,",
  "runDist(tBall + B.tag - tOff - 0.3, rn.run.speed, 0));\n          S.put(tr.path, tOff + 0.3,"),
 ("      runners[i] = i + 1;\n      S.put(tr.path, tc + 0.3, pathPt(rn.from, sAt));",
  "      runners[i] = i + 1;\n      S.put(tr.path, tOff + 0.3, pathPt(rn.from, sAt));"),
 ("        const tBall = Math.max(tRel + throwTime(dist(free.at, base(rn.from)), thrower.arm), cv.t);\n        if (tBall < tBack + 0.6 ",
  "        const tSelf = FZ ? free.t + 0.1 + runTime(Math.max(0, dist(free.at, base(rn.from)) - 2), thrower.speed, 0) : Infinity, tThrow = Math.max(tRel + throwTime(dist(free.at, base(rn.from)), thrower.arm), cv.t), self = tSelf < tThrow, tBall = self ? tSelf : tThrow; if (self) cv.fd = thrower;\n        if (tBall < tBack + 0.6 "),
 ("          S.ballAt(tRel, free.at, 6);\n          S.event(tRel, 'throw', { pos: thrower.pos, base: rn.from });\n          S.throwTo(tBall, base(rn.from));\n          coverAt(S, cv, rn.from, tBall + B.tag);",
  "          if (self) { S.ballAt(free.t, free.at, 4); S.throwTo(tBall, base(rn.from), 3); S.fielder(thrower.pos, tBall, base(rn.from)); } else {\n          S.ballAt(tRel, free.at, 6);\n          S.event(tRel, 'throw', { pos: thrower.pos, base: rn.from });\n          S.throwTo(tBall, base(rn.from));\n          coverAt(S, cv, rn.from, tBall + B.tag); }"),
])
