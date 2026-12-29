# 7b2h9: one more word for the scratch copy (after ../r24-07b2h8/word8.py): who takes a ball two could have. None given: today's code to the digit.   python3 -I word9.py COPY/js/core/ball.js
#   BALL.way.who: 'fine' the same moment (one sample, .05 s) goes to the one with more to spare, not to the first in GLOVES; 'play' whoever's throw (glove to release, the run's cost) would be at first soonest;
#     'back' a pitcher or catcher yields to a corner man who gets there within BALL.way.wait seconds of him
#     'cut' (after the first reading) today's, but a pitcher or catcher leaves it to third if he would have it within wait3 seconds after, to first within wait1
#   BALL.way.third: { near: ft, late: s, pace: share, per: [right, left] }   the third baseman's start that much nearer home, his first step later (minus: earlier), his legs times pace; per: feet nearer for each ft/s the batter runs above 27.5 (the tosser gives B3.see66 v and L)
#   B3.see66.can: the first point each of the six could have it, [seconds, x, y, seconds to spare]
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("    let best = null, near = null;\n    for (const pos of GLOVES) {","    let best = null, near = null; const can = B3.see66 ? (B3.see66.can = {}) : {}, rule = W.who; let bs = 0;\n    for (const pos of GLOVES) {")
r("          const lag = pos === 'P' && W.yield || 0; if (!best || q[0] + lag < best.t + (best.fd.pos === 'P' && W.yield || 0)) best = { fd: fd, t: q[0], p: [q[1], q[2]], k: j, dive: false };\n          break;","""          can[pos] = [q[0], q[1], q[2], q[0] - reachT(D[pos], [q[1], q[2]]), j];
          let sc = q[0] + (pos === 'P' && W.yield || 0);
          if (rule === 'fine') sc = q[0] - 1e-3 * can[pos][3];
          else if (rule === 'play') { const f = D[pos], d1 = dist([q[1], q[2]], base(1)); sc = q[0] + (d1 < 22 ? d1 / f.speed : f.xfer + B.onRun * Math.min(B.onRunCap, Math.max(0, dist(f.at, [q[1], q[2]]) - B.glove - B.onRunFree)) + throwTime(d1, f.arm)); }
          else if (rule === 'back') sc = q[0] + (pos === 'P' || pos === 'C' ? W.wait : 0);
          if (!best || sc < bs) { best = { fd: fd, t: q[0], p: [q[1], q[2]], k: j, dive: false }; bs = sc; }
          break;""")
r("    if (best) return best;\n    // One that stops","""    if (best && rule === 'cut' && (best.fd.pos === 'P' || best.fd.pos === 'C')) {
      let to = null; for (const z of ['3B', '1B']) { const w = z === '3B' ? W.wait3 : W.wait1; if (can[z] && w !== undefined && z !== not && can[z][0] - best.t <= w && (!to || can[z][0] < can[to][0])) to = z; }
      if (to) best = { fd: after(D[to]), t: can[to][0], p: [can[to][1], can[to][2]], k: can[to][4], dive: false };
    }
    if (best) return best;\n    // One that stops""")
r("      // Outfielders run at their own top speed, MLB's (BALL.legs, state.md 515), better","""      const T9 = pos === '3B' && B.way && B.way.third;
      if (T9) { const m = len(out[pos].at[0], out[pos].at[1]), k = (m - (T9.near || 0) - (T9.per && B3.see66 && B3.see66.v ? T9.per[B3.see66.L ? 1 : 0] * (B3.see66.v - T().RUN.speed) : 0)) / m; out[pos].at = [out[pos].at[0] * k, out[pos].at[1] * k]; out[pos].react += T9.late || 0; out[pos].speed *= T9.pace || 1; }
      // Outfielders run at their own top speed, MLB's (BALL.legs, state.md 515), better""")
open(p,'w').write(s)
