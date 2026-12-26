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
