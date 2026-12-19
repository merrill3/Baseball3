// R2.3j3s: the grounder mix behind the Speed shift (speed-rule.md measure 3): the contacts of N games (ball.test.js's method,
// seed strings 'ball contacts n'), on the engine of a repo: grounders' share of fair contacts, and by exit speed band.
//   node mix.js REPO [N]
'use strict';
const path = require('path'), repo = path.resolve(process.argv[2]), N = +(process.argv[3] || 600);
const B3 = require(path.join(repo, 'tools/lib/load')).loadCore(), { pair } = require(path.join(repo, 'tools/lib/testteams'));
const out = [], ip = B3.ball.inPlay;
B3.ball.inPlay = function (g, c, st) { out.push({ ev: c.ev, la: c.la, sp: c.sp }); return ip(g, c, st); };
for (let n = 0; n < N; n++) B3.game.sim(Object.assign(pair(), { type: 'regular', rng: B3.rng.create('ball contacts ' + n) }));
const fair = out.filter((c) => Math.abs(c.sp) <= 45), gb = fair.filter((c) => c.la < 10);
const band = (lo, hi) => gb.filter((c) => c.ev >= lo && c.ev < hi).length / fair.length;
console.log(JSON.stringify({ fair: fair.length, gbShare: gb.length / fair.length, gbEv: gb.reduce((a, c) => a + c.ev, 0) / gb.length,
  gbUnder70: band(0, 70), gb70to90: band(70, 90), gb90up: band(90, 200) }));
