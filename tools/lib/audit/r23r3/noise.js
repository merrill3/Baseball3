// R2.3r3 step 0, the noise check (charter 5.6): the whole pre-set rule on the unchanged engine over seeds 4-9 (never fitted).
// A trial is a triple of those seeds (20 of them), judged as the packet is judged on seeds 1-3: every season part on each of
// the three seeds, and the ledger clause on the triple pooled against the before (the starting head's pooled seeds 1-3).
// 'new' parts are read centred on the engine's own mean (rule.js); the deviation is scaled by sqrt(n/(n-1)) for the mean
// being estimated from the same seeds. The smallest common factor f (steps of 0.05) with at most 1 trial in 10 failing is
// the widened rule.
// Usage: node tools/lib/audit/r23r3/noise.js NOISE_DIR BEFORE_LEDGER.json [--seeds=4,5,6,7,8,9] [--json=FILE]
'use strict';
const fs = require('fs'), path = require('path');
const R = require('./rule');
const args = process.argv.slice(2), opt = {}, files = [];
for (const a of args) { const m = /^--([^=]+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; else files.push(a); }
const [dir, beforeFile] = files;
const seeds = (opt.seeds || '4,5,6,7,8,9').split(',');
const S = {}, Lg = {};
for (const k of seeds) {
  S[k] = JSON.parse(fs.readFileSync(path.join(dir, 'm' + k + '.json'), 'utf8')).seasons[0];
  Lg[k] = R.parts(JSON.parse(fs.readFileSync(path.join(dir, 'ledger' + k + '.json'), 'utf8')));
}
const before = R.parts(JSON.parse(fs.readFileSync(beforeFile, 'utf8')));
const n = seeds.length, infl = Math.sqrt(n / (n - 1));
const mean = {};
for (const p of R.PARTS) mean[p.id] = seeds.reduce((a, k) => a + S[k][p.id], 0) / n;
// a 'new' part's seed value as the noise check reads it: the band's centre plus the inflated deviation from the mean
const read = (p, k) => (p.kind === 'new' ? (p.lo + p.hi) / 2 + (S[k][p.id] - mean[p.id]) * infl : S[k][p.id]);
const triples = [];
for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) triples.push([seeds[a], seeds[b], seeds[c]]);
function judge(f) {
  let fails = 0; const why = {};
  for (const T of triples) {
    const miss = [];
    for (const k of T) for (const p of R.PARTS) if (!p.drift && !R.partPass(p, read(p, k), f)) miss.push(p.id + '@' + k);
    const lm = R.ledgerMisses(before, R.meanParts(T.map((k) => Lg[k])), f);
    if (lm.length) miss.push('ledger(' + lm.map((x) => x.id).join(',') + ')');
    if (miss.length) { fails++; for (const m of miss) why[m] = (why[m] || 0) + 1; }
  }
  return { f, fails, trials: triples.length, rate: fails / triples.length, why };
}
const per = seeds.map((k) => Object.assign({ seed: k }, Object.fromEntries(R.PARTS.map((p) => [p.id, S[k][p.id]]))));
console.log('the unchanged engine, seeds ' + seeds.join(', ') + ':');
for (const r of per) console.log('  ' + R.PARTS.map((p) => p.id + ' ' + r[p.id]).join(', ') + ' (seed ' + r.seed + ')');
const ledgerSingle = seeds.map((k) => ({ seed: k, worst: R.ledgerMisses(before, Lg[k], 0).slice(0, 3).map((x) => x.id + ' ' + x.move.toFixed(3)) }));
const steps = [];
let chosen = null;
for (let f = 1; f <= 4.0001; f += 0.05) {
  const j = judge(+f.toFixed(2));
  steps.push(j);
  if (!chosen && j.rate <= 0.1) chosen = j;
}
console.log('fail rate by factor:');
for (const j of steps.filter((s, i) => i < 3 || s === chosen)) console.log('  f ' + j.f.toFixed(2) + ': ' + j.fails + ' of ' + j.trials + ' ' + JSON.stringify(j.why));
const widened = chosen ? R.PARTS.filter((p) => !p.drift).map((p) => ({ id: p.id, name: p.name, mlb: [p.lo, p.hi], widened: R.band(p, chosen.f) })) : null;
if (chosen) {
  console.log('chosen factor ' + chosen.f + ' (' + chosen.fails + ' of ' + chosen.trials + ' trials fail):');
  for (const w of widened) console.log('  ' + w.name.padEnd(24) + ' ' + w.mlb.join('-') + ' -> ' + w.widened.join('-'));
  console.log('  ledger bar 0.05 -> ' + (R.LEDGER_BAR * chosen.f).toFixed(4));
} else console.log('no factor up to 4 brings the fail rate to 1 in 10');
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify({ seeds, mean, per_seed: per, ledger_worst_single_season: ledgerSingle,
  steps, chosen, widened, ledger_bar: chosen ? +(R.LEDGER_BAR * chosen.f).toFixed(4) : null }, null, 1) + '\n');
