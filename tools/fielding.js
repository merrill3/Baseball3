// Measures the fielding table WAR's fielding runs read (M2 step 2.3, Session 39; js/core/war.js, B3.war.FIELD): for each
// bin of balls in play (12 spray sectors x 4 batted-ball types x 3 exit-speed tiers; home runs left out), the share turned
// into outs, each position's share of those outs, and the run value of a ball not turned into an out against an out.
// Plays a league's season days (parks, rest, injuries) and prints the table to paste into war.js. Re-measure after a change
// to the physics or the fielding. Checks nothing.
//   node tools/fielding.js [--seed=1] [--days=120]
'use strict';
const { loadCore } = require('./lib/load');
const B3 = loadCore();
const arg = (k, d) => { const a = process.argv.find((x) => x.startsWith('--' + k + '=')); return a ? a.split('=')[1] : d; };
const seed = arg('seed', '1'), days = +arg('days', 120);

const FIELDERS = B3.data.FIELDERS;
const nb = B3.war.FIELD.bins;
const acc = [];
for (let i = 0; i < nb; i++) acc.push({ n: 0, outs: 0, by: {}, rv: 0, k: 0 });
const sim = B3.game.sim;
let games = 0;
B3.game.sim = function (opts) {
  const g = sim(opts);
  games++;
  for (const x of B3.war.balls(g)) {
    const a = acc[x.bin];
    a.n++;
    if (x.out) { a.outs++; a.by[x.fl] = (a.by[x.fl] || 0) + 1; } else { a.rv += x.rv; a.k++; }
  }
  return g;
};
const L = B3.league.create(seed);
const S = B3.season.create(L);
const t0 = Date.now();
B3.season.sim(L, S, { days: days });
const RVO = B3.season.RV.end.out;
const rows = acc.map((a) => {
  const p = a.n ? a.outs / a.n : 0;
  const share = FIELDERS.map((f) => (a.outs ? Math.round(1000 * (a.by[f] || 0) / a.outs) / 1000 : 0));
  const rv = a.k ? a.rv / a.k - RVO : 0.75;
  return [a.n, Math.round(1000 * p) / 1000, Math.round(1000 * rv) / 1000, share];
});
console.log('// ' + games + ' games, league ' + seed + ', ' + days + ' days, ' + ((Date.now() - t0) / 1000).toFixed(0) + ' s');
console.log('table: [' + rows.map((r) => JSON.stringify(r.slice(1))).join(',') + ']');
console.log('// balls a bin: min ' + Math.min.apply(null, rows.map((r) => r[0])) + ', median ' + rows.map((r) => r[0]).sort((a, b) => a - b)[72]);
