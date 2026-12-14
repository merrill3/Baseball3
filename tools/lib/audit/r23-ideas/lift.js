'use strict';
// Hitter-season mean launch angle against wOBA, MLB cache or the engine's cache. node lift.js CACHE
const cache = require('../cache');
(async () => {
  const H = new Map(); const dir = process.argv[2];
  const man = cache.manifest(dir); const has = (c) => man.columns.some((x) => x.name === c);
  const cols = ['batter', 'game_date', 'launch_angle', 'launch_speed', 'inplay', 'bunt', 'woba_value', 'woba_denom', 'estimated_woba_using_speedangle', 'bat_speed', 'swing', 'events'].filter(has);
  await cache.each(dir, (r) => {
    const k = r.batter + '|' + String(r.game_date).slice(0, 4); let m = H.get(k); if (!m) H.set(k, m = { la: 0, n: 0, w: 0, d: 0, ev: [], bs: [] });
    if (r.inplay && !r.bunt && r.launch_angle !== null) { m.la += r.launch_angle; m.n++; if (r.launch_speed !== null) m.ev.push(r.launch_speed); }
    const W = { walk: 0.69, hit_by_pitch: 0.72, single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };
    if (r.events && !/sac_bunt|intent_walk|catcher_interf|truncated/.test(r.events)) { m.w += W[r.events] || 0; m.d += 1; }
    if (r.swing && r.bat_speed !== null && r.bat_speed !== undefined) m.bs.push(r.bat_speed);
  }, { cols });
  const hs = [...H.values()].filter((m) => m.n >= 150 && m.d >= 300).map((m) => {
    const ev = m.ev.sort((a, b) => a - b); return { la: m.la / m.n, w: m.w / m.d, pa: m.d, ev90: ev[Math.floor(0.9 * (ev.length - 1))] }; });
  console.log('hitter-seasons (150+ balls in play, 300+ PA):', hs.length);
  // terciles of power (EV p90, available in both)
  const q = hs.map((h) => h.ev90).sort((a, b) => a - b); const t1 = q[Math.floor(q.length / 3)], t2 = q[Math.floor(2 * q.length / 3)];
  const groups = [['all', () => true], ['low power', (h) => h.ev90 < t1], ['middle power', (h) => h.ev90 >= t1 && h.ev90 < t2], ['high power', (h) => h.ev90 >= t2]];
  const bins = [-99, 6, 9, 12, 15, 18, 21, 99];
  for (const [name, f] of groups) {
    const g = hs.filter(f); const row = [];
    for (let i = 0; i < bins.length - 1; i++) { const s = g.filter((h) => h.la >= bins[i] && h.la < bins[i + 1]); row.push(s.length >= 8 ? (s.reduce((a, h) => a + h.w * h.pa, 0) / s.reduce((a, h) => a + h.pa, 0)).toFixed(3) + ' (' + s.length + ')' : '  -  (' + s.length + ')'); }
    // linear slope of wOBA on mean LA (per 1 SD of LA), weighted
    const n = g.length, ml = g.reduce((a, h) => a + h.la, 0) / n, mw = g.reduce((a, h) => a + h.w, 0) / n;
    const sl = g.reduce((a, h) => a + (h.la - ml) * (h.w - mw), 0) / g.reduce((a, h) => a + (h.la - ml) ** 2, 0);
    const sdLA = Math.sqrt(g.reduce((a, h) => a + (h.la - ml) ** 2, 0) / n);
    console.log(name.padEnd(13), 'n', String(n).padStart(4), 'mean LA', ml.toFixed(1), 'SD', sdLA.toFixed(1), '| wOBA per SD of mean LA', (sl * sdLA).toFixed(4), '(about', (sl * sdLA / 1.25 * 600).toFixed(1), 'runs per 600 PA)');
    console.log('   wOBA by mean LA <6 | 6-9 | 9-12 | 12-15 | 15-18 | 18-21 | 21+ :', row.join(' | '));
  }
})();
