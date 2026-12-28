// 7b2h4 (565): one flight after another through two copies of the engine: the widest gap in time, place and height, and how many paths are the same to the digit.   node same.js COPY-A ARM-A.json COPY-B ARM-B.json [BALLS=20000]
'use strict'; const fs = require('fs'), path = require('path'), [ca, aa, cb, ab, N] = process.argv.slice(2);
const load = (c, a) => { const B3 = require(path.resolve(c, 'tools/lib/load.js')).loadCore(), J = JSON.parse(fs.readFileSync(a, 'utf8')); for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; } return B3; };
const A = load(ca, aa), B = load(cb, ab), r = A.rng.create('same'), n = +(N || 20000), P = A.teams.list.length; let same = 0, worst = 0, len = 0;
for (let i = 0; i < n; i++) {
  const c = { ev: 40 + 80 * r.next(), la: -80 + 130 * r.next(), sp: -44 + 88 * r.next(), L: r.next() < 0.5, aa: 9 + r.normal(0, 6), spinZ: r.normal(0, 1), cutZ: r.normal(0, 1), dragZ: r.normal(0, 1), airZ: r.normal(0, 1) }; c.pull = c.L ? c.sp : -c.sp;
  const f = A.ball.flight(Object.assign({}, c), A.teams.list[i % P].park).pts, g = B.ball.flight(Object.assign({}, c), B.teams.list[i % P].park).pts;
  if (JSON.stringify(f) === JSON.stringify(g)) same++; if (f.length !== g.length) len++; for (let k = 0; k < Math.min(f.length, g.length); k++) for (let j = 0; j < 5; j++) worst = Math.max(worst, Math.abs(f[k][j] - g[k][j]));
}
console.log(n + ' balls: the same to the digit ' + same + '; other length ' + len + '; widest gap ' + worst.toExponential(1));
