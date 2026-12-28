// 7b2h6 (602): balls through the game's own flight (js/core/ball.js), base g4. In: f32 rows of 10: speed, launch, where it comes down (degrees, + the pull side), left-handed, climb, four draws (spin, cut, drag, air), elevation of the park it was hit in.
// Each ball is aimed, with its own draws, to come down at that direction. Out, 16 a row: landing with no wall (ft), direction, time; feet and direction where it falls through 5 ft; the start; homers in PARKS of our parks drawn at random (Montreal out), their fence's distance (mean); then homer, height over the wall's top and fence of the first park, its index; top height; spare.
//   node fly.js IN OUT PART PARTS   [LEVERS='{"BALL.drag":..}' MUL='{"BALL.drag":1.01}' AIM=0 (take the direction as the start) PARKS=4 SEED=1]
const fs = require('fs'), path = require('path'), R = path.resolve(__dirname, '../../../..'), B3 = require(R + '/tools/lib/load.js').loadCore(), T = B3.tune;
const put = (k, f) => { const p = k.split('.'), z = p.pop(); let o = T; for (const x of p) o = o[x]; if (o[z] === undefined && k.split('.').length > 2) throw new Error(k); o[z] = f(o[z]); };
const arm = JSON.parse(fs.readFileSync(path.join(__dirname, '../r24-07b2h4/arms/g4.json'))); for (const k in arm) if (/^BALL\.(low|share|dragSd|bend\.sd|drag)$/.test(k)) put(k, () => arm[k]);
const L = JSON.parse(process.env.LEVERS || '{}'), M = JSON.parse(process.env.MUL || '{}'); for (const k in L) put(k, () => L[k]); for (const k in M) put(k, (v) => v * M[k]);
const [, , fin, fout, part, parts] = process.argv, b = fs.readFileSync(fin), I = new Float32Array(b.buffer, b.byteOffset, b.length / 4), W = 10, N = I.length / W, a0 = Math.floor(N * part / parts), a1 = Math.floor(N * (+part + 1) / parts), O = new Float32Array(16 * (a1 - a0));
const parks = B3.teams.list.filter((t) => !/MTL/.test(t.id)).map((t) => t.park), AIRS = process.env.AIR === 'own' /* own: our parks, in the air of the park the ball was hit in */, P = +(process.env.PARKS || 4), aim = process.env.AIM !== '0', f0 = B3.data.fenceAt, n0 = B3.data.fenceNearest; if (parks.length !== 29) throw new Error('parks ' + parks.length);
let s = (+(process.env.SEED || 1) * 7919 + +part * 104729 + 1) >>> 0; const rnd = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
const deg = (x, y) => Math.atan2(x, y) * 180 / Math.PI;
for (let i = a0; i < a1; i++) {
  const q = I.subarray(i * W, i * W + W), lh = q[3] > 0, sg = lh ? 1 : -1, c = { ev: q[0], la: q[1], L: lh, aa: q[4], spinZ: q[5], cutZ: q[6], dragZ: q[7], airZ: q[8] }, go = (st, pk) => { c.pull = st; c.sp = st * sg; return B3.ball.flight(c, pk); };
  const pk0 = { elevation: q[9] }; B3.data.fenceAt = () => 900; B3.data.fenceNearest = () => 890; let st = q[2], p, d;
  for (let k = 0; k < (aim ? 6 : 1); k++) { p = go(st, pk0); d = p.land ? deg(p.land.x, p.land.y) * sg : NaN; if (!aim || !(Math.abs(d - q[2]) > .02) || k === 5) break; st -= .9 * (d - q[2]); }
  let r5 = NaN, d5 = NaN, top = 0; if (p.land) { const z = p.pts; for (const u of z) if (u[3] > top && u[0] <= p.land.t) top = u[3]; let j = z.length - 1; while (j > 0 && (z[j][0] >= p.land.t || z[j][3] < 5)) j--; const e = z[j + 1] && z[j + 1][0] < p.land.t ? z[j + 1] : [p.land.t, p.land.x, p.land.y, 0], w = (z[j][3] - 5) / (z[j][3] - e[3]), x = z[j][1] + w * (e[1] - z[j][1]), y = z[j][2] + w * (e[2] - z[j][2]); r5 = Math.hypot(x, y); d5 = deg(x, y) * sg; }
  B3.data.fenceAt = f0; B3.data.fenceNearest = n0; let hr = 0, fe = 0, h1 = 0, u1 = NaN, f1 = 0, k1 = 0;
  for (let k = 0; k < P; k++) { const j = Math.floor(rnd() * 29), g = go(st, AIRS ? Object.assign({}, parks[j], { elevation: q[9] }) : parks[j]), F = f0(Math.max(-45, Math.min(45, d * sg)), parks[j]); hr += g.hr ? 1 : 0; fe += F / P; if (!k) { h1 = g.hr ? 1 : 0; u1 = g.hr ? g.hr.h - B3.data.wallAt(deg(g.hr.x, g.hr.y), parks[j]) : -1; f1 = F; k1 = j; } }
  O.set(p.land ? [p.land.r, d, p.land.t, r5, d5, st, hr / P, fe, h1, u1, f1, k1, top, 0, 0, 0] : [NaN, NaN, NaN, NaN, NaN, st, 0, fe, 0, -1, f1, k1, 0, 0, 0, 0], 16 * (i - a0));
}
fs.writeFileSync(fout + '.' + part, Buffer.from(O.buffer));
