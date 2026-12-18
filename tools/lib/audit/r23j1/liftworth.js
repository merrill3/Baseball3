// R2.3j1: the paired Lift worth at a point (tools/swingpath.js's measure, Swing Path +1 and -1 SD only, so half its time):
// (runs at +1 SD - runs at -1 SD) / (their mean-LA gap) x 4.7 deg (state.md 219 / 230's unit), and the Lift side alone (+1 against 0).
// B3_TWEAK / B3_J1 set the point (tweak.js). node liftworth.js [--games=2000] [--seed=1]
'use strict';
const { loadCore } = require('../../load');
const V = require('../../value');
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const games = parseInt(arg('games', '2000'), 10), seed = arg('seed', '1');
const B3 = loadCore();
const at = (p) => (pl, kind) => { if (kind === 'hitter') pl.sim = { bat: { swingPath: p, aggressiveness: 0 } }; };
const s = V.sample(B3, games, 'swingpath:' + seed, at(0));
const base = V.measure(B3, s, at(0)), up = V.measure(B3, s, at(1)), dn = V.measure(B3, s, at(-1));
const la = (m) => m.counts.la / m.counts.laN;
const worth = (up.value - dn.value) * 600 / (la(up) - la(dn)) * 4.7, side = (up.value - base.value) * 600 / (la(up) - la(base)) * 4.7;
console.log(JSON.stringify({ point: process.env.B3_J1 || '', seed, worth: Math.round(worth * 100) / 100, side: Math.round(side * 100) / 100,
  up: Math.round((up.value - base.value) * 60000) / 100, dn: Math.round((dn.value - base.value) * 60000) / 100, dLAup: Math.round((la(up) - la(base)) * 100) / 100, dLAdn: Math.round((la(dn) - la(base)) * 100) / 100 }));
