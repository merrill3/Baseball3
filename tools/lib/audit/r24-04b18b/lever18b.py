# 4b18b's trial levers on 4b18m's copy, off until set (state.md 508).   python3 lever18b.py COPY      (after r24-04b18m/lever18.py)
#   BALL.coverFirst true: whoever gets to a base first covers it (506g), out of today's names (pitcher too at every base but third).
#   BALL.spotsOn: null, or { "0": {R,L}, "1": {R,L}, "27": {R,L} }: BALL.spots by runners (nobody, first only, any other), so the first baseman holds a runner (spotson.py). Set BALL.ofIn 0 with it.
#   BALL.hot: a hard ball isn't handled: the chance that a grounder or liner (launch under 25) an infielder reaches gets away from the player, at 80 mph over the ground at the glove; it grows with the ball's energy there (speed squared). BALL.hotPast (.5): the share that goes by to whoever is behind; the rest is knocked down, everyone safe, a hit.
#   BALL.still true: a grounder that stops in the infield before anyone reaches it is picked up by the first infielder there and played (today it is always a hit: infieldStop only looks for a fielder who beats the rolling ball to a point).
#   BALL.dive2: null, or { at, sd }: seconds an infielder may be late and still have an even chance with a dive, and how sharply that falls off (today .12 and .06). BALL.diveReach caps it in feet.
#   BALL.got: a test only: B3.got18 = where and when the ball was picked up, by whom, and whether it was an infielder's stop.
import sys
C=sys.argv[1]; p=f'{C}/js/core/ball.js'; j=open(p).read()
def ed(a,b,n=1):
    global j; assert j.count(a)==n,(j.count(a),a[:90]); j=j.replace(a,b)
ed("const order = { 1: ['1B', '2B', 'P'], 2: ['SS', '2B'], 3: ['3B', 'SS'], 4: ['C', 'P'] }[b];","""const order = { 1: ['1B', '2B', 'P'], 2: ['SS', '2B'], 3: ['3B', 'SS'], 4: ['C', 'P'] }[b];
    if (T().BALL.coverFirst) {
      let q = null;
      for (const pos of order) { if (busy.indexOf(pos) >= 0) continue; const fd = D[pos], t = toBase(fd, b) - fd.react * 0.5; if (!q || t < q.t) q = { fd: fd, t: t }; }
      if (q) return q;
    }""")
ed("const sp = T().BALL.spots && T().BALL.spots[bats === 'L' ? 'L' : 'R'][pos];","const on = T().BALL.spotsOn, sm = on ? on[!g.bases[1] && !g.bases[2] ? (g.bases[0] ? '1' : '0') : '27'] : T().BALL.spots, sp = sm && sm[bats === 'L' ? 'L' : 'R'][pos];")
ed("      if (stop && !penalty[stop.fd.pos]) {","      if (stop && !penalty[stop.fd.pos]) { B3.got18 = [stop.p[0], stop.p[1], stop.t, stop.fd.pos, stop.dive ? 2 : 1];")
ed("    const play = hit(g, contact, path, D, off, S, got, inAir && !ground, airMargin);","    B3.got18 = [got.p[0], got.p[1], got.t, got.fd.pos, 0];\n    const play = hit(g, contact, path, D, off, S, got, inAir && !ground, airMargin);")
ed("  function infieldStop(g, path, D) {","""  // Not handled (BALL.hot): 0 handled, 1 knocked down, 2 by him. The ball's speed over the ground just before the glove.
  function hot(g, path, k, fd) {
    const B = T().BALL; if (!B.hot || OUTF[fd.pos] || fd.pos === 'C') return 0;
    const a = path.pts[Math.max(0, k - 1)], b = path.pts[k], w = Math.hypot(b[1] - a[1], b[2] - a[2]) / Math.max(1e-6, b[0] - a[0]) / MPH;
    return g.rng.chance(Math.min(0.6, B.hot * w * w / 6400)) ? (g.rng.chance(B.hotPast) ? 2 : 1) : 0;
  }
  function knocked(g, c, D, off, S, path, fd, k) {
    const p = path.pts[k]; S.flight(path, p[0]); S.event(p[0], 'field', { pos: fd.pos });
    const pl = errorPlay(g, c, D, off, S, fd, p[0] + 1, [p[1], p[2]], bbType(c.la), 1); pl.code = '1B'; pl.batter = 1; B3.got18 = [p[1], p[2], p[0], fd.pos, 1]; return pl;
  }
  function infieldStop(g, path, D, not) {""")
ed("      const fd = D[pos];\n      for (let k = 1; k < path.pts.length; k++) {\n        const p = path.pts[k];\n        const r = p[4];","      const fd = D[pos]; if (not === pos) continue;\n      for (let k = 1; k < path.pts.length; k++) {\n        const p = path.pts[k];\n        const r = p[4];")
ed("        if (g.rng.chance(p)) {\n          const play = caughtBall(","        const hx = c18(contact) ? hot(g, path, best.k, best.fd) : 0; if (hx === 1 && p > 0.5) { const play = knocked(g, contact, D, off, S, path, best.fd, best.k); play.script = S.done(); return play; }\n        if (hx !== 2 && g.rng.chance(p)) {\n          const play = caughtBall(")
ed("  function inPlay0(","  function c18(c) { return c.la < 25; }\n  function inPlay0(")
ed("      const stop = infieldStop(g, path, D);","      let stop = infieldStop(g, path, D); const hx = stop && !penalty[stop.fd.pos] ? hot(g, path, stop.k, stop.fd) : 0;\n      if (hx === 1) { const play = knocked(g, contact, D, off, S, path, stop.fd, stop.k); play.script = S.done(); return play; }\n      if (hx === 2) { const by = stop.fd.pos; penalty[by] = 1.5; stop = infieldStop(g, path, D, by); }")
ed("near.m > -0.35 && g.rng.chance(logistic((near.m + 0.12) / 0.06))","near.m > (B.dive2 ? -B.dive2.at - 4 * B.dive2.sd : -0.35) && g.rng.chance(B.dive2 ? logistic((near.m + B.dive2.at) / B.dive2.sd) : logistic((near.m + 0.12) / 0.06))")
ed("    if (best) return best;\n    // A diving stop","    if (best) return best;\n    const e = path.pts[path.pts.length - 1];\n    if (B.still && path.fair && path.stop && !path.wall && e[4] <= B.infield) {\n      for (const pos of ['P', 'C', '1B', '2B', '3B', 'SS']) { if (not === pos || (pos === 'C' && e[4] > 40)) continue; const t = Math.max(e[0], reachT(D[pos], [e[1], e[2]])); if (!best || t < best.t) best = { fd: D[pos], t: t, p: [e[1], e[2]], k: path.pts.length - 1, dive: false }; }\n      return best;\n    }\n    // A diving stop")
open(p,'w').write(j); t=f'{C}/js/core/tune.js'; s=open(t).read(); a="    dt: 0.02,          // integration step"; assert s.count(a)==1; open(t,'w').write(s.replace(a,"    coverFirst: false, spotsOn: null, still: false, hot: 0, hotPast: 0.5, dive2: null, // 4b18b\n"+a))
