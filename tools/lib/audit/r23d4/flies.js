'use strict';
// R2.3d4: fly balls (LA 25-50) and liners (10-25) inside each hitter-season, by the hitter's mean launch angle (lift.js's bins):
// mean exit speed, mean LA, HR share, share hit 95+ mph, pulled share (spray from hc_x, hc_y) and HR share pulled / not; grounders' exit speed. node flies.js CACHE
const cache = require('../cache');
(async () => {
  const H = new Map(); const dir = process.argv[2];
  await cache.each(dir, (r) => {
    const k = r.batter + '|' + String(r.game_date).slice(0, 4); let m = H.get(k);
    if (!m) H.set(k, m = { la: 0, n: 0, d: 0, f: [], l: [], g: [] });
    if (r.events && !/sac_bunt|intent_walk|catcher_interf|truncated/.test(r.events)) m.d++;
    if (r.inplay && !r.bunt && r.launch_angle !== null && r.launch_speed !== null) {
      m.la += r.launch_angle; m.n++; const sp = r.hc_x !== null && r.hc_y !== null ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : r.spray !== null && r.spray !== undefined ? r.spray : 0; const pull = r.stand === 'L' ? sp > 15 : sp < -15;
      const x = [r.launch_speed, r.launch_angle, r.events === 'home_run' ? 1 : 0, pull ? 1 : 0];
      if (r.launch_angle >= 25 && r.launch_angle <= 50) m.f.push(x); else if (r.launch_angle >= 10 && r.launch_angle < 25) m.l.push(x); else if (r.launch_angle < 10) m.g.push(x);
    }
  }, { cols: ['batter', 'game_date', 'launch_angle', 'launch_speed', 'inplay', 'bunt', 'events', 'hc_x', 'hc_y', 'stand'].concat(cache.manifest(dir).columns.some((c) => c.name === 'spray') ? ['spray'] : []) });
  const hs = [...H.values()].filter((m) => m.n >= 150 && m.d >= 300);
  const bins = [-99, 6, 9, 12, 15, 18, 21, 99];
  const st = (a) => { const n = a.length || 1; return [a.reduce((s, x) => s + x[0], 0) / n, a.reduce((s, x) => s + x[1], 0) / n, 100 * a.reduce((s, x) => s + x[2], 0) / n, 100 * a.filter((x) => x[0] >= 95).length / n, 100 * a.reduce((s, x) => s + x[3], 0) / n, 100 * a.filter((x) => x[3]).reduce((s, x) => s + x[2], 0) / Math.max(1, a.filter((x) => x[3]).length), 100 * a.filter((x) => !x[3]).reduce((s, x) => s + x[2], 0) / Math.max(1, a.filter((x) => !x[3]).length)]; };
  console.log('By mean LA bin: n | fly balls: EV, LA, HR %, 95+ %, pulled (15+ deg) %, HR % pulled / not | liners: EV, HR % | grounders EV');
  for (let i = 0; i < bins.length - 1; i++) {
    const s = hs.filter((m) => m.la / m.n >= bins[i] && m.la / m.n < bins[i + 1]); if (!s.length) continue;
    const f = st(s.flatMap((m) => m.f)), l = st(s.flatMap((m) => m.l)), g = st(s.flatMap((m) => m.g));
    console.log(('  ' + bins[i] + '..' + bins[i + 1]).padEnd(10) + String(s.length).padStart(4) + ' | ' + f[0].toFixed(1) + ', ' + f[1].toFixed(1) + ', ' + f[2].toFixed(1) + ', ' + f[3].toFixed(1) + ', ' + f[4].toFixed(1) + ', ' + f[5].toFixed(1) + ' / ' + f[6].toFixed(1) + ' | ' + l[0].toFixed(1) + ', ' + l[2].toFixed(1) + ' | ' + g[0].toFixed(1));
  }
})();
