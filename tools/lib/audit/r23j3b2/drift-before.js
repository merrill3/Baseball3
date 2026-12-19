// R2.3j3b2: the drift check against the before (the starting head's run, drift.sh before), not the pinned base. The pinned base's bands
// and rules are kept (tools/lib/audit/drift/base-r23.json); every value it compares is replaced by the before's: the ladders' values,
// verdicts and shapes (seed 1), the league line's seeds 1-3 (so the mean of seeds 1-3 is the before's), the ledger's parts.
//   node drift-before.js BEFORE_RUN.json AFTER_RUN.json [--skip-time]   (driftcheck.js make outputs)
'use strict';
const fs = require('fs'), path = require('path');
const D = require('../drift/drift');
const [bf, af] = process.argv.slice(2).filter((s) => !s.startsWith('--'));
const rd = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const base = rd(path.join(__dirname, '../drift/base-r23.json')), before = rd(bf), after = rd(af);
const b = D.flatten(before);
for (const k in base.values) {
  const v = base.values[k];
  if (v.src === 'ledger') { const p = before.ledger.parts[k.slice(7)]; if (p !== undefined) v.base = p; continue; }
  if (v.src === 'league') { for (const s of ['1', '2', '3']) { const x = b.values['season' + s + '|' + v.row]; if (x !== undefined) v.seeds[s] = x; } continue; }
  if (b.values[k] !== undefined) v.base = b.values[k];
}
base.verdicts = b.verdicts; base.shape = b.shape;
for (const src of ['bat', 'pitch']) { const c = { pass: 0, miss: 0, nb: 0 }; for (const k in b.verdicts) if (k.split('|')[0] === src) { const v = b.verdicts[k]; if (v === 'pass') c.pass++; else if (v === 'miss') c.miss++; else if (/not built|nb/.test(v)) c.nb++; } base.counts[src] = c; }
const res = D.compare(base, after, [], { skipTime: process.argv.includes('--skip-time') });
console.log('the drift check against the before (the pinned base\'s bands, the before\'s values):');
console.log(D.text(res, base, { skipTime: process.argv.includes('--skip-time') }));
