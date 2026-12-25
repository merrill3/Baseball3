# 04jb3's two mends for the port, alone: lever05.py without its measuring levers and the recorder, off until set (state.md 514).   python3 lever14.py COPY
#   BALL.two: { feed, run, pivot, wide, sd, hurry }: a play at second. The feed's catch-to-throw is `feed` s shorter (at least .3 left), the run's cost x run; the relay's pivot in place of BALL.pivot; `wide` s more for each foot of the feed past 40; `sd` the turn's own spread, s; the pivot makes up only `hurry` of what the fielder at the ball does for the batter's speed (now all).
#   BALL.freeze: { at: [first, second, third], sd }: on a liner an infielder catches, a runner who isn't going turns back `at` seconds after contact (its own error sd); the fielder may step on the base alone, and can be doubled off; before, only a runner who was stealing could.
import sys
C=sys.argv[1]
def f(n,E):
    p=f'{C}/js/core/{n}.js'; j=open(p).read()
    for a,b in E: assert j.count(a)==1,(n,j.count(a),a[:90]); j=j.replace(a,b)
    open(p,'w').write(j)
f('ball',[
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
