# 4b15c's trial lever on g7's copy (after 4b18b's lever18b.py and time-cuts.diff), off until set (state.md 509).   python3 lever15c.py COPY
#   SWING.hit: null, or one rule for where the bat meets the ball, how it leaves and whether it stays fair:
#     c0, c1, s: a swing that reaches the ball keeps its place inside the reach (quantile for quantile), turned onto a bell with middle -c0 + c1 x (the swing's steady miss + aim) and spread s, inches (x the hitter's launchK over the league's, so the Launch rating still tightens it), inside R. Misses don't change.   aim: inches by type (near()'s own weights), for hits only
#     R: ball and bat radius together. grip: the share of the sliding taken away (2/7: rolls off). q: the bounce back at 160 mph of closing speed, qs: what it gains for each mph less. spin: mph of surface for an inch of ride
#     at, per, up, own: the bat's angle: at 30 inches out front, a further inch, a foot of height over 2.55, a mph over the hitter's usual. (BAT.launchSd is its spread.) back: our contact is read this many inches too far out. deep: by type (FF SI FC SL ST CU CH FS), inches deeper a foot of height, MLB's own less ours
#     mu, mo, fu, fo, w, hv: the chance a ball stays in front (the lines apart): 1 near the centre, falling to fu (under the ball) and fo (over it) past mu and mo of R, over a width w; the window moves hv for each 10 mph over 88
#     off: the size of the collision's own loss off centre (1: as it says; near.loss by type on it). top: most exit speed x this. sx: the share of R at which the sideways noise is whole
#   Off with it: launchK, launchCurve, launchCurveUnder, launchPow, offCore, costLA, heightLA, attack, TYPE.lift, near.lift, near.loss, near.core, depthLA, climb, offLoss, offPow, offUnder, chaseOff, foulLoss, launchBase, foulBack, foulPow, foulRef, fairShare, timeFoul, rollOver.
import sys
C=sys.argv[1]; p=f'{C}/js/core/pitch.js'; j=open(p).read()
def ed(a,b,n=1):
    global j; assert j.count(a)==n,(j.count(a),a[:90]); j=j.replace(a,b)
ed("  function resolve(g, pitch, swing) {","""  // 4b15c: one collision. x: the ball's centre over the bat's, share of their radii (+ bat under). Launch, exit speed, surface spin.
  function collide(H, x, vb, va, down, up, spin) {
    const D = Math.PI / 180, c = Math.sqrt(1 - x * x), bx = -vb * Math.cos(down * D), bz = -vb * Math.sin(down * D), ax = va * Math.cos(up * D), az = va * Math.sin(up * D);
    const bn = bx * c + bz * x, bt = -bx * x + bz * c, an = ax * c + az * x, at = -ax * x + az * c, w = Math.max(0, an - bn), slip = H.grip * (at - bt - spin), vn = bn + (1 + H.q + H.qs * (160 - w)) * w, vt = bt + slip;
    const ox = vn * c - vt * x, oz = vn * x + vt * c; let la = Math.atan2(oz, ox) / D; if (x < 0 && la > 90) la -= 360; if (x > 0 && la < -90) la += 360;
    return { la: la, ev: Math.hypot(ox, oz), spin: spin + 2.5 * slip };
  }
  // Where a ball that is hit is met (share of the radii, + under).
  function place(H, w, pitch, off, mean, sd, radius) {
    const L = B3.league, up = mean > 0, F = (v, m, s) => up ? L.pnorm(-(v - m) / s) : L.pnorm((v - m) / s), a = F(-radius, mean, sd), b = F(radius, mean, sd), m = -H.c0 + H.c1 * (mean + near(w, pitch, 'aim')), sH = H.s * w.b.bat.launchK / T().BAT.launchK, A = L.pnorm((-H.R - m) / sH), Z = L.pnorm((H.R - m) / sH);
    let q = Math.abs(b - a) < 1e-9 ? 0.5 : clamp((F(off, mean, sd) - a) / (b - a), 0, 1);
    return clamp(-(m + sH * L.qnorm(clamp(A + q * (Z - A), 1e-9, 1 - 1e-9))) / H.R, -0.99, 0.99);
  }
  function resolve(g, pitch, swing) {""")
