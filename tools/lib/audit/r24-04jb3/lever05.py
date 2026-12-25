# 04jb3's levers on the joint build's copy (after lever04jb.py), off until set (state.md 514).   python3 lever05.py COPY
#   BALL.hangAdd: [[launch, seconds], ..]: a measuring lever: the ball's time to the ground is this much longer, the path the same.
#   BALL.legs: { react, top, accel, back, backPow, in, inPow }: outfielders' legs in place of POS, RUN.speed x route and BALL.accel: start, top speed, feet a second a second, and the seconds more for a way straight back or straight in (x the share of the way^pow).
import sys
C=sys.argv[1]
def f(n,E):
    p=f'{C}/js/core/{n}.js'; j=open(p).read()
    for a,b in E: assert j.count(a)==1,(n,j.count(a),a[:90]); j=j.replace(a,b)
    open(p,'w').write(j)
f('ball',[
 ("  function flight(c, park) {\n    const B = T().BALL; if (B.bend || B.lines) return flight2(c, park);",
  "  function hangAdd(c, f) { // the measuring lever: every time to the ground stretched, every later one moved\n    const M = T().BALL.hangAdd; if (!M || !f.land || c.la < M[0][0]) return f;\n    let i = 0; while (i < M.length - 2 && c.la > M[i + 1][0]) i++; const u = Math.min(1, (c.la - M[i][0]) / (M[i + 1][0] - M[i][0])), a = M[i][1] + u * (M[i + 1][1] - M[i][1]), L = f.land.t, k = (L + a) / L, g = (t) => (t <= L ? t * k : t + a);\n    for (const p of f.pts) p[0] = g(p[0]); if (f.wall) f.wall.t = g(f.wall.t); if (f.stop) f.stop.t = g(f.stop.t); if (f.decided) f.decided = g(f.decided); f.land.t = L + a; return f;\n  }\n  function flight(c, park) {\n    const B = T().BALL; if (B.bend || B.lines) return hangAdd(c, flight2(c, park));"),
 ("  function runTime(d, v, v0) {\n    if (d <= 0) return 0;\n    const a = T().BALL.accel;","  function runTime(d, v, v0, acc) {\n    if (d <= 0) return 0;\n    const a = acc || T().BALL.accel;"),
 ("  function runDist(t, v, v0) {\n    if (t <= 0) return 0;\n    const a = T().BALL.accel;","  function runDist(t, v, v0, acc) {\n    if (t <= 0) return 0;\n    const a = acc || T().BALL.accel;"),
 ("  function reachT(fd, pt) { return fd.react + runTime(dist(fd.at, pt) - T().BALL.glove, fd.speed, 0); }",
  "  function reachT(fd, pt) { return fd.react + wayT(fd, pt) + runTime(dist(fd.at, pt) - T().BALL.glove, fd.speed, 0, fd.acc); }\n  // Seconds more for an outfielder's way straight back or straight in (BALL.legs).\n  function wayT(fd, pt) {\n    const W = fd.legs; if (!W) return 0;\n    const x = pt[0] - fd.at[0], y = pt[1] - fd.at[1], d = Math.sqrt(x * x + y * y), r = len(fd.at[0], fd.at[1]); if (d < 1) return 0;\n    const c = (x * fd.at[0] + y * fd.at[1]) / (d * r), far = Math.min(1, d / 20); return far * (c > 0 ? W.back * Math.pow(c, W.backPow) : W.in * Math.pow(-c, W.inPow));\n  }"),
 ("    return Math.max(0, dist(fd.at, pt) - T().BALL.glove - runDist(t - fd.react, fd.speed, 0));","    return Math.max(0, dist(fd.at, pt) - T().BALL.glove - runDist(t - fd.react - wayT(fd, pt), fd.speed, 0, fd.acc));"),
 ("Math.min(Math.max(0, d - T().BALL.glove), runDist(t - fd.react, fd.speed, 0));","Math.min(Math.max(0, d - T().BALL.glove), runDist(t - fd.react - wayT(fd, pt), fd.speed, 0, fd.acc));"),
 ("        hands: inp.fld.hands\n      };","        hands: inp.fld.hands\n      };\n      const W = T().BALL.legs; if (W && OUTF[pos]) { const o = out[pos], F0 = T().FLD.route; o.legs = W; o.acc = W.accel; o.react = W.react * (isNum(inp.fld.first) ? inp.fld.first : 1) + (pos === 'CF' ? W.cf || 0 : 0); o.speed = W.top * o.speed / (T().RUN.speed * F0); }"),
])
