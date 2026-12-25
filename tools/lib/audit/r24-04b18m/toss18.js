// The same balls through the field for each setting: average fielders, bases empty, the same random numbers.   node toss18.js COPY ARM.json CELL.json BALLS.f32 OUT.bip       (from the repo's root; COPY with lever18.py; balls18.py makes the balls)
//   BALLS: float32 rows of speed, launch, direction off the bat (toward right), left-handed batter. OUT: rows of 18: 1 if foul, then ball.js's recorder (direction: where fielded).
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, cell, inn, out] = process.argv.slice(2);
process.env.BIP = '/dev/null'; const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), L = Object.assign({}, JSON.parse(fs.readFileSync(arm, 'utf8')), JSON.parse(cell), { 'BALL.fielded': true });
for (const k in L) { const p = k.split('.'), last = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; if (!(last in o) && !(k in JSON.parse(fs.readFileSync(arm, 'utf8')))) throw new Error('no lever ' + k); o[last] = L[k]; }
const G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 4, bip = globalThis.__bip, O = new Float32Array(n * 18), lines = B3.tune.BALL.lines, A = fs.existsSync(inn + '.aa') ? fs.readFileSync(inn + '.aa') : null, own = !!(B3.tune.BALL.bend && B3.tune.BALL.bend.W);
for (let i = 0; i < n; i++) {
  const [ev, la, sp, l] = X.subarray(4 * i, 4 * i + 4), g = G[l]; g.bases = [null, null, null]; g.outs = 0; g.rng = B3.rng.create('t' + i); const z = [g.rng.normal(0, 1), g.rng.normal(0, 1)]; bip.length = 0; O[18 * i] = 1;
  if (!lines && Math.abs(sp) > 45 && la < 10) continue; // called at the bat (pitch.js)
  const p = B3.ball.inPlay(g, { ev, la, sp, pull: l ? sp : -sp, spinZ: z[0], airZ: z[1], ...(own ? { aa: A.readFloatLE(4 * i), cutZ: B3.rng.create('c' + i).normal(0, 1) } : {}) }, null); if (!p.foul) { O[18 * i] = 0; for (let k = 0; k < 17; k++) O[18 * i + 1 + k] = bip[k]; }
}
fs.writeFileSync(out, Buffer.from(O.buffer)); globalThis.__bip.length = 0;
