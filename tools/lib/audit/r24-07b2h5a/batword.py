import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index("let rim = Q ? ")+len("let rim = Q ? "); s=s[:i]+"B.way && B.way.bat ? batSpin(B.way.bat, c.ev, c.la, c.aa === undefined ? 4 + 0.3 * c.la : c.aa) * Math.PI / 30 * BALL_R : "+s[i:]
r("  function flight(c, park) {","""  function batSpin(W, ev, la, aa) {
    const R = Math.PI / 180, k = 22 / 15 / BALL_R * 30 / Math.PI, g = W[0], p = W[4] / k, bx = -W[2] * Math.cos(W[3] * R), bz = -W[2] * Math.sin(W[3] * R);
    const Vx = W[1] * Math.cos(aa * R) - bx, Vz = W[1] * Math.sin(aa * R) - bz, X = ev * Math.cos(la * R) - bx, Z = ev * Math.sin(la * R) - bz;
    const a = g * Vx - X, b = Z - g * Vz, f = Math.atan2(b, a), q = Math.asin(Math.max(-1, Math.min(1, -g * p / Math.hypot(a, b)))), t = Math.cos(q - f) > Math.cos(Math.PI - q - f) ? q - f : Math.PI - q - f;
    return (p + 2.5 * (Z * Math.cos(t) - X * Math.sin(t))) * k;
  }
  function flight(c, park) {""")
r("d = Math.sign(slip) * Math.min(","d = (slip < 0 && B.way && B.way.push !== undefined ? B.way.push : 1) * Math.sign(slip) * Math.min(")
s=s.replace("B3.ball = {","B3.batSpin84 = batSpin; B3.ball = {",1)
r("loss += Q.circle[1];","loss += Q.circle[1];\n    if (B.way && B.way.dent && Q.circle && far < Q.circle[0]) loss = Math.max(loss, B.way.dent);")
r('rim, r, bounceOf(B, x, y))','rim, r, first && B.way && B.way.rise && c.la < B.way.rise[0] ? B.way.rise[1] : bounceOf(B, x, y))')
open(p,'w').write(s)
