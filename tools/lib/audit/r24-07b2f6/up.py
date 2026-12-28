# 7b2f6b (573), 4: puts BALL.way.up into a scratch copy already made by copy66.sh: up: [dirt, grass, held]: the share of downward speed kept on a bounce, by where it bounces; held: the forward loss still reckoned from bounceUp.   python3 -I up.py COPY/js/core/ball.js
#   dirt: within 13 ft of home, 9 ft of the mound's middle, or inside 95 ft of the mound's middle and off the infield grass (the square 3 ft inside the base lines). The rest is grass.
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("  function hop(B, vr, vh, rim, far) {\n    const Q = B.ground, up = 1 + B.bounceUp,","""  function bounceOf(B, x, y) {
    const U = B.way && B.way.up; if (!U) return B.bounceUp;
    const m = Math.hypot(x, y - 60.5), a = (x + y) / Math.SQRT2, b = (y - x) / Math.SQRT2;
    return Math.hypot(x, y) < 13 || m < 9 || (m < 95 && !(a > 3 && a < 87 && b > 3 && b < 87)) ? U[0] : U[1];
  }
  function hop(B, vr, vh, rim, far, e) {
    if (e === undefined) e = B.bounceUp;
    const Q = B.ground, up = 1 + (B.way && B.way.up && B.way.up[2] ? B.bounceUp : e),""")
r("return [on, vh * B.bounceUp,","return [on, vh * e,")
r("hop(B, vr, Math.abs(vh), wall ? 0 : rim, r)","hop(B, vr, Math.abs(vh), wall ? 0 : rim, r, bounceOf(B, x, y))")
open(p,'w').write(s)
