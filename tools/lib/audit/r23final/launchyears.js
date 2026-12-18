'use strict';
// R2.3's final review, the 2026 holdout for d2's launch shift: the launch targets (R2.3d's: batted-ball shares, LA spread,
// exit speed by launch band, the fly balls' edge over grounders) read on 2024-25 against 2026 from cache v2 (non-bunt balls in
// play). node launchyears.js CACHE
const cache = require('../cache');
(async () => {
  const G = {};
  await cache.each(process.argv[2], (r) => {
    if (!r.inplay || r.bunt || r.launch_angle === null) return;
    const y = String(r.game_date).slice(0, 4), k = y === '2026' ? '2026' : '2024-25';
    for (const key of k === y ? [k] : [k, y]) {
      const g = G[key] || (G[key] = { n: 0, bb: {}, la: 0, la2: 0, ev: [[0, 0], [0, 0], [0, 0], [0, 0]], gbEv: [0, 0], fbEv: [0, 0] });
      g.n++; g.bb[r.bb_type] = (g.bb[r.bb_type] || 0) + 1; g.la += r.launch_angle; g.la2 += r.launch_angle ** 2;
      if (r.launch_speed !== null) {
        const b = r.launch_angle < 10 ? 0 : r.launch_angle < 25 ? 1 : r.launch_angle < 50 ? 2 : 3; g.ev[b][0] += r.launch_speed; g.ev[b][1]++;
        if (r.bb_type === 'ground_ball') { g.gbEv[0] += r.launch_speed; g.gbEv[1]++; } if (r.bb_type === 'fly_ball') { g.fbEv[0] += r.launch_speed; g.fbEv[1]++; }
      }
    }
  }, { cols: ['game_date', 'inplay', 'bunt', 'launch_angle', 'launch_speed', 'bb_type'] });
  console.log('set       n        GB    LD    FB    PU   | LA mean  LA sd | EV <10  10-25  25-50  50+ | FB-GB edge');
  for (const k of ['2024', '2025', '2024-25', '2026']) {
    const g = G[k], p = (t) => (100 * (g.bb[t] || 0) / g.n).toFixed(1).padStart(6), m = g.la / g.n;
    console.log(k.padEnd(9) + String(g.n).padStart(7) + ' ' + p('ground_ball') + p('line_drive') + p('fly_ball') + p('popup') + '   | ' + m.toFixed(2).padStart(6) + Math.sqrt(g.la2 / g.n - m * m).toFixed(2).padStart(7) + ' | ' + g.ev.map((e) => (e[0] / e[1]).toFixed(1).padStart(6)).join('') + ' | ' + (g.fbEv[0] / g.fbEv[1] - g.gbEv[0] / g.gbEv[1]).toFixed(2));
  }
})();
