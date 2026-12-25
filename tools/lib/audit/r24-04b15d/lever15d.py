# 4b15d's trial lever on 4b15c's copy (after lever15c.py), off until set (state.md 510).   python3 lever15d.py COPY
#   SWING.hit, more: fric: the most the ball is pushed along the bat for each part pushed out (none: grips without limit, as before). bow, bowat: a ball met far from bowat inches out front (either way, 18 at most) is topped more: the bat's arc passes over it. skew: the topped side's spread is wider by this share. over: a topped ball's loss x (1 + over). fo gone (null): the chance is only for a ball met under the centre.
#   SWING.dir: null, or one rule for the direction off the bat, degrees to the pull side, u = launch less the bat's angle (70 at most):
#     A - turn u - curve u|u|/1000 + bat x (the bat's direction) + in x feet inside (+ pathPull x swing path, as before)
#     the bat's direction: per x (depth - at) + foot x feet inside + mean, with own spread batSd
#     spread: (sd + wide u u/1000) x (1 + soft x (share of the collision's speed lost, .7 at most) squared), with the bat's drawn in, x the hitter's sprayNoise over the league's (the Launch rating)
#   On, these go: pullAt0, insidePull, evPull, evPullAt, sprayLA, sprayTop, sprayCap, sprayBase, BAT.sprayNoise's size, hit.sx, depthLine.
import sys
C=sys.argv[1]; p=f'{C}/js/core/pitch.js'; j=open(p).read()
def ed(a,b,n=1):
    global j; assert j.count(a)==n,(j.count(a),a[:90]); j=j.replace(a,b)
ed("slip = H.grip * (at - bt - spin), vn = bn + (1 + H.q + H.qs * (160 - w)) * w,","out = (1 + H.q + H.qs * (160 - w)) * w, grip = H.grip * (at - bt - spin), slip = H.fric ? clamp(grip, -H.fric * out, H.fric * out) : grip, vn = bn + out,")
ed("function place(H, w, pitch, off, mean, sd, radius) {","function place(H, w, pitch, off, mean, sd, radius, dep) {")
ed("(mean + near(w, pitch, 'aim')), sH","(mean + near(w, pitch, 'aim')) + (H.bow ? H.bow * (Math.pow(clamp(dep - H.bowat, -18, 18), 2) - 65) / 100 : 0), sH")
D="    const dH0 = HT ? depthOf(tm) : null, dH = "; i=j.index(D); k=j.index('\n',i)+1; line=j[i:k]; j=j[:i]+j[k:]
ed("    const HT = S.hit, xh = HT ? place(","    const HT = S.hit;\n"+line+"    const xh = HT ? place(")
ed("e.sd * ef, radius) : 0, wh","e.sd * ef, radius, dH) : 0, wh")
ed("return clamp(-(m + sH * L.qnorm(clamp(A + q * (Z - A), 1e-9, 1 - 1e-9))) / H.R, -0.99, 0.99);","const zq = L.qnorm(clamp(A + q * (Z - A), 1e-9, 1 - 1e-9)); return clamp(-(m + sH * zq * (H.skew && zq > 0 ? 1 + H.skew : 1)) / H.R, -0.99, 0.99);")
ed(": HT.fo + (1 - HT.fo)",": HT.fo === null ? 1 : HT.fo + (1 - HT.fo)")
ed("sq * HT.off * Math.exp(near(w, pitch, 'loss'))","sq * HT.off * (xh < 0 && HT.over ? 1 + HT.over : 1) * Math.exp(near(w, pitch, 'loss'))")
ed("    const pull = S.pullAt0 -","""    const DR = HT ? S.dir : null; let away15 = 0, noise15 = 0;
    if (DR) {
      const q = clamp(lift, -70, 70), kept = clamp(1 - ev / hh.ev, 0, 0.7), mid = DR.A - DR.turn * q - DR.curve * q * Math.abs(q) / 1000 + DR.bat * (DR.per * (dH - DR.at) + DR.foot * inside + DR.mean) + DR.in * inside + S.pathPull * path;
      noise15 = w.b.bat.sprayNoise / T().BAT.sprayNoise * Math.hypot(DR.bat * DR.batSd, (DR.sd + DR.wide * q * q / 1000) * (1 + DR.soft * kept * kept));
      away15 = -mid + (B3.n15 = r.normal(0, noise15));
    }
    const pull = DR ? away15 : S.pullAt0 -""")
ed("path, B3.n15, noise, pull);","path, B3.n15, DR ? noise15 : noise, pull);")
open(p,'w').write(j); t=f'{C}/js/core/tune.js'; s=open(t).read(); a="    hit: null, // 4b15c\n"; assert s.count(a)==1; open(t,'w').write(s.replace(a,a+"    dir: null, // 4b15d\n"))
