'use strict';
// R2.3j3e: Lift's yardstick, read the same way on MLB's cache and the engine's. node curve.js CACHE [--json=FILE] [--boot=1000]
// Hitter-seasons exactly as r23-ideas/lift.js builds them (150+ balls in play, 300+ PA; wOBA from play results with lift.js's fixed
// weights; power = the hitter's 90th-percentile exit speed, terciles within this cache) and, on top of lift.js's numbers:
//   - the slope (runs a 600 PA per SD of mean LA, lift.js's unit: wOBA slope x SD / 1.25 x 600) overall and in each power tercile,
//     each with a 95 % bootstrap interval (hitter-seasons resampled, seeded);
//   - the pooled within-tercile slope (LA and wOBA demeaned inside each tercile; per the whole group's SD) and the partial slope with
//     exit speed held (OLS of wOBA on mean LA and EV p90, and on mean LA and mean EV; LA's coefficient x the whole group's SD);
//   - the peak: the 3-degree bin with the highest wOBA (8+ hitters) and the vertex of a PA-weighted quadratic fit;
//   - the slope per MLB SD (4.4 deg, lift.js's MLB figure) as well, so a cache whose hitters spread more isn't read larger.
// Measuring only.
const cache = require('../cache');
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const W = { walk: 0.69, hit_by_pitch: 0.72, single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };
const MLB_SD = 4.4, BINS = [-99, 6, 9, 12, 15, 18, 21, 99], NAMES = ['<6', '6-9', '9-12', '12-15', '15-18', '18-21', '21+'];
const toRuns = (b) => b / 1.25 * 600;

function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
const mean = (a, f) => a.reduce((x, h) => x + f(h), 0) / a.length;
function slope(g) { // unweighted OLS slope of wOBA on mean LA (lift.js's)
  const ml = mean(g, (h) => h.la), mw = mean(g, (h) => h.w);
  return g.reduce((a, h) => a + (h.la - ml) * (h.w - mw), 0) / g.reduce((a, h) => a + (h.la - ml) ** 2, 0);
}
const sdOf = (g) => { const ml = mean(g, (h) => h.la); return Math.sqrt(g.reduce((a, h) => a + (h.la - ml) ** 2, 0) / g.length); };
function ols2(g, x2) { // wOBA = a + b1 LA + b2 x2; returns b1
  const n = g.length, m1 = mean(g, (h) => h.la), m2 = mean(g, x2), my = mean(g, (h) => h.w);
  let s11 = 0, s22 = 0, s12 = 0, s1y = 0, s2y = 0;
  for (const h of g) { const a = h.la - m1, b = x2(h) - m2, y = h.w - my; s11 += a * a; s22 += b * b; s12 += a * b; s1y += a * y; s2y += b * y; }
  return (s22 * s1y - s12 * s2y) / (s11 * s22 - s12 * s12);
}
function quadPeak(g) { // PA-weighted wOBA = a + b LA + c LA^2; vertex -b / 2c when c < 0
  let S = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], T = [0, 0, 0];
  for (const h of g) { const x = [1, h.la, h.la * h.la]; for (let i = 0; i < 3; i++) { T[i] += h.pa * x[i] * h.w; for (let j = 0; j < 3; j++) S[i][j] += h.pa * x[i] * x[j]; } }
  const det = (M) => M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0]) + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
  const D = det(S), col = (k) => S.map((r, i) => r.map((v, j) => (j === k ? T[i] : v)));
  const b = det(col(1)) / D, c = det(col(2)) / D;
  return c < 0 ? -b / (2 * c) : null;
}
function bins(g) {
  return BINS.slice(0, -1).map((lo, i) => { const s = g.filter((h) => h.la >= lo && h.la < BINS[i + 1]);
    return { bin: NAMES[i], n: s.length, w: s.length >= 8 ? s.reduce((a, h) => a + h.w * h.pa, 0) / s.reduce((a, h) => a + h.pa, 0) : null }; });
}
function boot(g, f, B, seed) {
  const r = rng(seed), v = [];
  for (let b = 0; b < B; b++) { const s = []; for (let i = 0; i < g.length; i++) s.push(g[Math.floor(r() * g.length)]); v.push(f(s)); }
  v.sort((a, b) => a - b); return [v[Math.floor(0.025 * B)], v[Math.floor(0.975 * B)]];
}

