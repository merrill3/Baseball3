#!/bin/sh
# 7b2h (553): a scratch copy of the engine whose ball on the ground follows BALL.gp (null: the game's own). Nothing in js/ changes.   sh ground.sh COPY   (7b2f2b's copy.sh first; ONTO=1: patch a copy that is already there, a season copy)
set -e; cd "$(dirname "$0")"; [ -n "$ONTO" ] || sh ../r24-07b2f2b/copy.sh $1
python3 -I - $1/js/core/ball.js $1/js/core/tune.js <<'P'
import sys
def put(p,L):
    s=open(p).read()
    for a,b in L: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
put(sys.argv[2],[("    bounceUp: 0.33, ","    gp: null,\n    bounceUp: 0.33, ")])
put(sys.argv[1],[
("  function flight(c, park) {\n","""  // gp (553): { spin: 0 forgotten at each bounce, 1 carried; k: x the spin off the bat; at: the zones' edges in feet from home ([13, 100, 150]), S: one more than at, each { e: [level, per ft/s, least], mu, ex, c, a, b } }
  const gpZone = (P, r) => { let i = 0; while (i < P.at.length && r > P.at[i]) i++; return P.S[i]; }, RIM = 0.121;
  function gpBounce(P, r, vr, vh, rim) { // vh: downward speed, +
    const z = gpZone(P, r), e = Math.max(z.e[2], z.e[0] - z.e[1] * vh), w = P.spin ? rim : 0, slip = vr - w, grip = 2 / 7 * (1 + z.ex) * Math.abs(slip), slide = z.mu * (1 + e) * vh, d = Math.sign(slip) * Math.min(grip, slide);
    return [vr - d - Math.min(z.c * (1 + e) * vh, Math.abs(vr) * 0.5) * Math.sign(vr), vh * e, w + 2.5 * d];
  }
  function flight(c, park) {
"""),
("    const pts = [[0, 0, 0, h, 0]];","    const GP = B.gp; let rim = GP ? GP.k * Math.max(-6000, Math.min(GP.cap || 9000, GP.off[0] + GP.off[1] * c.la + GP.off[2] * (c.aa === undefined ? 4 + 0.3 * c.la : c.aa) + GP.off[3] * c.ev)) * 2 * Math.PI / 60 * RIM : 0;\n    const pts = [[0, 0, 0, h, 0]];"),
("        vh = -vh * B.bounceUp; vr *= kept;","        if (GP && !(grass && first)) { const o = gpBounce(GP, r, vr, Math.abs(vh), wall ? 0 : rim); vr = o[0]; vh = o[1]; rim = o[2]; }\n        else { if (GP) rim += 2.5 * vr * (1 - kept); vh = -vh * B.bounceUp; vr *= kept; }"),
("      const put = (u) => { const d = run(u);","""      if (GP) { // rolled out in steps of .01 s: loss a + b v + the air's drag, by the zone it is in
        const R0 = len(x0, y0), ds = [0]; let v1 = v0, d1 = 0;
        while (v1 > 0.3 && ds.length < 3000) { const z = gpZone(GP, sg > 0 ? R0 + d1 : R0), n = Math.max(0, v1 - (z.a + z.b * v1 + (z.air === 0 ? 0 : drag) * v1 * v1) * 0.01); d1 += (v1 + n) / 2 * 0.01; v1 = n; ds.push(d1); }
        tEnd = (ds.length - 1) * 0.01; run = (u) => { const q = Math.max(0, Math.min(ds.length - 1, u / 0.01)), j = Math.floor(q); return j >= ds.length - 1 ? d1 : ds[j] + (q - j) * (ds[j + 1] - ds[j]); };
      }
      const put = (u) => { const d = run(u);"""),
])
P
