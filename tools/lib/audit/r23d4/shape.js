'use strict';
// R2.3d4: the batted-ball mix inside each hitter-season, by the hitter's mean launch angle (lift.js's hitter-seasons and bins):
// share of balls in play that are grounders (< 10), liners (10-25), fly balls (25-50) and pop-ups (> 50), the within-hitter LA SD,
// and wOBA on each type. Same on MLB's cache and an engine cache. node shape.js CACHE
const cache = require('../cache');
(async () => {
  const H = new Map(); const dir = process.argv[2];
  const W = { walk: 0.69, hit_by_pitch: 0.72, single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };
  const T = (la) => (la < 10 ? 0 : la < 25 ? 1 : la <= 50 ? 2 : 3);
  await cache.each(dir, (r) => {
    const k = r.batter + '|' + String(r.game_date).slice(0, 4); let m = H.get(k);
    if (!m) H.set(k, m = { la: 0, la2: 0, n: 0, d: 0, t: [0, 0, 0, 0], w: [0, 0, 0, 0] });
    if (r.events && !/sac_bunt|intent_walk|catcher_interf|truncated/.test(r.events)) m.d++;
    if (r.inplay && !r.bunt && r.launch_angle !== null) { const t = T(r.launch_angle); m.la += r.launch_angle; m.la2 += r.launch_angle ** 2; m.n++; m.t[t]++; m.w[t] += W[r.events] || 0; }
  }, { cols: ['batter', 'game_date', 'launch_angle', 'inplay', 'bunt', 'events'] });
  const hs = [...H.values()].filter((m) => m.n >= 150 && m.d >= 300);
  const bins = [-99, 6, 9, 12, 15, 18, 21, 99];
  console.log('hitter-seasons ' + hs.length + '. By mean LA bin: n | ground / line / fly / pop-up % of BIP | within-hitter LA SD | per-BIP value (wOBA weights) on G / L / F / PU');
  for (let i = 0; i < bins.length - 1; i++) {
    const s = hs.filter((m) => m.la / m.n >= bins[i] && m.la / m.n < bins[i + 1]); if (!s.length) continue;
    const t = [0, 0, 0, 0], w = [0, 0, 0, 0]; let n = 0, sd = 0;
    for (const m of s) { for (let j = 0; j < 4; j++) { t[j] += m.t[j]; w[j] += m.w[j]; } n += m.n; sd += Math.sqrt(m.la2 / m.n - (m.la / m.n) ** 2); }
    console.log(('  ' + bins[i] + '..' + bins[i + 1]).padEnd(10) + String(s.length).padStart(4) + ' | ' + t.map((x) => (100 * x / n).toFixed(1).padStart(5)).join(' /') +
      ' | SD ' + (sd / s.length).toFixed(1) + ' | ' + w.map((x, j) => (x / Math.max(1, t[j])).toFixed(3)).join(' / '));
  }
})();
