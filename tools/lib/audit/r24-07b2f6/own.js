// 7b2f6 (567), 5c: our seasons' own low balls, as recorded, through the tosses' field: is it the ball's make-up or the game around it?   node own.js COPY ARM.json SEASON.fly SEASON.ask OUT PART PARTS
//   OUT rows of 4: season row, through in the season (1), through in the toss (1), foul in the toss (1); MODE=spin, cut, all (new draws) or pull (pull taken as the direction)
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, fly, ask, out, part, parts] = process.argv.slice(2), who = fly.replace(/fly$/, 'who');
const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), J = JSON.parse(fs.readFileSync(arm, 'utf8'));
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
const F = (f) => { const b = fs.readFileSync(f); return new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); }, X = F(fly), W = F(who), A = F(ask), n = X.length / 24, G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], P = B3.teams.list.map((t) => t.park), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], BC = +(process.env.BCOL || 0), rows = [];
for (let i = +part; i < n; i += +parts) {
  const [ev, la, sp, pull, L, aa, spinZ, cutZ, dragZ, airZ, park, , foul] = X.subarray(24 * i, 24 * i + 24); if (foul || la >= 10 || park === 14) continue;
  const g = G[L ? 1 : 0], run = g.teams[g.half].lineup, bs = A[14 * i + BC] | 0; g.park = P[park]; g.bases = [0, 1, 2].map((k) => (bs >> k) & 1 ? { id: run[(g.teams[g.half].spot + 8 - k) % 9] } : null); g.outs = bs ? i % 3 : 0; g.rng = B3.rng.create('o' + i);
  const z = (k) => B3.rng.create(k + i).normal(0, 1), M = process.env.MODE || ''; let zz = [spinZ, cutZ, dragZ, airZ], pl = pull; if (M === 'spin') zz[0] = z('s'); if (M === 'cut') zz[1] = z('c'); if (M === 'all') zz = ['s', 'c', 'd', 'a'].map(z); if (M === 'pull') pl = L ? sp : -sp;
  const q = B3.ball.inPlay(g, { ev, la, sp, pull: pl, L: !!L, aa, spinZ: zz[0], cutZ: zz[1], dragZ: zz[2], airZ: zz[3] }, null); rows.push(i, W[8 * i] >= 6 ? 1 : 0, !q.foul && PO.indexOf(q.fielder) >= 6 ? 1 : 0, q.foul ? 1 : 0);
}
fs.writeFileSync(out, Buffer.from(Float32Array.from(rows).buffer));
