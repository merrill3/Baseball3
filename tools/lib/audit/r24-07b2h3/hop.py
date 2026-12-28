# 7b2h3 (563): puts the candidates' words into a scratch copy's hop() (copy.sh names them).   python3 -I hop.py COPY/js/core/ball.js
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("  function hop(B, vr, vh, rim) {\n    const up = 1 + B.bounceUp, slip","  function hop(B, vr, vh, rim, far) {\n    const Q = B.ground, bu = Q.taper && vh > Q.taper[0] ? Math.max(0.15, B.bounceUp * (1 - Q.taper[1] * (vh - Q.taper[0]))) : B.bounceUp;\n    let c = Q.by ? Math.min(Q.by[1], Q.loss * Math.pow(Math.abs(vr) / Q.by[0], Q.by[2] || 2)) : Q.loss; if (Q.by && Q.by[3]) c = Math.max(c, Q.by[3]); if (Q.circle && far < Q.circle[0]) c += Q.circle[1];\n    const up = 1 + bu, slip")
r("    return [vr - d - Math.sign(vr) * Math.min(B.ground.loss * up * vh, Math.abs(vr) / 2), vh * B.bounceUp, rim + 2.5 * d];","    const v1 = vr - d - Math.sign(vr) * Math.min(c * up * vh, Math.abs(vr) / 2); let w1 = rim + 2.5 * d; if (Q.rim && v1 >= 0 && w1 > v1) w1 = Q.rim === 2 ? Math.max(v1, w1 - (vr - d - v1)) : v1;\n    return [v1, vh * bu, w1];")
r("hop(B, vr, Math.abs(vh), wall ? 0 : rim)","hop(B, vr, Math.abs(vh), wall ? 0 : rim, len(x, y))")
open(p,'w').write(s)