ed("    const foul = Math.abs(offC) > core;","""    const HT = S.hit, xh = HT ? place(HT, w, pitch, whole ? offC : off, e.mean, e.sd * ef, radius) : 0, wh = HT ? xh + HT.hv * (pitch.speed - 88) / 10 : 0;
    const foul = HT ? !r.chance(xh > 0 ? HT.fu + (1 - HT.fu) / (1 + Math.exp((wh - HT.mu) / HT.w)) : HT.fo + (1 - HT.fo) / (1 + Math.exp((HT.mo - wh) / HT.w))) : Math.abs(offC) > core;""")
ed("    const u = offQ / fair;","    const u = HT ? -xh / HT.sx : offQ / fair;")
ed("    const top = along * (S.collision","    const top = (HT ? HT.top : 1) * along * (S.collision")
ed("    const lossOff = Math.min(0.9, (foul","    const dH0 = HT ? depthOf(tm) : null, dH = dH0 === null ? 30 : dH0 - HT.back - HT.deep['FF SI FC SL ST CU CH FS'.split(' ').indexOf(pitch.type)] * clamp(pitch.z - 2.4, -1.2, 1.2);\n    const upH = HT ? HT.at + HT.per * (dH - 30) + HT.up * (pitch.z - 2.55) + HT.own * clamp(dv, -16, 8) + S.pathLA * (w.b.bat.swingPath || 0) + (S.loft ? (w.b.bat.loft || 0) * S.loft[0] : 0) - (pitch.shape || 0) + r.normal(0, w.b.bat.launchSd) : 0;\n    const hh = HT ? collide(HT, xh, 0.915 * pitch.speed, bat, -pitch.vaa, upH, HT.spin * pitch.vz) : null, h0 = HT ? collide(HT, 0, 0.915 * pitch.speed, bat, -pitch.vaa, upH, HT.spin * pitch.vz) : null;\n    const lossOff = HT ? Math.min(0.95, sq * HT.off * Math.exp(near(w, pitch, 'loss')) * Math.max(0, 1 - hh.ev / h0.ev)) : Math.min(0.9, (foul")
ed("const barErr = B.perFt * inside + B.perMs * tB + nBar;","const barErr = B.perFt * inside + B.perMs * tB + nBar; ")
ed("      const roll = RO && depth !== null ?","      const roll = RO && !HT && depth !== null ?")
ed("    const lift = -w.b.bat.launchK","    const lift = HT ? hh.la - upH : -w.b.bat.launchK")
ed("    const la = S.attack +","    const la = HT ? clamp(hh.la, -89, 89) : S.attack +")
ed("byTime = depth !== null && S.depthLine ? -S.depthLine.per * (depth - S.depthLine.at)","byTime = depth !== null && S.depthLine ? -S.depthLine.per * ((HT ? dH + HT.back : depth) - S.depthLine.at)")
ed("S.sprayLA * clamp(lift, 0, S.sprayCap) + S.sprayTop * clamp(lift, -S.sprayCap, 0)","S.sprayLA * clamp(lift + (HT ? 1 : 0), 0, S.sprayCap) + S.sprayTop * clamp(lift + (HT ? 1 : 0), -S.sprayCap, 0)")
ed("    B3.d12[21] = -w.b.bat.launchK","    B3.d12[21] = HT ? hh.la - upH : -w.b.bat.launchK")
ed("    if (foul) { out.r = 'F';","    const tip = HT && Math.abs(hh.la) >= 90; if (HT) (B3.s16 = B3.s16 || []).push(B3.s9 ? B3.s9.length / 18 : 0, foul || tip ? 1 : 0, xh, hh.la, upH, hh.spin, dH, pitch.z);\n    if (foul || tip) { out.r = 'F';")
open(p,'w').write(j); t=f'{C}/js/core/tune.js'; s=open(t).read(); a="    depthBat: null, offInches: null,"; assert s.count(a)==1; open(t,'w').write(s.replace(a,"    hit: null, // 4b15c\n"+a))
# CPU.swing.seen: null, or { per, at }: a hitter judges a pitch per feet higher for each degree it falls steeper than at (item 6: hitters lay off high slow pitches and go after low ones).
j=open(p).read(); a="return { x: x, z: z, edge: roundEdge(x, z, C.eyeRound)"; assert j.count(a)==1; open(p,'w').write(j.replace(a,"return { x: x, z: z, edge: roundEdge(x, z + (C.seen ? C.seen.per * (-pitch.vaa - C.seen.at) : 0), C.eyeRound)"))
s=open(t).read(); a="      eyeOut: 0.097,"; assert s.count(a)==1; open(t,'w').write(s.replace(a,"      seen: null, // 4b15c\n"+a))
