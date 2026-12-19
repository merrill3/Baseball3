// R2.3j3b3 report part: triples by zone (j3t (a)'s five direction bins: spray -45..-30..-12..12..30..45 degrees, minus toward left
// field: left line, left gap, center, right gap, right line), a team-game and as a share, for engine caches against MLB's cache v2.
// Spray: replay.js's formula from hc_x / hc_y (the cache's spray column where there are none). Reads only.
//   node zones.js LABEL=DIR[,DIR...] ...
'use strict';
const cache = require('../cache');
const BINS = [-30, -12, 12, 30], NAMES = ['left line', 'left gap', 'center', 'right gap', 'right line'];
(async () => {
  for (const a of process.argv.slice(2)) {
    const [label, ds] = a.split('='), dirs = ds.split(',');
    const c = [0, 0, 0, 0, 0]; let games = new Set(), n3 = 0, nNo = 0;
    for (const d of dirs) {
      const man = cache.manifest(d), has = (x) => man.columns.some((y) => y.name === x);
      await cache.each(d, (r) => {
        games.add(d + r.game_pk);
        if (r.events !== 'triple') return;
        n3++;
        const sp = Number.isFinite(r.hc_x) && Number.isFinite(r.hc_y) ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : has('spray') && Number.isFinite(r.spray) ? r.spray : null;
        if (sp === null) { nNo++; return; }
        let i = 0; while (i < 4 && sp >= BINS[i]) i++;
        c[i]++;
      }, { cols: ['game_pk', 'events', 'hc_x', 'hc_y'].concat(has('spray') ? ['spray'] : []) });
    }
    const tg = 2 * games.size, k = c.reduce((x, y) => x + y, 0);
    console.log(label.padEnd(14) + ' triples ' + (n3 / tg).toFixed(3) + ' a team-game; ' + NAMES.map((nm, i) => nm + ' ' + (c[i] / tg).toFixed(3) + ' (' + (100 * c[i] / k).toFixed(0) + ' %)').join(', ') + (nNo ? '; no spray ' + nNo : ''));
  }
})();
