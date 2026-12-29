// 7b2x: seconds in the air for MLB's caught balls (not published: worked out by the arm's own flight). In: JSON [[ev, la, direction, feet from home]..]; out: seconds to that distance (or to the ground, if sooner).   LEVERS=.. node flight644.js COPY in.json out.json
const [C, I, O] = process.argv.slice(2), fs = require('fs'), path = require('path');
process.chdir(C); const G = require(path.join(C, 'tools/lib/load.js')).loadCore();
if (process.env.LEVERS) require(path.join(C, 'tools/lib/audit/r24arch/tweak.js'))(G);
fs.writeFileSync(O, JSON.stringify(JSON.parse(fs.readFileSync(I)).map(([ev, la, sp, d]) => {
  if (ev === null || la === null || d === null) return null; const p = G.ball.flight({ ev, la, sp }, undefined).pts; let q = p[0];
  for (const r of p) { if (r[4] >= d) { const u = (d - q[4]) / Math.max(1e-6, r[4] - q[4]); return q[0] + u * (r[0] - q[0]); } if (r[0] > 0 && r[3] <= 0.2) return r[0]; q = r; } return q[0]; })));
