# 7b2h8: more words for the scratch copy made by ../r24-07b2h5a/copy84.sh; none given: that copy to the digit.   python3 -I word8.py COPY/js/core/ball.js
#   man: { C: { late: s, pace: share, pick: s, side: n }, P: {..} }   late: his first step that much later; pace: his legs times this; pick: seconds more between having the ball and letting go
#   ahead: feet, over: feet   Cross's coupled rule for the first `over` feet: the ground's push acts `ahead` of the ball's middle. Rolling: forward speed less 5/7 (ahead/R)(1+up) x downward speed, uncapped, and it leaves rolling; sliding: the same twist off the spin. In place of loss, by and circle there
#   nocap: true    dent's (584's) loss without the cap at half the forward speed
#   fall: [e0, per, least, most]   first bounce of a ball launched under -30: share kept upward = e0 - per x (downward speed - 80), held between least and most
#   plate: e       the same bounce, on the plate itself (y 0 to 17/12 ft, |x| under 8.5 in): this share
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("Math.min(loss * up * vh, Math.abs(vr) / 2), spun","(B.way && B.way.nocap && Q.circle && far < Q.circle[0] ? loss * up * vh : Math.min(loss * up * vh, Math.abs(vr) / 2)), spun")
r("    let loss = Q.loss;\n","""    if (B.way && B.way.ahead !== undefined && far < B.way.over) {
      const k = B.way.ahead / BALL_R * up * vh, want = 2 / 7 * slip + 5 / 7 * k, f = Math.sign(want) * Math.min(Math.abs(want), B.bounceFric * up * vh);
      return [vr - f, vh * e, rim + 2.5 * f - 2.5 * k];
    }
    let loss = Q.loss;\n""")
r("rim, r, first && B.way && B.way.rise","rim, r, first && B.way && B.way.fall && c.la < -30 ? fallOf(B.way, Math.abs(vh), x, y) : first && B.way && B.way.rise")
r("  function flight(c, park) {","""  function fallOf(W, v, x, y) {
    if (W.plate !== undefined && Math.abs(x) < 8.5 / 12 && y > 0 && y < 17 / 12) return W.plate;
    const F = W.fall; return Math.max(F[2], Math.min(F[3], F[0] - F[1] * (v - 80)));
  }
  function flight(c, park) {""")
r("      // Outfielders run at their own top speed, MLB's (BALL.legs, state.md 515), better","""      const M8 = B.way && B.way.man && B.way.man[pos];
      if (M8) { out[pos].react += M8.late || 0; out[pos].speed *= M8.pace || 1; out[pos].xfer += M8.pick || 0; }
      // Outfielders run at their own top speed, MLB's (BALL.legs, state.md 515), better""")
open(p,'w').write(s)
