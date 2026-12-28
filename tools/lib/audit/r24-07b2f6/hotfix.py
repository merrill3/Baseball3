# 7b2f6g (588): words for a scratch copy made from 582's (c69 > c70).   python3 -I hotfix.py COPY/js/core/ball.js
#   ease: the most seconds he has to spare anywhere on a grounder's way, by his own slower grounder's legs (BALL.after); written out for every infielder
#   BALL.quick.edge: [share, s, at]   a ball he gets to with little to spare is had with no out (knocked): share at `at` seconds of ease or less, falling e^(-1/s) a second above it
#   BALL.quick.by: { POS: { any of at1 fall most past edge } }   a position's own numbers
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("  function hot(g, path, k, fd) {\n","""  function easeOf(path, fd) {
    const B = T().BALL; let e = -9, t = 0;
    for (let k = 1; k < path.pts.length; k++) {
      const p = path.pts[k]; if (p[4] > B.infield + 45) break; if (p[3] > B.fieldHeight) continue;
      const m = p[0] - reachT(fd, [p[1], p[2]]); if (m > e) { e = m; t = p[0]; }
    }
    return [e, t];
  }
  function hot(g, path, k, fd) {
""")
r("""      const Q = B.quick;
      return g.rng.chance(""","""      const Q = B.quick.by && B.quick.by[fd.pos] ? Object.assign({}, B.quick, B.quick.by[fd.pos]) : B.quick;
      if (Q.edge) {
        const h = Math.min(Q.most, Q.at1 * Math.exp(-Q.fall * (path.pts[k][0] - 1))), u = Q.edge[0] * Math.exp(-Math.max(0, easeOf(path, after(fd))[0] - Q.edge[2]) / Q.edge[1]);
        return g.rng.chance(h) ? (g.rng.chance(Q.past) ? 2 : 1) : g.rng.chance(u) ? 1 : 0;
      }
      return g.rng.chance(""")
r("      let stop = infieldStop(g, path, D);\n","      if (B3.see66.want) { B3.see66.ease = ['1B', '2B', '3B', 'SS'].map((z) => easeOf(path, after(D[z]))); }\n      let stop = infieldStop(g, path, D);\n")
open(p,'w').write(s)
