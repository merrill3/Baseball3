'use strict';
// R2.3s2 (state.md 257): a "before" base for the drift guard on this packet's starting head. The pinned base (base-r23.json)
// predates R2.3s3 and R2.3m, so its values are replaced by a run on the starting head (driftcheck.js make: ladders seed 1, seasontest
// seeds 1-3, the run ledger), and its bands are kept (they are noise widths, not levels). Only the seeds the run holds are changed:
// the ladders' reference seed 1, the league line's seeds 1-3 (the run seeds; seeds 4-9 feed only the SD), the ledger's base value.
//   node tools/lib/audit/r23s2/rebase.js BASE.json BEFORE_RUN.json OUT.json
const fs = require('fs');
const D = require('../drift/drift');
const [bf, rf, of] = process.argv.slice(2);
const base = JSON.parse(fs.readFileSync(bf, 'utf8')), run = JSON.parse(fs.readFileSync(rf, 'utf8'));
const a = D.flatten(run), out = JSON.parse(JSON.stringify(base));
let n = { ladder: 0, league: 0, season: 0, ledger: 0, kept: 0 };
for (const key in out.values) {
  const v = out.values[key];
  if (v.src === 'bat' || v.src === 'pitch') {
    if (a.values[key] === undefined) { n.kept++; continue; }
    v.base = a.values[key]; if (v.seeds) v.seeds[out.ref_seed] = a.values[key]; n.ladder++;
  } else if (v.src === 'league') {
    for (const s of Object.keys(run.seasons)) { const x = a.values['season' + s + '|' + v.row]; if (x !== undefined && v.seeds[s] !== undefined) v.seeds[s] = x; }
    n.league++;
  } else if (v.src === 'season') {
    if (a.values[key] === undefined) { n.kept++; continue; }
    v.base = a.values[key]; n.season++;
  } else if (v.src === 'ledger') {
    const k = key.slice(7), x = run.ledger.parts[k];
    v.base = x !== undefined ? x : /^(roll|class|group)\./.test(k) ? 0 : v.base; n.ledger++;
  }
}
for (const src of ['bat', 'pitch']) {
  for (const k in out.verdicts) if (k.startsWith(src + '|')) delete out.verdicts[k];
  for (const k in out.shape) if (k.startsWith(src + '|')) delete out.shape[k];
  for (const k in out.text) if (k.startsWith(src + '|')) delete out.text[k];
}
Object.assign(out.verdicts, a.verdicts); Object.assign(out.shape, a.shape); Object.assign(out.text, a.text);
for (const src of ['bat', 'pitch']) { const c = { pass: 0, miss: 0, nb: 0 }; for (const k in a.verdicts) if (k.startsWith(src + '|')) { const x = a.verdicts[k]; if (x === 'pass') c.pass++; else if (x === 'miss') c.miss++; else if (/not built|nb/.test(x)) c.nb++; } out.counts[src] = c; }
out.note = 'R2.3s2 before (state.md 257): ' + base.note + '; values replaced by a run on the packet\'s starting head (' + rf + '), bands kept';
fs.writeFileSync(of, JSON.stringify(out, null, 1) + '\n');
console.log('rebased ' + JSON.stringify(n) + ' -> ' + of);
