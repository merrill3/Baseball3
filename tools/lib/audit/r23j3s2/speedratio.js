// R2.3j3s2 fix (4): the ball Speed test's ratio (flat / adapted infield-hit effect, 31 against 23 ft/s) on
// 20 contact sets, j3s's measure 2 (tools/lib/audit/r23j3s/speed-rule.md): the test's own method, 120 games
// a set, seed strings 'ball contacts K n' (K = 1..20), plus the test's own set ('ball contacts n').
// The fielding game is the test's ('ball test'). Usage: node speedratio.js [ROOT] > out.txt
// ROOT: a repo checkout whose js/ is measured (default: this checkout).
'use strict';
const path = require('path');
const ROOT = path.resolve(process.argv[2] || path.join(__dirname, '../../../..'));
const { loadCore } = require(path.join(ROOT, 'tools/lib/load'));
const { pair } = require(path.join(ROOT, 'tools/lib/testteams'));
const INFIELD = ['P', 'C', '1B', '2B', '3B', 'SS'];

function contacts(prefix) {
  const B3 = loadCore();
  const out = [];
  const inPlay = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c, steal) { out.push({ ev: c.ev, la: c.la, sp: c.sp, pull: c.pull }); return inPlay(g, c, steal); };
  for (let n = 0; n < 120; n++) B3.game.sim(Object.assign(pair(), { type: 'regular', rng: B3.rng.create(prefix + n) }));
  return out.filter((c) => Math.abs(c.sp) <= 45 && c.la < 10);
}
// The test's setup(), with run speed on AWY-CF and an optional adapt.
function ifh(list, speed, adapt) {
  const B3 = loadCore();
  if (adapt != null) B3.tune.BALL.adapt = adapt;
  const t = pair();
  t.away.players['AWY-CF'].sim = { run: { speed: speed } };
  const g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create('ball test') }));
  let n = 0;
  for (const c of list) {
    g.outs = 0; g.bases = [null, null, null];
    const p = B3.ball.inPlay(g, c, null);
    if (p.code === '1B' && INFIELD.indexOf(p.fielder) >= 0) n++;
  }
  return n / list.length;
}
function one(prefix) {
  const list = contacts(prefix);
  const ad = ifh(list, 31) - ifh(list, 23);
  const fl = ifh(list, 31, 0) - ifh(list, 23, 0);
  return { prefix, n: list.length, adapted: ad, flat: fl, ratio: fl / ad };
}
const own = one('ball contacts ');
const sets = [];
for (let k = 1; k <= 20; k++) sets.push(one('ball contacts ' + k + ' '));
const r = sets.map((s) => s.ratio);
const mean = r.reduce((a, b) => a + b, 0) / r.length;
const sd = Math.sqrt(r.reduce((a, b) => a + (b - mean) * (b - mean), 0) / (r.length - 1));
const se = sd / Math.sqrt(r.length);
console.log('root ' + ROOT + '  BALL.adapt ' + loadCore().tune.BALL.adapt);
console.log('set\tgrounders\tadapted\tflat\tratio');
for (const s of [own].concat(sets)) console.log(JSON.stringify(s.prefix) + '\t' + s.n + '\t' + s.adapted.toFixed(4) + '\t' + s.flat.toFixed(4) + '\t' + s.ratio.toFixed(3));
console.log('20 sets: mean ' + mean.toFixed(3) + ', SD ' + sd.toFixed(3) + ', SE ' + se.toFixed(3) + ', mean - 2 SE ' + (mean - 2 * se).toFixed(3));
console.log('the test\'s own set: ratio ' + own.ratio.toFixed(3));
