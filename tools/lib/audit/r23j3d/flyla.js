// R2.3j3d (b): what a ball in the air is worth by launch angle, at each exit-speed band, on either cache: HR % and wOBA a ball in play
// (lift.js's weights) by LA band (5 degrees, 10-55) x EV band (90-95, 95-100, 100-105, 105+), and the share of each band hit to the pull
// side, center and opposite field (hc_x / hc_y as r23d4/flydir.js: pulled = 15+ degrees toward the batter's pull side). It shows how
// much a few more degrees cost a hard fly ball, which is where the paired split puts Lift's loss. node flyla.js CACHE [--json=FILE]
'use strict';
const fs = require('fs');
const cache = require('../cache');
const dir = process.argv[2];
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const W = { single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };
const LAB = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55], EVB = [90, 95, 100, 105, 999];
const fin = Number.isFinite;
(async () => {
  const has = cache.manifest(dir).columns.some((c) => c.name === 'spray'); // the engine's own spray when it has no hit coordinates
  const C = EVB.slice(0, -1).map(() => LAB.slice(0, -1).map(() => ({ n: 0, hr: 0, w: 0, pull: 0, opp: 0 })));
  await cache.each(dir, (r) => {
    if (!r.inplay || r.bunt || !fin(r.launch_angle) || !fin(r.launch_speed)) return;
    const la = r.launch_angle, ev = r.launch_speed;
    if (la < LAB[0] || la >= LAB[LAB.length - 1] || ev < EVB[0]) return;
    const i = EVB.findIndex((x, k) => ev >= x && ev < EVB[k + 1]), j = Math.floor((la - LAB[0]) / 5);
    const c = C[i][j]; c.n++; if (r.events === 'home_run') c.hr++; c.w += W[r.events] || 0;
    const ang = fin(r.hc_x) && fin(r.hc_y) ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : has && fin(r.spray) ? r.spray : null; // + toward right field
    if (ang !== null) {
      const pull = r.stand === 'L' ? ang : -ang; // + toward the batter's pull side
      if (pull >= 15) c.pull++; else if (pull <= -15) c.opp++;
    }
  }, { cols: ['inplay', 'bunt', 'launch_angle', 'launch_speed', 'events', 'hc_x', 'hc_y', 'stand'].concat(has ? ['spray'] : []) });
  console.log(dir + ': HR % / wOBA a ball / pulled % / opposite % by launch angle (columns) and exit speed (rows)');
  console.log('EV \\ LA'.padEnd(10) + LAB.slice(0, -1).map((x) => (x + '-' + (x + 5)).padStart(22)).join(''));
  C.forEach((row, i) => console.log((EVB[i] + (EVB[i + 1] > 200 ? '+' : '-' + EVB[i + 1])).padEnd(10) + row.map((c) => (c.n ? (100 * c.hr / c.n).toFixed(1) + '/' + (c.w / c.n).toFixed(3) + '/' + (100 * c.pull / c.n).toFixed(0) + '/' + (100 * c.opp / c.n).toFixed(0) : '-').padStart(22)).join('')));
  const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify({ LAB, EVB, C }, null, 1) + '\n');
})();
