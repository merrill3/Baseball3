'use strict';
// R2.3's final review, the stopping rule for Lift's curve: lift.js's slope (wOBA per SD of hitters' mean launch angle, in runs per
// 600 PA) and peak bin, per season, on either cache. node liftyears.js CACHE
const cache = require('../cache');
(async () => {
  const H = new Map(), W = { walk: 0.69, hit_by_pitch: 0.72, single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };
  await cache.each(process.argv[2], (r) => {
    const y = String(r.game_date).slice(0, 4), k = r.batter + '|' + y; let m = H.get(k); if (!m) H.set(k, m = { y, la: 0, n: 0, w: 0, d: 0 });
    if (r.inplay && !r.bunt && r.launch_angle !== null) { m.la += r.launch_angle; m.n++; }
    if (r.events && !/sac_bunt|intent_walk|catcher_interf|truncated/.test(r.events)) { m.w += W[r.events] || 0; m.d++; }
  }, { cols: ['batter', 'game_date', 'launch_angle', 'inplay', 'bunt', 'events'] });
  const all = [...H.values()].filter((m) => m.n >= 150 && m.d >= 300).map((m) => ({ y: m.y, la: m.la / m.n, w: m.w / m.d, pa: m.d }));
  const bins = [-99, 6, 9, 12, 15, 18, 21, 99];
  for (const y of [...new Set(all.map((h) => h.y))].sort()) {
    const g = all.filter((h) => h.y === y), n = g.length, ml = g.reduce((a, h) => a + h.la, 0) / n, mw = g.reduce((a, h) => a + h.w, 0) / n;
    const sxx = g.reduce((a, h) => a + (h.la - ml) ** 2, 0), sl = g.reduce((a, h) => a + (h.la - ml) * (h.w - mw), 0) / sxx, sd = Math.sqrt(sxx / n);
    const row = bins.slice(0, -1).map((lo, i) => { const s = g.filter((h) => h.la >= lo && h.la < bins[i + 1]); return s.length >= 8 ? s.reduce((a, h) => a + h.w * h.pa, 0) / s.reduce((a, h) => a + h.pa, 0) : null; });
    const pk = row.indexOf(Math.max(...row.filter((x) => x !== null)));
    console.log(y + ': n ' + n + ', mean LA ' + ml.toFixed(2) + ', slope ' + (sl * sd / 1.25 * 600).toFixed(2) + ' runs / 600 PA per SD, peak bin ' + ['<6', '6-9', '9-12', '12-15', '15-18', '18-21', '21+'][pk] + ', wOBA by bin ' + row.map((x) => (x === null ? '-' : x.toFixed(3))).join(' '));
  }
})();
