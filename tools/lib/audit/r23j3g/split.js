'use strict';
// R2.3j3g: Lift's yardstick split, balls in play against walks. node split.js CACHE... [--boot=1000] [--json=FILE]
// Measuring only; nothing in js/ or tune.js changes. Written before any number was read (the packet's rule).
//
// THE METHOD
// Hitter-seasons: exactly r23j3e/curve.js's and r23-ideas/lift.js's (150+ balls in play with a launch angle, 300+ PA; a PA is any event
// except sac bunts, intentional walks, catcher's interference and truncated; mean LA = the mean launch angle of the balls in play; EV p90 =
// the 90th-percentile exit speed of the balls in play, power terciles by EV p90 within the cache). One cache = one yardstick: MLB's v2 cache
// (2024-26), or one engine point's three seasons (seeds 1-3).
//
// wOBA is lift.js's: sum of the fixed weights over the PA's events / PA (walk .69, HBP .72, 1B .88, 2B 1.25, 3B 1.59, HR 2.03; outs and
// strikeouts 0). It splits EXACTLY into two parts, because the weights are additive:
//   w_bip  = sum of the weights of the PA's that ended on a ball in play (`inplay`, bunts included) / PA   (the balls in play)
//   w_rest = sum of the weights of the PA's that ended in a walk or hit by pitch / PA   (K, BB and HBP: strikeouts weigh 0, so the part
//            is the walks' and HBP's; the strikeouts show only through the PA they take from the balls in play)
//   w = w_bip + w_rest, so, OLS being linear in the y variable, slope(w) = slope(w_bip) + slope(w_rest) to the last digit.
//
// (a) THE SLOPE SPLIT. The slope is curve.js's unit: OLS slope of the hitter-seasons' w on mean LA, times the group's SD of mean LA, /1.25 x
//     600 (runs a 600 PA per SD of mean LA). Reported for w, w_bip and w_rest, overall and in each power tercile. Interval: 95 % percentile
//     bootstrap, 1,000 draws, over the hitter-seasons of the group (resampled with replacement, the group's size; the tercile membership is
//     fixed from the whole cache, not re-drawn), seeded (rng seed 1, a fresh stream for each cache and group). One draw gives all three
//     slopes, so the three intervals come from the same hitter-seasons. A part's interval is its own; the parts' intervals don't add.
//
// (b) THE PARTIAL SLOPE, BB % HELD. BB % = walks / PA of the hitter-season (BB + HBP / PA shown beside it, since w_rest holds both).
//     Two readings, each in the same unit (the group's SD of mean LA; the whole cache's regression for "all", the tercile's own for a tercile):
//       residual : the packet's wording, literally: w is regressed on BB % (OLS, with a constant), the residual of w is then regressed on
//                  mean LA, the slope taken in the unit above. (LA itself isn't residualized, so a LA that walks track keeps its share of
//                  the walks' link to w; this is the packet's reading.)
//       FWL      : the coefficient of mean LA in w = a + b1 LA + b2 BB % (the two-regressor OLS; LA residualized on BB % too, the Frisch-
//                  Waugh partial). Beside it, because the two differ exactly where LA and BB % are correlated.
//     The same interval (bootstrap draws re-fitting the regression on each draw). Shown for every cache, MLB first.
//
// (c) LA's LINK TO PLATE DISCIPLINE. Pearson correlation of mean LA with BB % and with K % (K = strikeouts / PA) among the hitter-seasons,
//     overall and by tercile, MLB against each engine point, with the same bootstrap interval; and the regression slope of BB % (points) and
//     K % (points) on mean LA per SD of LA, the unit j3f's bbk.js used.
//
// Output: tables on stdout (and --json). It reports no lever and no verdict.
const cache = require('../cache');
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const W = { walk: 0.69, hit_by_pitch: 0.72, single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };
const toRuns = (b) => b / 1.25 * 600;

