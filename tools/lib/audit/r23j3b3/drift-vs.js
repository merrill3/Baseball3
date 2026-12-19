// R2.3j3b3: the drift check of AFTER against a before (r23j3b2/drift-before.js's method: the pinned base's bands and rules, every value
// replaced by the before's), on the judged seeds: each run dir from run.sh (bat.json, pitch.json, season<seed>.json, ledger<seed>.json);
// the seasons are relabelled 1-3 (the base's league slots) in order, the ledgers pooled by the mean of their parts.
//   node drift-vs.js BEFORE_DIR AFTER_DIR "19 20 21" [--skip-time]
'use strict';
const fs = require('fs'), path = require('path');
const D = require('../drift/drift');
const R = require('./rule');
const [bd, ad, sl] = process.argv.slice(2).filter((s) => !s.startsWith('--'));
const seeds = sl.split(/\s+/), skipTime = process.argv.includes('--skip-time');
const rd = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
function runOf(d) {
  const seasons = seeds.map((s, i) => Object.assign({}, rd(path.join(d, 'season' + s + '.json')), { seed: String(i + 1) }));
  const parts = R.meanParts(seeds.map((s) => D.ledgerParts(rd(path.join(d, 'ledger' + s + '.json')))));
  const L0 = rd(path.join(d, 'ledger' + seeds[0] + '.json'));
  return D.makeRun(rd(path.join(d, 'bat.json')), rd(path.join(d, 'pitch.json')), seasons, { seeds: ['1', '2', '3'], years: L0.inputs && L0.inputs.years ? L0.inputs.years.slice() : null, parts });
}
const base = rd(path.join(__dirname, '../drift/base-r23.json')), before = runOf(bd), after = runOf(ad);
const b = D.flatten(before);
for (const k in base.values) {
  const v = base.values[k];
  if (v.src === 'ledger') { const p = before.ledger.parts[k.slice(7)]; if (p !== undefined) v.base = p; continue; }
  if (v.src === 'league') { for (const s of ['1', '2', '3']) { const x = b.values['season' + s + '|' + v.row]; if (x !== undefined) v.seeds[s] = x; } continue; }
  if (b.values[k] !== undefined) v.base = b.values[k];
}
base.verdicts = b.verdicts; base.shape = b.shape;
for (const src of ['bat', 'pitch']) { const c = { pass: 0, miss: 0, nb: 0 }; for (const k in b.verdicts) if (k.split('|')[0] === src) { const v = b.verdicts[k]; if (v === 'pass') c.pass++; else if (v === 'miss') c.miss++; else if (/not built|nb/.test(v)) c.nb++; } base.counts[src] = c; }
const res = D.compare(base, after, [], { skipTime });
console.log('the drift check against ' + bd + ' (the pinned base\'s bands, the before\'s values; seeds ' + seeds.join(', ') + ' as the league slots 1-3):');
console.log(D.text(res, base, { skipTime }));