(async () => {
  const dir = process.argv[2], B = parseInt(arg('boot', '1000'), 10), H = new Map();
  const man = cache.manifest(dir); const has = (c) => man.columns.some((x) => x.name === c);
  const cols = ['batter', 'game_date', 'launch_angle', 'launch_speed', 'inplay', 'bunt', 'events'].filter(has);
  await cache.each(dir, (r) => {
    const k = r.batter + '|' + String(r.game_date).slice(0, 4); let m = H.get(k); if (!m) H.set(k, m = { la: 0, n: 0, w: 0, d: 0, ev: [] });
    if (r.inplay && !r.bunt && r.launch_angle !== null) { m.la += r.launch_angle; m.n++; if (r.launch_speed !== null) m.ev.push(r.launch_speed); }
    if (r.events && !/sac_bunt|intent_walk|catcher_interf|truncated/.test(r.events)) { m.w += W[r.events] || 0; m.d += 1; }
  }, { cols });
  const hs = [...H.values()].filter((m) => m.n >= 150 && m.d >= 300).map((m) => {
    const ev = m.ev.sort((a, b) => a - b);
    return { la: m.la / m.n, w: m.w / m.d, pa: m.d, ev90: ev[Math.floor(0.9 * (ev.length - 1))], evm: ev.reduce((a, x) => a + x, 0) / ev.length }; });
  const q = hs.map((h) => h.ev90).sort((a, b) => a - b), t1 = q[Math.floor(q.length / 3)], t2 = q[Math.floor(2 * q.length / 3)];
  const terc = (h) => (h.ev90 < t1 ? 0 : h.ev90 < t2 ? 1 : 2);
  const groups = [['all', () => true], ['low', (h) => terc(h) === 0], ['middle', (h) => terc(h) === 1], ['high', (h) => terc(h) === 2]];
  const out = { cache: dir, hitters: hs.length, ev90Cuts: [t1, t2], groups: {} };
  groups.forEach(([name, f], gi) => {
    const g = hs.filter(f), sd = sdOf(g), sl = slope(g);
    const bs = bins(g), best = bs.filter((b) => b.w !== null).reduce((a, b) => (b.w > a.w ? b : a));
    out.groups[name] = { n: g.length, meanLA: mean(g, (h) => h.la), sdLA: sd, wOBA: g.reduce((a, h) => a + h.w * h.pa, 0) / g.reduce((a, h) => a + h.pa, 0),
      slope: toRuns(sl * sd), slopeCI: boot(g, (s) => toRuns(slope(s) * sdOf(s)), B, 11 + gi), slopeMlbSD: toRuns(sl * MLB_SD),
      peakBin: best.bin, peakQuad: quadPeak(g), bins: bs };
  });
  // pooled within-tercile and partial slopes (whole group's SD as the unit)
  const sdAll = sdOf(hs);
  const within = (g) => { const m = [0, 1, 2].map((t) => { const s = g.filter((h) => terc(h) === t); return s.length ? [mean(s, (h) => h.la), mean(s, (h) => h.w)] : [0, 0]; });
    const d = g.map((h) => ({ la: h.la - m[terc(h)][0], w: h.w - m[terc(h)][1] })); return slope(d); };
  out.withinTercile = { slope: toRuns(within(hs) * sdAll), slopeCI: boot(hs, (s) => toRuns(within(s) * sdOf(s)), B, 21) };
  out.partialEV90 = { slope: toRuns(ols2(hs, (h) => h.ev90) * sdAll), slopeCI: boot(hs, (s) => toRuns(ols2(s, (h) => h.ev90) * sdOf(s)), B, 31) };
  out.partialEVmean = { slope: toRuns(ols2(hs, (h) => h.evm) * sdAll), slopeCI: boot(hs, (s) => toRuns(ols2(s, (h) => h.evm) * sdOf(s)), B, 41) };
  const f1 = (x) => (x === null ? '-' : x.toFixed(1)), ci = (c) => '[' + c[0].toFixed(1) + ', ' + c[1].toFixed(1) + ']';
  console.log(dir, '| hitter-seasons', hs.length, '| EV p90 tercile cuts', t1.toFixed(1), t2.toFixed(1));
  for (const [name] of groups) {
    const o = out.groups[name];
    console.log(name.padEnd(7), 'n', String(o.n).padStart(4), 'LA', o.meanLA.toFixed(2), 'SD', o.sdLA.toFixed(2), 'wOBA', o.wOBA.toFixed(3), '| slope', o.slope.toFixed(2), ci(o.slopeCI),
      'per MLB SD', o.slopeMlbSD.toFixed(2), '| peak bin', o.peakBin, 'quad', f1(o.peakQuad));
    console.log('        ', o.bins.map((b) => b.bin + ' ' + (b.w === null ? '  -  ' : b.w.toFixed(3)) + ' (' + b.n + ')').join(' | '));
  }
  for (const k of ['withinTercile', 'partialEV90', 'partialEVmean']) console.log(k.padEnd(14), out[k].slope.toFixed(2), ci(out[k].slopeCI));
  const j = arg('json', null); if (j) require('fs').writeFileSync(j, JSON.stringify(out, null, 1) + '\n');
})();
