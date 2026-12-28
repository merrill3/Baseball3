# 7b2f3: the candidates' switches in a scratch copy of the game (never js/ here).   python3 scratch.py /root/w/copy3
import sys; f=sys.argv[1]+'/js/core/ball.js'; s=open(f).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# CAP: after a hop by the grass's own rule the rim turns no faster than the ball goes (a ball that grips rolls; losing more than that is not friction turning it)
r("if (Q) rim += 2.5 * vr * (1 - kept); vh","if (Q) { const was = rim; rim += 2.5 * vr * (1 - kept); if (Q.cap && rim > vr * kept) rim = Math.max(was, vr * kept); } vh")
# LINE: a deeper line: he takes the first point he is at with that many seconds to spare (if there is none, as before)
r("  function firstToBall(path, D, penalty, minR) {\n","  function firstToBall(path, D, penalty, minR) {\n    if (T().BALL.line && !firstToBall.in) { firstToBall.in = 1; const p2 = Object.assign({}, penalty); for (const q in D) if (OUTF[q]) p2[q] = (p2[q] || 0) + T().BALL.line; const e = firstToBall(path, D, p2, minR); firstToBall.in = 0; if (e.k < path.pts.length - 1) return e; }\n")
# HOP1: a liner's first hop on the grass by the ground's own rule (hop1: the friction there; null: its own rule stays)
r("if (Q && !grass) { const o = hop(B,","if (Q && (!grass || Q.hop1)) { const o = hop(grass ? Object.assign({}, B, { bounceFric: Q.hop1 }) : B,")
open(f,'w').write(s)
s=open(f).read()
# SPOT: BALL.spot.of as [feet deep, feet across], one SD, in place of one number each way
r("      if (s) D[pos].at = [D[pos].at[0] + s * spread(g), D[pos].at[1] + s * spread(g)];","      if (Array.isArray(s)) { const a = s[0] * spread(g), b = s[1] * spread(g), p = D[pos].at, m = len(p[0], p[1]); D[pos].at = [p[0] + (a * p[0] + b * p[1]) / m, p[1] + (a * p[1] - b * p[0]) / m]; }\n      else if (s) D[pos].at = [D[pos].at[0] + s * spread(g), D[pos].at[1] + s * spread(g)];")
open(f,'w').write(s)
s=open(f).read()
# ALL: Q.level, seconds more on every throw of an outfielder that keeps the old clock (third, home); with pickTurn's own least and most raised by the same
r("    const ready = tp + B.gather + fd.xfer - (charged ? B.chargeGain : 0);","    const ready = tp + B.gather + fd.xfer - (charged ? B.chargeGain : 0) + (OUTF[fd.pos] && T().BALL.levelOF || 0);")
open(f,'w').write(s)
