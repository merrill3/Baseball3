'use strict';
// R2.3j3e: the yardstick table. node table.js [--scr=/tmp/j3e] > out/table.md
// Per point: curve.js's cross-hitter slope (overall, by power tercile, within-tercile, EV p90 held), the peak, the mean LA, runs and HR
// (out/pts/NAME.txt, r23d4/league.js), K % (strikeouts / PA, from the kept cache), pop-ups a team-game (out/pts/NAME.mix.json), and the
// paired worth beside it (j3d's out/split for C3 / E1 / K1; out/lift/head.sN.json, r23j1/liftworth.js, for today's head), mean of seeds
// 1-2. "In" = the slope inside d5's gate, 1.9 +/- 1.0 (0.9-2.9). Measuring only.
const fs = require('fs');
const path = require('path');
const cache = require('../cache');
const here = __dirname, A = path.join(here, '..');
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const scr = arg('scr', '/tmp/j3e');
const P = [['MLB 2024-26', 'mlb'], ['head', 'head'], ['C3', 'C3'], ['E1', 'E1-dloss-mlb'], ['K1', 'K1-combo']];
const rd = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const worthOf = (name) => {
  const f = (s) => (name === 'head' ? path.join(here, 'out/lift/head.s' + s + '.json') : path.join(A, 'r23j3d/out/split', name + '.s' + s + '.json'));
  const w = [1, 2].map((s) => rd(f(s)).worth); return { s: w, m: (w[0] + w[1]) / 2 };
};
async function kRate(dir) {
  let k = 0, pa = 0;
  await cache.each(dir, (r) => { if (r.events && !/truncated/.test(r.events)) { pa++; if (/^strikeout/.test(r.events)) k++; } }, { cols: ['events'] });
  return 100 * k / pa;
}
(async () => {
  const f2 = (x) => (x >= 0 ? '+' : '−') + Math.abs(x).toFixed(2), in_ = (x) => (x >= 0.9 && x <= 2.9 ? ' ✓' : '');
  const ci = (c) => '[' + c[0].toFixed(1) + ', ' + c[1].toFixed(1) + ']';
  const rows = [];
  for (const [label, name] of P) {
    const c = rd(path.join(here, 'out/curve', name + '.json')), g = c.groups;
    let runs = '4.3–4.6', hr = '1.07–1.21', k = '22–23', pu = '2.66', worth = '3.79 [1.86–5.81]';
    if (name !== 'mlb') {
      const t = fs.readFileSync(path.join(here, 'out/pts', name + '.txt'), 'utf8').match(/runs ([\d.]+), HR ([\d.]+)/);
      runs = t[1]; hr = t[2]; k = (await kRate(path.join(scr, name))).toFixed(1);
      const m = rd(path.join(here, 'out/pts', name + '.mix.json')); pu = m.all.perGame.PU.toFixed(2);
      const w = worthOf(name); worth = f2(w.m) + ' (' + f2(w.s[0]) + ' / ' + f2(w.s[1]) + ')';
    }
    rows.push('| ' + [label, f2(g.all.slope) + in_(g.all.slope) + ' ' + ci(g.all.slopeCI), f2(g.low.slope) + in_(g.low.slope), f2(g.middle.slope) + in_(g.middle.slope),
      f2(g.high.slope) + in_(g.high.slope), f2(c.withinTercile.slope) + in_(c.withinTercile.slope), f2(c.partialEV90.slope) + in_(c.partialEV90.slope),
      g.all.peakBin + ' (' + (g.all.peakQuad === null ? '—' : g.all.peakQuad.toFixed(1)) + ')', g.all.meanLA.toFixed(2) + ' / ' + g.all.sdLA.toFixed(2),
      runs, hr, k, pu, worth].join(' | ') + ' |');
  }
  console.log('| point | slope, all [95 %] | low power | middle | high | within terciles | EV p90 held | peak bin (quad) | hitters\' mean LA / SD | runs | HR | K % | pop-ups | paired worth (s1 / s2) |');
  console.log('|' + '---|'.repeat(14));
  console.log(rows.join('\n'));
})();
