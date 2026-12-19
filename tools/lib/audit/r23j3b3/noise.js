// R2.3j3b3 step 0, the noise check (charter 5.6 with "Level, not noise" and "Spread, not the start's level"; 5.13): the whole pre-set rule
// (rule.js) on the unchanged engine (j3b2's closest point, this packet's start) over seeds 10-15: fitted by no lever in this engine (G,
// C3, K1 on 1-3; j3b2 on 4-7; j3t's set found on 1-6) and judged by none of this packet (19-30).
//   node noise.js DIR [--seeds=10,...,15] [--json=FILE]     DIR holds s<seed>/ (one-season engine caches) and ledger<seed>.json.
// A trial is a triple T of the six seeds (all 20), judged as the packet is judged on seeds 19-21: every per-seed part on each seed of T,
// Lift's slope on T's hitter-seasons pooled, the ledger on T pooled against the other three seeds pooled (two triples of one engine).
// Spread only (323): every per-seed and pooled part is re-centred: read as centre + (x - the six-seed mean) x sqrt(6 / 5) (the slope:
// x - the trials' mean). Bloops: terciles cut per season (fix (c)), so a seed's bloops don't depend on the triple.
// Left out of the factor: runs (an absolute band on a six-seed mean, the owner's addendum) and the whiffs (levels judged as drift,
// fix (f)); their drift bands come from this check's SDs. The factor f: the smallest (steps of 0.05, from 1) with at most 2 of 20 failing.
'use strict';
const fs = require('fs'), path = require('path');
const R = require('./rule');
const M = require('../r23j3b2/measure');
const { ledgerParts } = require('../drift/drift');
const args = process.argv.slice(2), opt = {}, files = [];
for (const a of args) { const m = /^--([^=]+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; else files.push(a); }
const dir = files[0], seeds = (opt.seeds || '10,11,12,13,14,15').split(',');
const hsOf = (r) => r.hs.map((a) => ({ year: a[0], la: a[1], ev90: a[2], pa: a[3], wb: a[4], wr: a[5], w: a[4] + a[5], bl: a[6], blh: a[7], wf: a[8], wfh: a[9] }));
(async () => {
  const S = {}, HS = {}, BL = {}, L = {};
  for (const k of seeds) {
    const r = await M.measure([path.join(dir, 's' + k)]);
    S[k] = r.seasons['s' + k]; HS[k] = hsOf(r); BL[k] = M.hitterSide(HS[k].map((h) => Object.assign({}, h))).bloops['s' + k];
    L[k] = ledgerParts(JSON.parse(fs.readFileSync(path.join(dir, 'ledger' + k + '.json'), 'utf8')));
  }
  const n = seeds.length, infl = Math.sqrt(n / (n - 1));
  const T3 = [];
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) T3.push([seeds[a], seeds[b], seeds[c]]);
  const H = T3.map((T) => M.hitterSide([].concat(...T.map((k) => HS[k].map((h) => Object.assign({}, h))))));
  const val = (p, k) => (p.hitter ? BL[k] : p.get(S[k]));
  const mean = {};
  for (const p of R.PARTS) mean[p.id] = seeds.reduce((a, k) => a + val(p, k), 0) / n;
  const slopeMean = H.reduce((a, h) => a + h.bipSlope, 0) / H.length;
  const read = (p, k) => (p.lo + p.hi) / 2 + (val(p, k) - mean[p.id]) * infl;
  const readSlope = (ti) => (R.POOLED[0].lo + R.POOLED[0].hi) / 2 + (H[ti].bipSlope - slopeMean);
  function judge(f) {
    let fails = 0; const why = {};
    T3.forEach((T, ti) => {
      const miss = [];
      for (const k of T) for (const p of R.PARTS) if (!R.pass(p, read(p, k), f)) miss.push(p.id + '@' + k);
      if (!R.pass(R.POOLED[0], readSlope(ti), f)) miss.push('bipSlope');
      const rest = seeds.filter((k) => !T.includes(k));
      const lm = R.ledgerMisses(R.meanParts(rest.map((k) => L[k])), R.meanParts(T.map((k) => L[k])), f).filter((x) => !x.allowed);
      if (lm.length) miss.push('ledger(' + lm.map((x) => x.k).join(',') + ')');
      if (miss.length) { fails++; for (const m of miss) why[m] = (why[m] || 0) + 1; }
    });
    return { f, fails, trials: T3.length, why };
  }
  const first = judge(1);
  let f = 1, J = first;
  while (J.fails > Math.floor(T3.length / 10) && f < 5) { f = Math.round((f + 0.05) * 100) / 100; J = judge(f); }
  const fx = (x, d) => (Number.isFinite(x) ? x.toFixed(d) : '-');
  const runs = seeds.map((k) => S[k].runs), hr = seeds.map((k) => S[k].hr);
  const levels = R.LEVELS.map((p) => { const xs = seeds.map((k) => p.get(S[k])); const s = R.sd(xs); return { id: p.id, mean: xs.reduce((a, x) => a + x, 0) / n, sd: s, band: R.DRIFT_X * s * Math.sqrt(2 / 3), mlb: p.mlb }; });
  const hrDrift = R.DRIFT_X * R.sd(hr) * Math.sqrt(2 / 3);
  console.log('step 0: the unchanged engine (j3b2\'s closest point), seeds ' + seeds.join(', ') + ', one season a seed (spread only: parts re-centred on the six-seed mean)');
  console.log('part'.padEnd(34) + seeds.map((k) => ('s' + k).padStart(8)).join('') + 'mean'.padStart(8) + '  band');
  for (const p of R.PARTS) console.log(p.name.padEnd(34) + seeds.map((k) => fx(val(p, k), 3).padStart(8)).join('') + fx(mean[p.id], 3).padStart(8) + '  ' + p.lo + '-' + p.hi);
  console.log('runs a team-game'.padEnd(34) + runs.map((x) => fx(x, 3).padStart(8)).join('') + fx(runs.reduce((a, x) => a + x, 0) / n, 3).padStart(8) + '  4.3-4.6 on the mean of 25-30 (absolute, not widened)');
  console.log('Lift\'s balls-in-play slope by trial: ' + H.map((h) => fx(h.bipSlope, 2)).join(' ') + '; mean ' + fx(slopeMean, 2));
  console.log('\nthe rule as written (f = 1): ' + first.fails + ' of ' + first.trials + ' trials fail; misses: ' + JSON.stringify(first.why));
  console.log('the widened rule: f = ' + f + ', ' + J.fails + ' of ' + J.trials + ' fail; misses: ' + JSON.stringify(J.why));
  console.log('\nthe rule to judge seeds 19-21 (and 22-24) by:');
  for (const p of R.PARTS.concat(R.POOLED)) { const b = R.band(p, f); console.log('  ' + p.name.padEnd(34) + p.lo + '-' + p.hi + '  ->  ' + b[0].toFixed(3) + '-' + b[1].toFixed(3)); }
  console.log('  ' + R.RUNS.name + ': 4.3-4.6 (absolute)');
  console.log('  the ledger bar (off the list): ' + (R.LEDGER_BAR * f).toFixed(4));
  console.log('  levels, drift against the start on the same three seeds (3.5 x SD x sqrt(2/3)):');
  for (const l of levels) console.log('    ' + l.id.padEnd(10) + ' SD ' + fx(l.sd, 3) + '  band +/-' + fx(l.band, 3) + '  (six-seed mean ' + fx(l.mean, 2) + ', MLB ' + fx(l.mlb, 2) + ')');
  console.log('  HR read as drift against the start (read, not gated): +/-' + fx(hrDrift, 3));
  if (opt.json) fs.writeFileSync(opt.json, JSON.stringify({ seeds, f, first, widened: J, mean, slopeMean, perSeed: S, bloops: BL, slopes: H.map((h) => h.bipSlope),
    bands: Object.fromEntries(R.PARTS.concat(R.POOLED).map((p) => [p.id, R.band(p, f)])), ledgerBar: R.LEDGER_BAR * f, levels, hrDrift }, null, 1) + '\n');
})();
