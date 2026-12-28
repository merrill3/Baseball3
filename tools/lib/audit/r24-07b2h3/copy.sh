#!/bin/sh
# 7b2h3 (563): a scratch copy of the engine whose hop() takes the candidates' words in BALL.ground (none given: g3's rule to the digit). Nothing in js/ changes.   sh copy.sh COPY
#   rim: 1            the loss comes off the rim too: the rim never turns faster than the ball goes after it (candidate 1)
#   rim: 2            only the loss itself comes off the rim: a ball that spins faster than it goes keeps the rest
#   by: [v0, cap, p]  loss x (forward speed / v0)^p, at most cap (candidate 2; p 2); a fourth number: never under it (2b: flat up to v0 when it equals loss)
#   circle: [ft, c]   a hop nearer home than ft loses c more (3)
#   taper: [v, k]     the bounce falls by k of itself per ft/s into the ground above v, never under .15 (5; not to be built on)
set -e; cd "$(dirname "$0")"; sh ../r24-07b2f2b/copy.sh $1
python3 -I - $1/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("  function hop(B, vr, vh, rim) {\n    const up = 1 + B.bounceUp, slip","  function hop(B, vr, vh, rim, far) {\n    const Q = B.ground, bu = Q.taper && vh > Q.taper[0] ? Math.max(0.15, B.bounceUp * (1 - Q.taper[1] * (vh - Q.taper[0]))) : B.bounceUp;\n    let c = Q.by ? Math.min(Q.by[1], Q.loss * Math.pow(Math.abs(vr) / Q.by[0], Q.by[2] || 2)) : Q.loss; if (Q.by && Q.by[3]) c = Math.max(c, Q.by[3]); if (Q.circle && far < Q.circle[0]) c += Q.circle[1];\n    const up = 1 + bu, slip")
r("    return [vr - d - Math.sign(vr) * Math.min(B.ground.loss * up * vh, Math.abs(vr) / 2), vh * B.bounceUp, rim + 2.5 * d];","    const v1 = vr - d - Math.sign(vr) * Math.min(c * up * vh, Math.abs(vr) / 2); let w1 = rim + 2.5 * d; if (Q.rim && v1 >= 0 && w1 > v1) w1 = Q.rim === 2 ? Math.max(v1, w1 - (vr - d - v1)) : v1;\n    return [v1, vh * bu, w1];")
r("hop(B, vr, Math.abs(vh), wall ? 0 : rim)","hop(B, vr, Math.abs(vh), wall ? 0 : rim, len(x, y))")
open(p,'w').write(s)
P
# COPY-race: the same with a hook that hands out each infield play's times (race.js)
rm -rf $1-race; cp -r $1 $1-race; python3 -I - $1-race/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); a="    // When the ball can be at base b: thrown, or carried"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"    if (B3.see63) B3.see63(tb, T0, P0, fd, ready(1) - hurry - T0);\n"+a))
P