function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
const mean = (a, f) => a.reduce((x, h) => x + f(h), 0) / a.length;
const sdLA = (g) => { const m = mean(g, (h) => h.la); return Math.sqrt(g.reduce((a, h) => a + (h.la - m) ** 2, 0) / g.length); };
function slopeOn(g, y, x) { // OLS slope of y on x
  const mx = mean(g, x), my = mean(g, y);
  let sxx = 0, sxy = 0; for (const h of g) { const a = x(h) - mx; sxx += a * a; sxy += a * (y(h) - my); }
  return sxy / sxx;
}
const slopeLA = (g, y) => slopeOn(g, y, (h) => h.la);
function corr(g, x, y) {
  const mx = mean(g, x), my = mean(g, y); let sxx = 0, syy = 0, sxy = 0;
  for (const h of g) { const a = x(h) - mx, b = y(h) - my; sxx += a * a; syy += b * b; sxy += a * b; }
  return sxy / Math.sqrt(sxx * syy);
}
function residual(g, bbf) { // slope of (w residualized on bb) on mean LA
  const b = slopeOn(g, (h) => h.w, bbf), mb = mean(g, bbf), mw = mean(g, (h) => h.w);
  const r = g.map((h) => ({ la: h.la, w: h.w - mw - b * (bbf(h) - mb) }));
  return slopeLA(r, (h) => h.w);
}
function fwl(g, bbf) { // coefficient of LA in w = a + b1 LA + b2 bb
  const m1 = mean(g, (h) => h.la), m2 = mean(g, bbf), my = mean(g, (h) => h.w);
  let s11 = 0, s22 = 0, s12 = 0, s1y = 0, s2y = 0;
  for (const h of g) { const a = h.la - m1, b = bbf(h) - m2, y = h.w - my; s11 += a * a; s22 += b * b; s12 += a * b; s1y += a * y; s2y += b * y; }
  return (s22 * s1y - s12 * s2y) / (s11 * s22 - s12 * s12);
}
const BB = (h) => h.bb, BBH = (h) => h.bb + h.hbp, K = (h) => h.k;

// One group's statistics, as a flat object of numbers (the bootstrap re-computes it on each draw).
function stats(g) {
  const sd = sdLA(g), u = (b) => toRuns(b * sd);
  return {
    total: u(slopeLA(g, (h) => h.w)), bip: u(slopeLA(g, (h) => h.wb)), rest: u(slopeLA(g, (h) => h.wr)),
    resBB: u(residual(g, BB)), resBBH: u(residual(g, BBH)), fwlBB: u(fwl(g, BB)), fwlBBH: u(fwl(g, BBH)),
    rBB: corr(g, (h) => h.la, BB), rK: corr(g, (h) => h.la, K),
    bbPts: 100 * slopeOn(g, BB, (h) => h.la) * sd, kPts: 100 * slopeOn(g, K, (h) => h.la) * sd
  };
}
function boot(g, B, seed) {
  const r = rng(seed), n = g.length, draws = {};
  for (let b = 0; b < B; b++) {
    const s = []; for (let i = 0; i < n; i++) s.push(g[Math.floor(r() * n)]);
    const st = stats(s); for (const k of Object.keys(st)) (draws[k] = draws[k] || []).push(st[k]);
  }
  const ci = {};
  for (const k of Object.keys(draws)) { const v = draws[k].sort((a, b) => a - b); ci[k] = [v[Math.floor(0.025 * B)], v[Math.floor(0.975 * B)]]; }
  return ci;
}

async function read(dir) {
  const H = new Map(), man = cache.manifest(dir), has = (c) => man.columns.some((x) => x.name === c);
  const cols = ['batter', 'game_date', 'launch_angle', 'launch_speed', 'inplay', 'bunt', 'events'].filter(has);
  await cache.each(dir, (r) => {
    const k = r.batter + '|' + String(r.game_date).slice(0, 4); let m = H.get(k);
    if (!m) H.set(k, m = { la: 0, n: 0, wb: 0, wr: 0, pa: 0, bb: 0, hbp: 0, k: 0, ev: [] });
    if (r.inplay && !r.bunt && r.launch_angle !== null) { m.la += r.launch_angle; m.n++; if (r.launch_speed !== null) m.ev.push(r.launch_speed); }
    if (r.events && !/sac_bunt|intent_walk|catcher_interf|truncated/.test(r.events)) {
      m.pa++;
      if (r.events === 'walk') { m.bb++; m.wr += W.walk; }
      else if (r.events === 'hit_by_pitch') { m.hbp++; m.wr += W.hit_by_pitch; }
      else if (/^strikeout/.test(r.events)) m.k++;
      else if (r.inplay) m.wb += W[r.events] || 0;
    }
  }, { cols });
  const hs = [...H.values()].filter((m) => m.n >= 150 && m.pa >= 300).map((m) => {
    const ev = m.ev.sort((a, b) => a - b);
    return { la: m.la / m.n, ev90: ev[Math.floor(0.9 * (ev.length - 1))], pa: m.pa, wb: m.wb / m.pa, wr: m.wr / m.pa, w: (m.wb + m.wr) / m.pa,
      bb: m.bb / m.pa, hbp: m.hbp / m.pa, k: m.k / m.pa };
  });
  const q = hs.map((h) => h.ev90).sort((a, b) => a - b), t1 = q[Math.floor(q.length / 3)], t2 = q[Math.floor(2 * q.length / 3)];
  for (const h of hs) h.t = h.ev90 < t1 ? 0 : h.ev90 < t2 ? 1 : 2;
  return hs;
}

