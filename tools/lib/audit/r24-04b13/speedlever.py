# The finer path made cheap, in a copy that already has fieldlever.py's levers: no result changes (checked game by game in the brief's report); only points a fielder can't have reached are skipped, and the play's script keeps its old 0.1 s steps.
#   python3 speedlever.py COPY       also SWING.launchPow (the launch's bend as a free power; off until set)
import sys; p = sys.argv[1] + '/js/core/ball.js'; s = open(p).read()
def r(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a); s = s.replace(a, b)
r("  function diveGap(fd, pt, t) {", """  // How many of a path's points can be passed over before this fielder could have the ball, even diving and already at top speed: his
  // shortfall in seconds closes at most (1 + the ball's most speed / his) a second.
  function skip(fd, p, path, late) {
    const B = T().BALL, x = p[1] - fd.at[0], y = p[2] - fd.at[1], s = (Math.sqrt(x * x + y * y) - B.glove - B.diveReach) / fd.speed - Math.max(0, p[0] - fd.react - late);
    return s > 0 ? Math.floor(s / (path.every * (1 + path.v / fd.speed)) - 0.5) : 0; // the half: the points aren't quite evenly spaced (BALL.dt)
  }
  function diveGap(fd, pt, t) {""")
r("wall: wall, stop: stop, fair: fair, fence: fence, ux: ux, uy: uy };", "wall: wall, stop: stop, fair: fair, fence: fence, ux: ux, uy: uy, every: every, v: v };")
r("""        const r = p[4];
        const reach = path.fair""", """        const j = skip(fd, p, path, 0); if (j > 1) { k += j - 1; continue; }
        const r = p[4];
        const reach = path.fair""")
r("""        const need = reachT(fd, [p[1], p[2]]) + extra;""", """        if (best && p[0] >= best.t) break;
        const j = skip(fd, p, path, extra); if (j > 1) { k += j - 1; continue; }
        const need = reachT(fd, [p[1], p[2]]) + extra;""")
r("""        const mk = p[0] - reachT(fd, [p[1], p[2]]);
        if (mk >= 0) {""", """        const j = skip(fd, p, path, 0); if (j > 1) { k += j - 1; continue; }
        const mk = p[0] - reachT(fd, [p[1], p[2]]);
        if (mk >= 0) {""")
r("""        this.put(this.ball, p[0], [p[1], p[2], p[3]]);
      }""", """        if (p[0] < next - 1e-9 && p !== path.pts[path.pts.length - 1]) continue;
        next += 0.1; this.put(this.ball, p[0], [p[1], p[2], p[3]]);
      }""")
r("    flight: function (path, until) {\n", "    flight: function (path, until) {\n      let next = 0;\n")
open(p, 'w').write(s); q = sys.argv[1] + '/js/core/pitch.js'; s = open(q).read()
if 'launchPow' not in s: r(" * offLA * offLA)", " * (S.launchPow ? Math.pow(Math.abs(offLA), S.launchPow) : offLA * offLA))", 2); open(q, 'w').write(s)
