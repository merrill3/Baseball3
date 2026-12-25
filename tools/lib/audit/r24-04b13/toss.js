// MLB's own balls (or any table of balls) through a copy's flight and field: average fielders, bases empty, nobody out, each ball with a batter of its own side, the same random numbers for every setting.
//   node toss.js COPY LEVERS.json|none BALLS.f32 OUT.bip [START STEP] [SEEDTAG]      BALLS: float32 rows of speed, launch, direction, left-handed batter (balls.py). A ball leaves with the game's own draws of backspin and the day's air.
//   DIST=SCR/mlbd.f32: each air ball gets the backspin that lands it where MLB's ball did (within what the draw can do), so only the fielders differ.
//   OWN=SCR/own.f32: what a club knows of each ball's hitter (own13.py), for BALL.own.
//   OUT: float32 rows, as fieldlever.py's recorder, with the ball's row number in front. A foul ball writes -1.
'use strict'; const fs = require('fs'), path = require('path'), [copy, lev, inn, out, start, step, tag] = process.argv.slice(2);
process.env.BIP = '/dev/null'; const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), L = lev === 'none' ? {} : JSON.parse(fs.readFileSync(lev, 'utf8'));
for (const k in L) { const p = k.split('.'), last = p.pop(); let o = k.startsWith('FIELD.') ? B3.data : B3.tune; for (const x of p) o = o[x]; o[last] = L[k]; } if (B3.tune.moveClear) B3.tune.moveClear();
const OI = process.env.OWN ? fs.readFileSync(process.env.OWN) : null, OX = OI && new Float32Array(OI.buffer, OI.byteOffset, OI.length / 4);
const DI = process.env.DIST ? fs.readFileSync(process.env.DIST) : null, DX = DI && new Float32Array(DI.buffer, DI.byteOffset, DI.length / 4);
function solve(c, d) { let a = -2.5, b = 2.5; const at = (z) => { const f = B3.ball.flight(Object.assign({}, c, { spinZ: z, airZ: 0 })); return f.land ? f.land.r : 999; }; if (d <= at(a)) return a; if (d >= at(b)) return b; for (let k = 0; k < 7; k++) { const m = (a + b) / 2; if (at(m) < d) a = m; else b = m; } return (a + b) / 2; }
const G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 4, bip = globalThis.__bip, O = [], W = 17;
for (let i = +(start || 0); i < n; i += +(step || 1)) {
  const [ev, la, sp, l] = X.subarray(4 * i, 4 * i + 4), g = G[l]; g.bases = [null, null, null]; g.outs = 0; if (OX) g.ownDeg = [OX[2 * i], OX[2 * i + 1]]; g.rng = B3.rng.create((tag || 't') + i); const z = [g.rng.normal(0, 1), g.rng.normal(0, 1)]; bip.length = 0; if (DX && la >= 10 && DX[i] > 0) { z[0] = solve({ ev, la, sp, pull: l ? sp : -sp }, DX[i]); z[1] = 0; }
  B3.ball.inPlay(g, { ev, la, sp, pull: l ? sp : -sp, spinZ: z[0], airZ: z[1] }, null); O.push(i); for (let k = 0; k < W; k++) O.push(bip.length ? bip[k] : -1);
}
fs.writeFileSync(out, Buffer.from(Float32Array.from(O).buffer)); globalThis.__bip.length = 0;
