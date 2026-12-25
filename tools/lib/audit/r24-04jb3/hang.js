// Where and when balls come down in an arm's flight, no draws: OUT rows of 6: landing feet, seconds to the ground, seconds and feet when 5 ft up on the way down, x, y.   node hang.js COPY ARM.json IN.f32 (ev la pull aa L; pull: where it must come down) OUT.f32
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, inn, out] = process.argv.slice(2), { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), B3 = loadCore(), J = JSON.parse(fs.readFileSync(arm));
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
B3.data.fenceAt = () => 1e6; const D = 180 / Math.PI, b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 5, O = new Float32Array(6 * n);
for (let i = 0; i < n; i++) { const [ev, la, p, aa, L] = X.subarray(5 * i, 5 * i + 5); let s = p, f; for (let k = 0; k < 4; k++) { f = B3.ball.flight({ ev, la, sp: L ? s : -s, pull: s, L: !!L, aa, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 }); if (!f.land) break; s += 0.7 * (p - Math.atan2(f.land.x, f.land.y) * D * (L ? 1 : -1)); }
  if (!f.land) continue; let q = f.pts[0]; for (const z of f.pts) { if (z[0] > f.land.t) break; if (z[3] >= 5) q = z; } O.set([f.land.r, f.land.t, q[0], q[4], f.land.x, f.land.y], 6 * i); }
fs.writeFileSync(out, Buffer.from(O.buffer));
