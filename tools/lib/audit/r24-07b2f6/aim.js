// 7b2f6 (567), 5d: only the aim of toss66.js: the way each of MLB's balls leaves the bat in the tosses. Rows of 3: index, sp, aa.   node aim.js COPY ARM IN OUT PART PARTS
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, inn, out, part, parts, draws] = process.argv.slice(2), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), J = JSON.parse(fs.existsSync(arm) ? fs.readFileSync(arm, 'utf8') : arm);
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
const G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 7, K = +(draws || 1), W = 28, D = 180 / Math.PI, P = B3.teams.list.filter((t) => t.city !== 'Montreal' && !(t.park.elevation > 5000)).map((t) => t.park), rows = [], B = B3.tune.BALL, T = B3.tune;
if (P.length !== 28) throw new Error('parks ' + P.length);
const V = T.RUN.speed * T.FLD.route, runT = (d) => { if (d <= 0) return 0; const da = V * V / (2 * B.accel); return d <= da ? Math.sqrt(2 * d / B.accel) : V / B.accel + (d - da) / V; }, at = (pts, r) => { for (let k = 1; k < pts.length; k++) if (pts[k][4] >= r) return pts[k]; return pts[pts.length - 1]; };
for (let i = +part; i < n; i += +parts) {
  const [ev, la, p, aa, L, bs, far] = X.subarray(7 * i, 7 * i + 7), g = G[L]; let s = L ? p : -p; const c0 = { ev, la, sp: 0, pull: 0, L: !!L, aa, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 }, want = L ? p : -p;
  for (let k = 0; k < 4; k++) { c0.pull = s; c0.sp = L ? s : -s; const q = at(B3.ball.flight(c0).pts, far); s += 0.8 * (want - Math.atan2(q[1], q[2]) * D * (L ? 1 : -1)); }
  rows.push([i, L ? s : -s, aa]);
}
fs.writeFileSync(out, Buffer.from(Float32Array.from(rows.flat()).buffer));
