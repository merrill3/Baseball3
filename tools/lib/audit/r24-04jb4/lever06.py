# 04jb-hang's lever on the joint build's copy (after lever05.py or lever14.py), off until set (state.md 515).   python3 lever06.py COPY
#   BALL.bend.sat: how the spin levels off with undercut (degrees under the ball / 30): 1 / sqrt(1 + (sat x under / 30)^2), on lift and side turn alike.
#   BALL.bend.m: how much more side spin counts toward the drag than back spin.
#   BALL.airPow: one power of (dragRef / speed) for drag and lift both, in place of dragPow and liftPow (.25: two square roots, cheap).
#   With airPow set a step moves the ball at its middle speed, not its last: the old way lost 2.5 ft and .03 s on a fly.
import sys
C=sys.argv[1]; p=f'{C}/js/core/ball.js'; j=open(p).read()
for a,b in [
 ("S = Math.sqrt(u * u + z * z), g = Math.sqrt(S * S + V.W * V.W);","S0 = Math.sqrt(u * u + z * z), g = Math.sqrt(S0 * S0 + V.W * V.W), S = V.m ? Math.sqrt(u * u + V.m * V.m * z * z) : S0, lev = V.sat && u > 0 ? 1 / Math.sqrt(1 + V.sat * V.sat * u * u / 900) : 1;"),
 ("lift = c.la > 0 ? B.lift * air * u / g : 0; turn = (c.L ? 1 : -1) * B.lift * air * z / g;","lift = c.la > 0 ? B.lift * air * lev * u / g : 0; turn = (c.L ? 1 : -1) * B.lift * air * lev * z / g;"),
 ("side2 = B.liftPow ? Math.pow(B.dragRef / Math.max(s, 20), B.liftPow) : 1,","slow = B.airPow ? (B.airPow === 0.25 ? Math.sqrt(Math.sqrt(B.dragRef / Math.max(s, 20))) : Math.pow(B.dragRef / Math.max(s, 20), B.airPow)) : 0, side2 = slow || (B.liftPow ? Math.pow(B.dragRef / Math.max(s, 20), B.liftPow) : 1),"),
 (": base * more * Math.pow(B.dragRef / Math.max(s, 20), B.dragPow);",": base * more * (slow || Math.pow(B.dragRef / Math.max(s, 20), B.dragPow));"),
 ("      vr += (-drag * s * vr - up * s * vh) * dt; vh += (-drag * s * vh + up * s * vr - G) * dt;","      const vr0 = vr, vh0 = vh; vr += (-drag * s * vr - up * s * vh) * dt; vh += (-drag * s * vh + up * s * (B.airPow ? vr0 : vr) - G) * dt; const mr = B.airPow ? (vr0 + vr) / 2 : vr, mh = B.airPow ? (vh0 + vh) / 2 : vh;"),
 ("x += vr * sn * dt; y += vr * cs * dt; h += vh * dt; t += dt;","x += mr * sn * dt; y += mr * cs * dt; h += mh * dt; t += dt;"),
]: assert j.count(a)==1,(j.count(a),a[:80]); j=j.replace(a,b)
open(p,'w').write(j)
