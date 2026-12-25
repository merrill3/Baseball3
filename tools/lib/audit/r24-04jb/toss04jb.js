// 4b18b's toss18b.js with the ball's own drag drawn (lever04jb.py).   node toss04jb.js COPY ARM.json CELL.json BALLS.f32 OUT.bip   (from the repo's root)
//   OUT: rows of 23: 1 if foul, ball.js's recorder (17), then feet from home and seconds of the pick-up, who (0 to 8), 2 dove / 1 infielder's stop / 0 hit, and the runs' time to first.
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, cell, inn, out] = process.argv.slice(2), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
process.env.BIP = '/dev/null'; const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), L = Object.assign({}, JSON.parse(fs.readFileSync(arm, 'utf8')), JSON.parse(cell), { 'BALL.fielded': true });
for (const k in L) { const p = k.split('.'), last = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; if (k !== 'BALL.fence' && !(last in o) && !(k in JSON.parse(fs.readFileSync(arm, 'utf8')))) throw new Error('no lever ' + k); o[last] = L[k]; }
const G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 4, bip = globalThis.__bip, O = new Float32Array(n * 23), A = fs.readFileSync(inn + '.aa'), t0 = Date.now();
for (let i = 0; i < n; i++) {
  const [ev, la, sp, l] = X.subarray(4 * i, 4 * i + 4), g = G[l]; if (process.env.PARKS) g.park = B3.teams.list[i % 30].park; g.bases = [null, null, null]; g.outs = 0; g.rng = B3.rng.create('t' + i); const z = [g.rng.normal(0, 1), g.rng.normal(0, 1)]; bip.length = 0; O[23 * i] = 1; B3.got18 = null;
  const p = B3.ball.inPlay(g, { dragZ: B3.rng.create('d' + i).normal(0, 1), ev, la, sp, pull: l ? sp : -sp, spinZ: z[0], airZ: z[1], aa: A.readFloatLE(4 * i), cutZ: B3.rng.create('c' + i).normal(0, 1) }, null); if (p.foul) continue;
  O[23 * i] = 0; for (let k = 0; k < 17; k++) O[23 * i + 1 + k] = bip[k]; const q = B3.got18; if (q) { O[23 * i + 18] = Math.hypot(q[0], q[1]); O[23 * i + 19] = q[2]; O[23 * i + 20] = PO.indexOf(q[3]); O[23 * i + 21] = q[4]; }
}
fs.writeFileSync(out, Buffer.from(O.buffer)); globalThis.__bip.length = 0; console.log(path.basename(out), n, 'balls', ((Date.now() - t0) / n).toFixed(3), 'ms each');
