'use strict';
const cache = require('../cache');
(async () => {
  const H = new Map();
  await cache.each(process.argv[2], (r) => {
    if (r.bat_speed === null || !r.swing) return;
    const k = r.batter + '|' + String(r.game_date).slice(0, 4); let m = H.get(k); if (!m) H.set(k, m = { s: [], ev: [] });
    m.s.push(r.bat_speed); if (r.launch_speed !== null && r.inplay) m.ev.push(r.launch_speed);
  }, { years: [2024, 2025, 2026], cols: ['bat_speed', 'swing', 'batter', 'game_date', 'launch_speed', 'inplay'] });
  const stats = (a) => { const n = a.length, m = a.reduce((s, x) => s + x, 0) / n, sd = Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / n);
    const sk = a.reduce((s, x) => s + ((x - m) / sd) ** 3, 0) / n; const q = a.slice().sort((p, r) => p - r); const p = (f) => q[Math.floor(f * (n - 1))];
    return { n, mean: m.toFixed(2), sd: sd.toFixed(2), skew: sk.toFixed(2), 'p1/p50/p99': [p(0.01), p(0.5), p(0.99)].map((x) => x.toFixed(1)).join(' / '), 'max z': ((q[n - 1] - m) / sd).toFixed(2), 'min z': ((q[0] - m) / sd).toFixed(2) }; };
  const top = (a, f) => { const q = a.slice().sort((p, r) => p - r); return q[Math.floor(f * (q.length - 1))]; };
  const hs = [...H.values()].filter((m) => m.s.length >= 300 && m.ev.length >= 150);
  // competitive swings: drop each hitter's slowest 10% (Savant's rule)
  console.log('hitter-seasons with 300+ tracked swings and 150+ balls in play:', hs.length);
  console.log('mean bat speed (top 90% of swings):', JSON.stringify(stats(hs.map((m) => { const q = m.s.slice().sort((a, b) => a - b).slice(Math.floor(m.s.length * 0.1)); return q.reduce((s, x) => s + x, 0) / q.length; }))));
  console.log('exit speed p90 per hitter:', JSON.stringify(stats(hs.map((m) => top(m.ev, 0.9)))));
  console.log('max exit speed per hitter:', JSON.stringify(stats(hs.map((m) => Math.max(...m.ev)))));
})();
