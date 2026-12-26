// Why does +10 Contact hardly raise the average? One lineup at each level of a rating, the same plate appearances and random numbers; the results by part, and the first pitch of each plate appearance that comes out differently (state.md 517d).
//   node contactwhy.js RATING LEVEL GAMES OUT.json     (everybody else 50; level 50 is the base)
'use strict'; const path = require('path'), fs = require('fs'), R = path.resolve(__dirname, '../../../..'), [key, lv, games, out] = process.argv.slice(2);
const B3 = require(R + '/tools/lib/load').loadCore(), V = require(R + '/tools/lib/value'); let G = null; const c0 = B3.game.create; B3.game.create = function () { return (G = c0.apply(this, arguments)); };
const s = V.sample(B3, +games, 7), rows = [], C = {};
const m = V.measure(B3, s, +lv === 50 ? null : (p, k) => { if (k === 'hitter') p.ratings[key] = +lv; }, { seed: 7, onPA: (n, pa, x, v) => {
  const P = G.log.filter((e) => e.e === 'pitch').map((e) => [e.r, e.c, e.ev === undefined ? null : e.ev, e.la === undefined ? null : e.la, e.sp === undefined ? null : e.sp, e.x, e.z, e.t, e.bat === undefined ? null : e.bat]);
  rows.push([pa ? pa.res : null, +v.toFixed(4), P]); } });
fs.writeFileSync(out, JSON.stringify({ key, lv: +lv, pa: s.paPerTeamGame, value: m.value, counts: m.counts, rows }));
console.log(key, lv, rows.length, JSON.stringify(m.counts).slice(0, 200));
