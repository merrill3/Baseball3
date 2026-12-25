# 04jb-hang's lever on the joint build's copy (after lever05.py or lever14.py), off until set (state.md 515).   python3 lever06.py COPY
#   BALL.bend.sat: how the spin levels off with undercut (degrees under the ball / 30): 1 / sqrt(1 + (sat x under / 30)^2), on lift alone: high balls keep their curve (fair pop-ups).
#   BALL.bend.m: how much more side spin counts toward the drag than back spin.
#   BALL.airPow: one power of (dragRef / speed) for drag and lift both, in place of dragPow and liftPow (.125: three square roots, cheap).
#   BALL.legs.wall, .near: seconds more for an outfielder to a ball at the fence, less the farther from it, none `near` feet away.
#   BALL.inTurn: seconds an infielder loses turning for a ball over the head, whole from 10 ft back (BALL.inBack is by the foot).
#   With airPow set a step uses its middle speed and the last step's push too (Adams-Bashforth): the old way lost 2.5 ft and .03 s on a fly.
import sys
C=sys.argv[1]; p=f'{C}/js/core/ball.js'; j=open(p).read()
for a,b in [
 ("S = Math.sqrt(u * u + z * z), g = Math.sqrt(S * S + V.W * V.W);","S0 = Math.sqrt(u * u + z * z), g = Math.sqrt(S0 * S0 + V.W * V.W), S = V.m ? Math.sqrt(u * u + V.m * V.m * z * z) : S0, lev = V.sat && u > 0 ? 1 / Math.sqrt(1 + V.sat * V.sat * u * u / 900) : 1;"),
 ("lift = c.la > 0 ? B.lift * air * u / g : 0; turn = (c.L ? 1 : -1) * B.lift * air * z / g;","lift = c.la > 0 ? B.lift * air * lev * u / g : 0; turn = (c.L ? 1 : -1) * B.lift * air * z / g;"),
 ("side2 = B.liftPow ? Math.pow(B.dragRef / Math.max(s, 20), B.liftPow) : 1,","slow = B.airPow ? (B.airPow === 0.125 ? Math.sqrt(Math.sqrt(Math.sqrt(B.dragRef / Math.max(s, 20)))) : Math.pow(B.dragRef / Math.max(s, 20), B.airPow)) : 0, side2 = slow || (B.liftPow ? Math.pow(B.dragRef / Math.max(s, 20), B.liftPow) : 1),"),
 (": base * more * Math.pow(B.dragRef / Math.max(s, 20), B.dragPow);",": base * more * (slow || Math.pow(B.dragRef / Math.max(s, 20), B.dragPow));"),
 ("      vr += (-drag * s * vr - up * s * vh) * dt; vh += (-drag * s * vh + up * s * vr - G) * dt;","      const vr0 = vr, vh0 = vh; let mr, mh;\n      if (B.airPow) { const ar = -drag * s * vr - up * s * vh, ah = -drag * s * vh + up * s * vr - G; if (pr === null) { pr = ar; ph = ah; } vr += (1.5 * ar - 0.5 * pr) * dt; vh += (1.5 * ah - 0.5 * ph) * dt; pr = ar; ph = ah; mr = (vr0 + vr) / 2; mh = (vh0 + vh) / 2; } else { vr += (-drag * s * vr - up * s * vh) * dt; vh += (-drag * s * vh + up * s * vr - G) * dt; mr = vr; mh = vh; }"),
 ("x += vr * sn * dt; y += vr * cs * dt; h += vh * dt; t += dt;","x += mr * sn * dt; y += mr * cs * dt; h += mh * dt; t += dt;"),
 ("    while (t < B.maxTime) {\n      const s = Math.sqrt(vr * vr + vh * vh), slow","    let pr = null, ph = 0; // the last step's push\n    while (t < B.maxTime) {\n      const s = Math.sqrt(vr * vr + vh * vh), slow"),
 ("      if (h <= 0) {\n        h = 0; const first = !land, r = len(x, y);","      if (h <= 0) {\n        h = 0; pr = null; const first = !land, r = len(x, y);"),
 ("const W = fd.legs; if (!W) return 0;\n","const W = fd.legs; if (!W) return 0;\n    const rp = W.wall ? len(pt[0], pt[1]) : 0, room = rp > T().BALL.fenceNear - W.near ? B3.data.fenceAt(dirOf(pt[0], pt[1]), fd.park) - rp : W.near, atWall = W.wall && room < W.near ? W.wall * Math.min(1, 1 - room / W.near) : 0; // slowing for the fence\n"),
 ("if (d < 1) return 0;\n    const c = (x *","if (d < 1) return atWall;\n    const c = (x *"),
 ("return far * (c > 0 ? W.back","return atWall + far * (c > 0 ? W.back"),
 ("o.legs = W; o.acc","o.legs = W; o.park = g.park; o.acc"),
 ("const turn = B.inBack && !OUTF[pos] && pos !== 'C' ? B.inBack * Math.max(0, p[4] - len(fd.at[0], fd.at[1])) : 0;","const over = B.inBack && !OUTF[pos] && pos !== 'C' ? Math.max(0, p[4] - len(fd.at[0], fd.at[1])) : 0, turn = over ? B.inBack * over + (B.inTurn || 0) * Math.min(1, over / 10) : 0;"),
]: assert j.count(a)==1,(j.count(a),a[:80]); j=j.replace(a,b)
open(p,'w').write(j)
