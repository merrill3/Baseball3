# Puts the levers of 4b25 into a copy of js/ (state.md 521). All off by default: the copy then plays js/ ball for ball.   python3 lever25.py COPY
import sys
C=sys.argv[1]+'/js/core/'
def sub(f,a,b):
    t=open(C+f).read(); assert t.count(a)==1,(f,t.count(a),a[:70]); open(C+f,'w').write(t.replace(a,b))
# 1. A batter who takes a base only because the throw goes elsewhere gets the hit without it (the scoring rule; MLB's data says "single").
sub('ball.js',"        if (!blocked && nb < target.pl.to && bAt(nb) < tb + 0.7) bTo = nb;","        if (!blocked && nb < target.pl.to && bAt(nb) < tb + 0.7) { if (B.onThrow) given = 1; bTo = nb; }")
sub('ball.js',"    let outT = null, outIdx = -1;\n    // R2.3r2","    let outT = null, outIdx = -1, given = 0; // given: bases the batter took on the throw\n    // R2.3r2")
sub('ball.js',"[err ? bTo - 1 : bTo]","[err ? bTo - 1 : bTo - given]")
# 2. An outfielder with time to spare doesn't catch every ball: miss.open[0] x min(1, seconds to spare / .3) x exp(-seconds to spare / miss.open[1]); at the wall miss.wall's two, blended in over BALL.legs.near feet.
sub('ball.js',"        const p = best.margin >= 0.35 ? 1 : logistic((best.margin - B.catchAt) / B.catchSd);\n        const missed","        const p = (best.margin >= 0.35 ? 1 : logistic((best.margin - B.catchAt) / B.catchSd)) * (B.miss && OUTF[best.fd.pos] ? 1 - unsure(best, path) : 1);\n        const missed")
sub('ball.js',"  // ---- Fielding the ball once it is on the ground ----","""  // The share of balls an outfielder misses with time to spare (BALL.miss, state.md 521): MLB's do, more at the wall.
  function unsure(best, path) {
    const M = T().BALL.miss, m = Math.max(0, best.margin), l = path.land, W = T().BALL.legs.near;
    const w = path.wall && !(l && l.t < path.wall.t) ? 1 : l ? Math.max(0, Math.min(1, 1 - (B3.data.fenceAt(dirOf(l.x, l.y), path.park) - l.r) / W)) : 0;
    return (1 - w) * M.open[0] * Math.min(1, m / 0.3) * Math.exp(-m / M.open[1]) + w * M.wall[0] * Math.exp(-m / M.wall[1]);
  }

  // ---- Fielding the ball once it is on the ground ----""")
sub('tune.js',"    wallReach: 10.5, ","    onThrow: 0,\n    miss: null, // { open: [share, seconds], wall: [share, seconds] }\n    wallReach: 10.5, ")
# 3. Past the infield a rolling ball slows by the grass (turf ft/s a second) and by the air (the game's own drag x its speed squared); inside it, rollDecel as before.
sub('ball.js',"      const put = (u) => { const d = v0 * u - a * u * u / 2; x = x0 + d * sx; y = y0 + d * sy; t = t0 + u; };","""      let run = (u) => v0 * u - a * u * u / 2, tEnd = tStop;
      if (B.turf && v0 > 0) {
        const r0 = len(x0, y0), out = Math.max(0, B.infield - r0), go = v0 * v0 - 2 * a * out; // out: feet of infield left to cross
        if (go > 0 && sg > 0) {
          const v1 = Math.sqrt(go), u1 = (v0 - v1) / a, w = Math.sqrt(B.turf * drag), q0 = Math.atan(v1 * Math.sqrt(drag / B.turf)), c0 = Math.cos(q0);
          tEnd = u1 + q0 / w; run = (u) => (u <= u1 ? v0 * u - a * u * u / 2 : out + Math.log(Math.cos(q0 - w * (u - u1)) / c0) / drag);
        }
      }
      const put = (u) => { const d = run(u); x = x0 + d * sx; y = y0 + d * sy; t = t0 + u; };""")
t=open(C+'ball.js').read(); i=t.index("      let u = 0, done = false;"); j=t.index("done = u >= tStop - 1e-9;",i); s=t[i:j+30].replace("Math.min(tStop,","Math.min(tEnd,").replace("u >= tStop","u >= tEnd"); open(C+'ball.js','w').write(t[:i]+s+t[j+30:])
sub('tune.js',"    onThrow: 0,","    onThrow: 0,\n    turf: 0,           // ft/s per second the outfield grass slows a rolling ball (0: rollDecel everywhere)")
# 4. An air ball's first bounce on the outfield grass slides with the grass's own friction (grassFric; 0: bounceFric as elsewhere), so a flat liner keeps more of its speed than a steep one.
sub('ball.js',"1 - B.bounceFric * (1 + B.bounceUp) * Math.abs(vh)","1 - (floor === B.grassOn && B.grassFric ? B.grassFric : B.bounceFric) * (1 + B.bounceUp) * Math.abs(vh)")
sub('tune.js',"    onThrow: 0,","    onThrow: 0,\n    grassFric: 0,      // friction of an air ball's first bounce on the outfield grass (0: bounceFric)")
# 5. A ball that touched the wall is live: nobody catches it after (520d's bug).
sub('ball.js',"      if (p[0] > landT + 1e-9) break;\n      if (h > top) continue;","      if (p[0] > landT + 1e-9 || (B.wallLive && path.wall && p[0] > path.wall.t + 1e-9)) break;\n      if (h > top) continue;")
sub('tune.js',"    onThrow: 0,","    onThrow: 0,\n    wallLive: 0,       // 1: a ball that touched the wall can't be caught any more")
