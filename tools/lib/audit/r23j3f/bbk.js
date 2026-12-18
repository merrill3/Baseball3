'use strict';
// R2.3j3f: the low-power tercile's plate discipline against its lift. node bbk.js CACHE...  For each cache's hitter-seasons (lift.js's,
// terciles by EV p90 within the cache): per tercile, the change per SD of mean LA (OLS on mean LA x the group's SD) in walk + HBP rate,
// strikeout rate, balls in play a PA and value a ball in play (lift.js's weights), and the slope (runs a 600 PA per SD) that walks and
// hit by pitch alone carry. Shows how much of Lift's slope comes from who the lifters are at the plate, not from their balls. Measuring only.
const cache = require('../cache');
const L = require('./lib');

async function read(dir) {
  const H = new Map();
  await cache.each(dir, (r) => {
    const k = r.batter + '|' + String(r.game_date).slice(0, 4); let m = H.get(k);
    if (!m) H.set(k, m = { la: 0, n: 0, ev: [], pa: 0, bb: 0, k: 0, bip: 0, bw: 0 });
    if (r.inplay && !r.bunt && r.launch_angle !== null) { m.la += r.launch_angle; m.n++; if (r.launch_speed !== null) m.ev.push(r.launch_speed); }
    if (r.events && !/sac_bunt|intent_walk|catcher_interf|truncated/.test(r.events)) {
      m.pa++;
      if (r.events === 'walk' || r.events === 'hit_by_pitch') m.bb++;
      else if (/^strikeout/.test(r.events)) m.k++;
      else if (r.inplay) { m.bip++; m.bw += L.W[r.events] || 0; }
    }
  }, { cols: ['batter', 'game_date', 'launch_angle', 'launch_speed', 'inplay', 'bunt', 'events'] });
  const hs = [...H.values()].filter((m) => m.n >= 150 && m.pa >= 300).map((m) => {
    const ev = m.ev.sort((a, b) => a - b);
    return { la: m.la / m.n, ev90: ev[Math.floor(0.9 * (ev.length - 1))], bb: m.bb / m.pa, k: m.k / m.pa, bip: m.bip / m.pa, con: m.bw / m.bip };
  });
  const q = hs.map((h) => h.ev90).sort((a, b) => a - b), t1 = q[Math.floor(q.length / 3)], t2 = q[Math.floor(2 * q.length / 3)];
  for (const h of hs) h.t = h.ev90 < t1 ? 0 : h.ev90 < t2 ? 1 : 2;
  return hs;
}
const perSD = (g, y) => {
  const ml = L.mean(g, (h) => h.la), my = L.mean(g, y);
  const sxx = g.reduce((a, h) => a + (h.la - ml) ** 2, 0), sxy = g.reduce((a, h) => a + (h.la - ml) * (y(h) - my), 0);
  return sxy / sxx * Math.sqrt(sxx / g.length);
};
(async () => {
  console.log('per SD of the hitters\' mean LA: walk+HBP rate (pts), K rate (pts), balls in play a PA (pts), value a ball in play (wOBA pts), walks\' slope (runs a 600 PA); then the tercile\'s means');
  for (const dir of process.argv.slice(2)) {
    const hs = await read(dir);
    for (const [t, name] of [[0, 'low'], [1, 'middle'], [2, 'high']]) {
      const g = hs.filter((h) => h.t === t);
      const f = (x, d) => (x >= 0 ? '+' : '') + x.toFixed(d);
      console.log(dir.split('/').slice(-1)[0].padEnd(12), name.padEnd(7), 'BB', f(100 * perSD(g, (h) => h.bb), 2), ' K', f(100 * perSD(g, (h) => h.k), 2),
        ' BIP/PA', f(100 * perSD(g, (h) => h.bip), 2), ' con', f(1000 * perSD(g, (h) => h.con), 1), ' walks\' slope', f(L.toRuns(perSD(g, (h) => 0.7 * h.bb)), 2),
        ' | BB', (100 * L.mean(g, (h) => h.bb)).toFixed(1), 'K', (100 * L.mean(g, (h) => h.k)).toFixed(1), 'LA', L.mean(g, (h) => h.la).toFixed(1), 'n', g.length);
    }
  }
})();