(async () => {
  const dirs = process.argv.slice(2).filter((s) => !s.startsWith('--')), B = parseInt(arg('boot', '1000'), 10), out = {};
  const f = (x, d) => (x >= 0 ? '+' : '') + x.toFixed(d), ci = (c, d) => '[' + f(c[0], d) + ', ' + f(c[1], d) + ']';
  const res = {};
  for (const dir of dirs) {
    const name = dir.replace(/\/$/, '').split('/').slice(-1)[0], hs = await read(dir);
    res[name] = { n: hs.length, groups: {} };
    for (const [gn, fl] of [['all', () => true], ['low', (h) => h.t === 0], ['middle', (h) => h.t === 1], ['high', (h) => h.t === 2]]) {
      const g = hs.filter(fl);
      res[name].groups[gn] = { n: g.length, sdLA: sdLA(g), meanLA: mean(g, (h) => h.la), meanBB: 100 * mean(g, BB), meanK: 100 * mean(g, K),
        s: stats(g), ci: boot(g, B, 1) };
    }
  }
  const names = Object.keys(res), gns = ['all', 'low', 'middle', 'high'];
  const row = (cells) => '| ' + cells.join(' | ') + ' |';
  const tab = (head, rows) => [row(head), row(head.map(() => '---'))].concat(rows.map(row)).join('\n');
  const cell = (nm, gn, k, d) => { const o = res[nm].groups[gn]; return f(o.s[k], d) + ' ' + ci(o.ci[k], d); };
  console.log('hitter-seasons: ' + names.map((n) => n + ' ' + res[n].n + ' (' + gns.map((g) => g + ' ' + res[n].groups[g].n).join(', ') + ')').join('; '));
  console.log('\n(a) the slope split, runs a 600 PA per SD of mean LA (95 % interval, 1,000 bootstrap draws over hitter-seasons, seed 1)');
  for (const k of [['total', 'whole slope'], ['bip', 'balls in play'], ['rest', 'the rest (walks, HBP; strikeouts weigh 0)']]) {
    console.log('\n' + k[1] + ':\n' + tab(['yardstick'].concat(gns), names.map((nm) => [nm].concat(gns.map((g) => cell(nm, g, k[0], 2))))));
  }
  console.log('\nthe share of the whole slope that is the rest (point values; low tercile, middle, all):');
  console.log(tab(['yardstick'].concat(gns), names.map((nm) => [nm].concat(gns.map((g) => { const s = res[nm].groups[g].s; return f(s.rest, 2) + ' of ' + f(s.total, 2); })))));
  console.log('\n(b) the partial slope, BB % held (runs a 600 PA per SD of mean LA)');
  for (const k of [['resBB', 'w residualized on BB %, then on mean LA (the packet\'s wording)'], ['fwlBB', 'FWL: LA\'s coefficient in w ~ LA + BB %'],
    ['resBBH', 'w residualized on BB + HBP %, then on mean LA'], ['fwlBBH', 'FWL with BB + HBP %']]) {
    console.log('\n' + k[1] + ':\n' + tab(['yardstick'].concat(gns), names.map((nm) => [nm].concat(gns.map((g) => cell(nm, g, k[0], 2))))));
  }
  console.log('\n(c) mean LA against plate discipline, among hitter-seasons');
  for (const k of [['rBB', 'correlation of mean LA with BB %', 2], ['rK', 'correlation of mean LA with K %', 2],
    ['bbPts', 'BB % points per SD of mean LA', 2], ['kPts', 'K % points per SD of mean LA', 2]]) {
    console.log('\n' + k[1] + ':\n' + tab(['yardstick'].concat(gns), names.map((nm) => [nm].concat(gns.map((g) => cell(nm, g, k[0], k[2]))))));
  }
  console.log('\nthe groups\' means: mean LA (deg) / SD of mean LA / BB % / K %');
  console.log(tab(['yardstick'].concat(gns), names.map((nm) => [nm].concat(gns.map((g) => { const o = res[nm].groups[g]; return o.meanLA.toFixed(1) + ' / ' + o.sdLA.toFixed(2) + ' / ' + o.meanBB.toFixed(1) + ' / ' + o.meanK.toFixed(1); })))));
  const jf = arg('json', null); if (jf) require('fs').writeFileSync(jf, JSON.stringify(res, null, 1) + '\n');
})();
