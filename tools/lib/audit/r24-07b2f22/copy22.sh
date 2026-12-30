#!/bin/sh
# 7b2f22 (691): a new scratch copy, after ../r24-07b2f20/copy20.sh, with levers, all off when left out (not a draw more).   sh copy22.sh /root/w/c20 /root/w/c22
# BALL.reach.P = { take, wide, late, early } (at most two in an arm): the pitcher's own rule for who has a ground ball (firstStop).
#   take: he has the ball if he can get there no more than this many seconds after another man; wide: he leaves a ball farther than this many feet to the side of the line from the plate through his spot;
#   late: his first step comes later by seconds drawn for each ball (exponential, this mean); early: his first step is this much sooner on every ball.
# BALL.misplay.P.fall (with P.at): his chance of losing time is at x e^(-fall x the seconds since contact when he has the ball), at every speed; P.slow and the infielders' slope are then not read.
# B3.KP22 (paper only, set by rec22.js, never by an arm): { k, n: 0 }: the first bounce keeps this share of the forward speed.
# BALL.nil: true: one more draw a ground ball, used for nothing (the null pair).
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("    let best = null, near = null;\n    for (const pos of GLOVES) {\n      if (not === pos) continue;\n      const fd = after(D[pos]), top","""    let best = null, near = null;
    const RP = B3.RP22 || B.reach && B.reach.P || null; let DP = D.P;
    if (RP && (RP.late || RP.early)) { if (RP.late && path.LZ === undefined) path.LZ = -Math.log(1 - g.rng.next()); DP = Object.assign({}, D.P, { react: Math.max(0, D.P.react - (RP.early || 0) + (RP.late ? RP.late * path.LZ : 0)) }); }
    const lagP = (W.yield || 0) - (RP && RP.take || 0);
    for (const pos of GLOVES) {
      if (not === pos) continue;
      const own0 = pos === 'P' ? DP : D[pos], fd = after(own0), top""")
sub("        if (pos === 'C' && r > 40) break;\n","        if (pos === 'C' && r > 40) break;\n        if (pos === 'P' && RP && RP.wide && Math.abs(p[1] * D.P.at[1] - p[2] * D.P.at[0]) > RP.wide * len(D.P.at[0], D.P.at[1])) continue;\n")
sub("const j = skip(D[pos], p, path, 0)","const j = skip(own0, p, path, 0)")
sub("if (fd !== D[pos]) { // BALL.after","if (fd !== own0) { // BALL.after")
sub("const own = p[0] - reachT(D[pos], [p[1], p[2]]);","const own = p[0] - reachT(own0, [p[1], p[2]]);")
sub("const lag = pos === 'P' && W.yield || 0; if (!best || q[0] + lag < best.t + (best.fd.pos === 'P' && W.yield || 0))","const lag = pos === 'P' ? lagP : 0; if (!best || q[0] + lag < best.t + (best.fd.pos === 'P' ? lagP : 0))")
sub("(SL !== undefined && c.ev < 60 ? SL :","(MY.fall !== undefined ? MY.at * Math.exp(-MY.fall * T0) : SL !== undefined && c.ev < 60 ? SL :")
sub("    B3.K666 = [3, stop.t, 0, 0, stop.dive ? 1 : 0];\n","    B3.K666 = [3, stop.t, 0, 0, stop.dive ? 1 : 0]; if (T().BALL.nil) g.rng.next();\n")
sub("    const on = vr - d - Math.sign(vr) * Math.min(loss * up * vh, Math.abs(vr) / 2), spun","    let on = vr - d - Math.sign(vr) * Math.min(loss * up * vh, Math.abs(vr) / 2); const KP = B3.KP22; if (KP && KP.n++ === 0) on = KP.k * vr; const spun")
open(p,'w').write(s)
P
grep -c 'RP22\|lagP\|MY.fall\|BALL.nil' $2/js/core/ball.js
