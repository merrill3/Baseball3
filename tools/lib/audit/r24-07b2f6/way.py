# 7b2f6 (567): puts the candidates' words into a scratch copy (copy66.sh names them), and a hook, B3.see66: tb the batter's seconds to first, go the seconds his throw to first starts, how: 1 he stopped it, 2 knocked down, 3 an infielder picked it up past the infield, 4 nobody stopped it and it went through.
import sys
p=sys.argv[-1]; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
if '--tune' in sys.argv: r("    after: null,\n","    after: null,\n    way: null,\n"); open(p,'w').write(s); sys.exit()
# legs
r("  function reachT(fd, pt) {","""  function legT(fd, d) { // seconds to cover d feet by an exponential start (Newton)
    if (d <= 0) return 0;
    const k = fd.tau, v = fd.speed; let t = d / v + k * (1 - Math.exp(-d / (v * k))) * 0.8;
    for (let i = 0; i < 6; i++) t -= (v * (t - k * (1 - Math.exp(-t / k))) - d) / Math.max(1e-3, v * (1 - Math.exp(-t / k)));
    return t;
  }
  function reachT(fd, pt) { if (fd.tau) return fd.react + legT(fd, (dist(fd.at, pt) - T().BALL.glove) * sideways(fd, pt));""")
r("    return Math.max(0, dist(fd.at, pt) - T().BALL.glove - runDist(t - fd.react - wayT(fd, pt), fd.speed, 0) / sideways(fd, pt));","    const u = t - fd.react - wayT(fd, pt), run = fd.tau ? (u <= 0 ? 0 : fd.speed * (u - fd.tau * (1 - Math.exp(-u / fd.tau)))) : runDist(u, fd.speed, 0);\n    return Math.max(0, dist(fd.at, pt) - T().BALL.glove - run / sideways(fd, pt));")
r("    const A = T().BALL.after && T().BALL.after[fd.pos];\n    return A ? Object.assign({}, fd, { react: fd.react + A[0], side: A[1] }) : fd;","    const A = T().BALL.after && T().BALL.after[fd.pos], W = T().BALL.way, S = W && W.start && fd.pos !== 'P' && fd.pos !== 'C' ? { tau: W.start[0] } : null;\n    return A ? Object.assign({}, fd, { react: fd.react + A[0] + (S ? W.start[1] : 0), side: A[1] }, S) : fd;")
r("  function firstStop(g, path, D, not) {\n    const B = T().BALL;","  function firstStop(g, path, D, not) {\n    const B = T().BALL, W = B.way || {}, dive = W.dive !== undefined ? W.dive : B.diveReach;")
r("diveGap(D[pos], [p[1], p[2]], p[0])) <= B.diveReach) {","diveGap(D[pos], [p[1], p[2]], p[0])) <= dive) {")
# a foot aside counts by which way he goes: BALL.way.toFirst { POS: feet } takes the place of after's number on balls to the first-base side
r("    return q > 0 ? Math.sqrt(1 + (fd.side * fd.side - 1) * a * a / q) : 1;","    const s = a > 0 && fd.sideF ? fd.sideF : fd.side; return q > 0 ? Math.sqrt(1 + (s * s - 1) * a * a / q) : 1;")
r("side: A[1] }, S) : fd;","side: A[1] }, S, W && W.toFirst && W.toFirst[fd.pos] ? { sideF: W.toFirst[fd.pos] } : null) : fd;")
# where he takes it
r("          const j = first === null ? k : first, q = path.pts[j]; // whether","          let j = first === null ? k : first;\n          if (W.keep && pos !== 'P' && pos !== 'C' && B3.see66.la >= (W.keep[2] === undefined ? -91 : W.keep[2])) j = keepAt(path, D[pos], j, W.keep);\n          const q = path.pts[j]; // whether")
r("  function firstStop(g, path, D, not) {","""  // From the first point his legs allow (j) on: the first one with enough to spare, never past where the most is.
  function keepAt(path, fd, j, K) {
    const B = T().BALL; let most = -9; const sp = [];
    for (let k = j; k < path.pts.length; k++) {
      const p = path.pts[k]; if (p[4] > B.infield + 45) break;
      if (p[3] > B.fieldHeight) { sp.push(-9); continue; }
      const m = p[0] - reachT(fd, [p[1], p[2]]); sp.push(m); if (m > most) most = m;
      if (p[4] > dist(fd.at, [0, 0])) break; // no deeper than he stood
    }
    const want = Math.min(K[0], K[1] * most);
    for (let i = 0; i < sp.length; i++) if (sp[i] >= want) return j + i;
    return j;
  }
  function firstStop(g, path, D, not) {""")
# past the infield on his own legs
r("    const got = firstToBall(path, D, penalty, ground ? B.infield : 0);","    let E = D; if (ground && B.way && B.way.one) { E = {}; for (const z in D) E[z] = OUTF[z] ? D[z] : after(D[z]); }\n    const pen = ground && B.way && B.way.past ? Object.assign({}, penalty) : penalty; if (pen !== penalty) for (const z in D) if (!OUTF[z] && z !== 'P' && z !== 'C') pen[z] = (pen[z] || 0) + B.way.past;\n    const got = firstToBall(path, E, pen, ground ? B.infield : 0);\n    got.fd = D[got.fd.pos]; B3.see66.how = OUTF[got.fd.pos] ? 4 : 3;")
r("      if (missed === 1) return knocked(g, contact, D, off, S, path, stop.fd, stop.k);","      B3.see66.how = missed === 1 ? 2 : 1;\n      if (missed === 1) return knocked(g, contact, D, off, S, path, stop.fd, stop.k);")
r("  function playOut(g, contact, D, off, path, S) {","  function playOut(g, contact, D, off, path, S) {\n    B3.see66 = B3.see66 || {}; B3.see66.la = contact.la;")
# hands
r("    const ready = (b) => (b === 2","    const wy = B.way || {}, toF = [base(1)[0] - P0[0], base(1)[1] - P0[1]], mF = Math.max(1, len(toF[0], toF[1])), awayFt = -((Q0[0] - fd.at[0]) * toF[0] + (Q0[1] - fd.at[1]) * toF[1]) / mF;\n    const more = (b) => (fd.pos === 'P' || fd.pos === 'C' ? 0 : (b === 1 && wy.away ? wy.away * awayFt : 0) + (b === 1 && wy.turn ? wy.turn * -((Q0[0] - fd.at[0]) * fd.at[1] - (Q0[1] - fd.at[1]) * fd.at[0]) / len(fd.at[0], fd.at[1]) : 0) - (wy.hands || 0));\n    const ready0 = (b) => (b === 2")
r("    // When the ball can be at base b: thrown, or carried","    const ready = (b) => Math.max(up + 0.3, ready0(b) + more(b));\n    B3.see66 = B3.see66 || {}; B3.see66.tb = tb; B3.see66.go = ready(1) - hurry;\n    // When the ball can be at base b: thrown, or carried")
open(p,'w').write(s)
