'use strict';
// R2.3d4b: the opposite-field fly balls' mix (d4's definition: LA 25-50, 15+ deg toward the opposite field), MLB cache or engine
// cache: by exit speed band, the share of the fly balls and the HR rate; by launch angle band (95+ mph only); and by how far
// toward the opposite field (15-25 / 25-35 / 35+ deg). node oppomix.js CACHE
const cache = require('../cache');
(async () => {
  const dir = process.argv[2]; const has = cache.manifest(dir).columns.some((c) => c.name === 'spray');
  const F = [];
  await cache.each(dir, (r) => {
    if (!r.inplay || r.bunt || r.launch_angle === null || r.launch_speed === null || r.launch_angle < 25 || r.launch_angle > 50) return;
    const sp = r.hc_x !== null && r.hc_y !== null ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : has && r.spray !== null ? r.spray : null;
    if (sp === null) return; const p = r.stand === 'L' ? sp : -sp;
    if (p < -15) F.push({ ev: r.launch_speed, la: r.launch_angle, o: -p, hr: r.events === 'home_run' ? 1 : 0 });
  }, { cols: ['inplay', 'bunt', 'launch_angle', 'launch_speed', 'hc_x', 'hc_y', 'stand', 'events'].concat(has ? ['spray'] : []) });
  const row = (name, s) => console.log('  ' + name.padEnd(14) + (100 * s.length / F.length).toFixed(1).padStart(5) + ' % of oppo flies, HR ' + (s.length ? (100 * s.reduce((t, x) => t + x.hr, 0) / s.length).toFixed(1) : '-') + ' %');
  console.log('opposite-field fly balls ' + F.length);
  for (const [lo, hi] of [[0, 85], [85, 95], [95, 100], [100, 105], [105, 200]]) row('EV ' + lo + '-' + hi, F.filter((x) => x.ev >= lo && x.ev < hi));
  const h = F.filter((x) => x.ev >= 95);
  for (const [lo, hi] of [[25, 30], [30, 35], [35, 40], [40, 51]]) row('95+, LA ' + lo + '-' + hi, h.filter((x) => x.la >= lo && x.la < hi));
  for (const [lo, hi] of [[15, 25], [25, 35], [35, 99]]) row('95+, oppo ' + lo + '-' + hi, h.filter((x) => x.o >= lo && x.o < hi));
})();
