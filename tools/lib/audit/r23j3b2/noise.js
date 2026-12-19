// R2.3j3b2 step 0, the noise check (charter 5.6, with "Level, not noise"): the whole pre-set rule (rule.js) on the unchanged engine
// (j3b's closest point, this packet's starting engine) over seeds 4-9, never fitted.
//   node noise.js DIR [--seeds=4,5,6,7,8,9] [--json=FILE]     DIR holds s<seed>/ (one-season engine caches) and ledger<seed>.json.
// A trial is a triple T of the noise seeds (all 20), judged as the packet is judged on seeds 1-3: every season part on each seed of T,
// Lift's slope on T's hitter-seasons pooled (terciles cut within T, as within seeds 1-3), the bloops on each seed with T's terciles, and
// the ledger clause on T's ledgers pooled against the other three seeds' pooled (the before's place: two triples of one engine, so a
// ledger move between them is noise only).
// A moved part (rule.js) is read centred on its band: centre + (x - the engine's mean over the noise trials) x sqrt(n / (n - 1)), n the
// six seeds (the mean is estimated from the same seeds). A part not moved is read as it is; if its mean over the six seeds sits outside
// its band it is a level (5.6): left out of the trials and the factor, judged as drift against the before at the judgement. HR (1l):
// a level where its six-seed mean sits outside 1.07-1.21, else read as moved.
// The common factor f is the smallest (steps of 0.05, from 1) with at most 1 trial in 10 failing (2 of 20).
'use strict';
const fs = require('fs'), path = require('path');
const R = require('./rule');
const M = require('./measure');
const { ledgerParts } = require('../drift/drift');
const args = process.argv.slice(2), opt = {}, files = [];
for (const a of args) { const m = /^--([^=]+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; else files.push(a); }
const dir = files[0], seeds = (opt.seeds || '4,5,6,7,8,9').split(',');

(async () => {
  const S = {}, HS = {}, L = {};
  for (const k of seeds) {
    const r = await M.measure([path.join(dir, 's' + k)]);
    S[k] = r.seasons['s' + k];
    HS[k] = r.hs.map((a) => ({ year: a[0], la: a[1], ev90: a[2], pa: a[3], wb: a[4], wr: a[5], w: a[4] + a[5], bl: a[6], blh: a[7], wf: a[8], wfh: a[9] }));
    L[k] = ledgerParts(JSON.parse(fs.readFileSync(path.join(dir, 'ledger' + k + '.json'), 'utf8')));
  }
  const n = seeds.length, infl = Math.sqrt(n / (n - 1));
  const triples = [];
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) triples.push([seeds[a], seeds[b], seeds[c]]);
  // per trial: the hitter side (slope, bloops by seed with the trial's terciles)
  const H = triples.map((T) => M.hitterSide([].concat(...T.map((k) => HS[k].map((h) => Object.assign({}, h))))));
  const val = (p, k, ti) => (p.hitter ? H[ti].bloops['s' + k] : p.get(S[k]));
  // the engine's mean of each part over the noise seeds (bloops: over every trial's seeds)
  const mean = {}, levels = [];
  for (const p of R.PARTS) {
    if (p.hitter) { let s = 0, c = 0; triples.forEach((T, ti) => T.forEach((k) => { s += val(p, k, ti); c++; })); mean[p.id] = s / c; } else mean[p.id] = seeds.reduce((a, k) => a + p.get(S[k]), 0) / n;
    const out = mean[p.id] < p.lo || mean[p.id] > p.hi;
    if (out && (!p.moved || p.id === 'hr')) levels.push(p.id);
  }
  const slopeMean = H.reduce((a, h) => a + h.bipSlope, 0) / H.length;
  for (const p of R.POOLED) if (slopeMean < p.lo || slopeMean > p.hi) levels.push(p.id);
  const read = (p, k, ti) => { const x = val(p, k, ti); return p.moved ? (p.lo + p.hi) / 2 + (x - mean[p.id]) * infl : x; };
  function judge(f) {
    let fails = 0; const why = {};
    triples.forEach((T, ti) => {
      const miss = [];
      for (const k of T) for (const p of R.PARTS) if (!levels.includes(p.id) && !R.pass(p, read(p, k, ti), f)) miss.push(p.id + '@' + k);
      for (const p of R.POOLED) if (!levels.includes(p.id) && !R.pass(p, H[ti].bipSlope, f)) miss.push(p.id);
      const rest = seeds.filter((k) => !T.includes(k));
      const lm = R.ledgerMisses(R.meanParts(rest.map((k) => L[k])), R.meanParts(T.map((k) => L[k])), f).filter((x) => !x.allowed);
      if (lm.length) miss.push('ledger(' + lm.map((x) => x.k).join(',') + ')');
      if (miss.length) { fails++; for (const m of miss) why[m] = (why[m] || 0) + 1; }
    });
    return { f, fails, trials: triples.length, why };
  }
  const first = judge(1);
  let f = 1, J = first;
  while (J.fails > Math.floor(triples.length / 10) && f < 5) { f = Math.round((f + 0.05) * 100) / 100; J = judge(f); }
  const fmt = (x, d) => (Number.isFinite(x) ? x.toFixed(d) : '-');
  console.log('the unchanged engine (j3b\'s closest point), seeds ' + seeds.join(', ') + ', one season a seed:');
  console.log('part'.padEnd(34) + seeds.map((k) => ('s' + k).padStart(8)).join('') + 'mean'.padStart(8) + '  band       moved');
  for (const p of R.PARTS) {
    const vals = p.hitter ? seeds.map((k) => { let s = 0, c = 0; triples.forEach((T, ti) => { if (T.includes(k)) { s += val(p, k, ti); c++; } }); return s / c; }) : seeds.map((k) => p.get(S[k]));
    console.log(p.name.padEnd(34) + vals.map((v) => fmt(v, 3).padStart(8)).join('') + fmt(mean[p.id], 3).padStart(8) + '  ' + p.lo + '-' + p.hi + (p.moved ? '  moved' : '') + (levels.includes(p.id) ? '  LEVEL' : ''));
  }
  console.log('Lift\'s balls-in-play slope by trial (pooled triple): ' + H.map((h) => fmt(h.bipSlope, 2)).join(' ') + '; mean ' + fmt(slopeMean, 2) + (levels.includes('bipSlope') ? '  LEVEL' : ''));
  console.log('\nthe rule as written (f = 1): ' + first.fails + ' of ' + first.trials + ' trials fail; misses: ' + JSON.stringify(first.why));
  console.log('the widened rule: f = ' + f + ', ' + J.fails + ' of ' + J.trials + ' fail; misses: ' + JSON.stringify(J.why));
  console.log('levels (left out of the factor, judged as drift against the before): ' + (levels.length ? levels.join(', ') : 'none'));
  console.log('\nthe widened rule (each band x ' + f + ' about its centre; the ledger bar ' + (R.LEDGER_BAR * f).toFixed(4) + '):');
  for (const p of R.PARTS.concat(R.POOLED)) { const b = R.band(p, f); console.log('  ' + p.name.padEnd(34) + p.lo + '-' + p.hi + '  ->  ' + b[0].toFixed(3) + '-' + b[1].toFixed(3) + (levels.includes(p.id) ? '  (a level: drift against the before instead)' : '')); }
  if (opt.json) fs.writeFileSync(opt.json, JSON.stringify({ seeds, f, first, widened: J, levels, mean, slopeMean, perSeed: S, slopes: H.map((h) => h.bipSlope),
    bands: Object.fromEntries(R.PARTS.concat(R.POOLED).map((p) => [p.id, R.band(p, f)])), ledgerBar: R.LEDGER_BAR * f }, null, 1) + '\n');
})();
