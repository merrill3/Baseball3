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
