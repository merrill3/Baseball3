'use strict';
/* coupling/append.js: a packet adds its own sweep rows to coupling.json (T2, state.md 334).
 *
 * METHOD (written first):
 *  Usage: node tools/lib/audit/coupling/append.js <rows.json> [--check]
 *  rows.json: {
 *    "sweep":  { "id": "k4g", "report": "340", "head": "<commit>", "checksum": "405e6d40",   // checksum needed only if head is not in the repo
 *                "seeds": "1-3", "base": "the before", "source": "tools/lib/audit/r23k4g/out/" },
 *    "new_numbers": [ { "id": "...", "label": "...", "unit": "...", "gate": "...", "source": "state 3xx" } ],   // optional
 *    "new_levers":  [ { "id": "...", "label": "...", "kind": "tune|new_key|tweak|emulated|combo", "unit": "...", "owner_choice": false } ],  // optional
 *    "rows": [ { "lever": "SWING.depthLoss", "number": "runs", "from": 0, "to": 1,           // from/to numbers: per_unit is computed
 *                "step": "text (if from/to are not both numbers)", "before": 4.45, "after": 4.52,
 *                "delta": 0.07,                                                               // OR give delta alone when only the change is printed
 *                "point": "...", "seeds": "...", "approx": false, "note": "..." } ]
 *  }
 *  Every row is validated (schema.js): the lever and the gated number must exist (or be added in
 *  new_levers / new_numbers in the same file), report is a state.md section number, head a commit hash,
 *  delta must equal after - before. A row that repeats (sweep, lever, number, point, step, seeds) is
 *  refused: re-appending a packet never doubles its rows. `stale` is worked out here the same way
 *  compile.js does (js/ at the head vs this checkout; else the checksum), so a row added now is
 *  current and ages as js/ changes: run `node tools/lib/audit/coupling/append.js --restale` after
 *  a merge that changes play, to re-mark every row against the new head (nothing is dropped).
 *  --check validates and prints what would be added, writing nothing.
 *  After a write, coupling.md is rebuilt by render.js.
 */
const fs = require('fs');
const path = require('path');
const cp = require('child_process');
const { validateRow } = require('./schema');
const ROOT = path.resolve(__dirname, '../../../..');
const FILE = path.join(__dirname, 'coupling.json');

function headStatus(h, checksum, current) {
  let inRepo = true, same = null;
  try { cp.execSync('git cat-file -e ' + h, { cwd: ROOT, stdio: 'ignore' }); } catch (e) { inRepo = false; }
  if (inRepo) { try { cp.execSync('git diff --quiet ' + h + ' HEAD -- js', { cwd: ROOT, stdio: 'ignore' }); same = true; } catch (e) { same = false; } }
  const stale = inRepo ? !same : checksum !== current;
  return { in_repo: inRepo, js_identical_to_current: inRepo ? same : null, checksum: checksum || null, stale,
    reason: inRepo ? (same ? 'js/ identical to the head this map was built on' : 'js/ differs from the head this map was built on') : 'head not in the repo; ' + (checksum === current ? 'checksum matches' : 'engine checksum ' + checksum + ' differs from ' + current) };
}

const args = process.argv.slice(2);
const check = args.includes('--check');
const j = JSON.parse(fs.readFileSync(FILE, 'utf8'));

if (args.includes('--restale')) {
  const head = cp.execSync('git rev-parse --short HEAD', { cwd: ROOT }).toString().trim();
  const cs = process.env.COUPLING_CHECKSUM || j.built_on.checksum;
  j.built_on = { head, checksum: cs };
  for (const h of Object.keys(j.heads)) j.heads[h] = headStatus(h, j.heads[h].checksum, cs);
  for (const L of Object.values(j.levers)) for (const r of L.entries) r.stale = j.heads[r.head] ? j.heads[r.head].stale : true;
  fs.writeFileSync(FILE, JSON.stringify(j, null, 1) + '\n');
  console.log('re-marked against', head, '(checksum ' + cs + '; set COUPLING_CHECKSUM if play changed)');
  require('./render.js');
  process.exit(0);
}

const file = args.find((a) => !a.startsWith('--'));
if (!file) { console.error('usage: append.js <rows.json> [--check] | --restale'); process.exit(2); }
const inp = JSON.parse(fs.readFileSync(file, 'utf8'));
const errs = [];
const sw = inp.sweep || {};
for (const k of ['id', 'report', 'head']) if (!sw[k]) errs.push('sweep.' + k + ' missing');
if (sw.id && j.sweeps[sw.id] && !args.includes('--replace')) errs.push('sweep "' + sw.id + '" is already in the map (use --replace to drop its rows and add these)');
for (const n of inp.new_numbers || []) { if (!n.id || !n.label) errs.push('new_numbers needs id and label'); else if (j.gated_numbers[n.id]) errs.push('number ' + n.id + ' exists'); }
for (const l of inp.new_levers || []) { if (!l.id || !l.label || !l.kind) errs.push('new_levers needs id, label, kind'); else if (j.levers[l.id]) errs.push('lever ' + l.id + ' exists'); }
const numbers = Object.assign({}, j.gated_numbers); for (const n of inp.new_numbers || []) numbers[n.id] = n;
const levers = Object.assign({}, j.levers); for (const l of inp.new_levers || []) levers[l.id] = l;
if (errs.length) { console.error(errs.join('\n')); process.exit(1); }

const hs = headStatus(sw.head, sw.checksum, j.built_on.checksum);
const key = (r) => [r.sweep, r.lever, r.number, r.point || '', r.step || '', r.seeds || ''].join('|');
const have = new Set(); for (const L of Object.values(j.levers)) for (const r of L.entries) if (!(args.includes('--replace') && r.sweep === sw.id)) have.add(key(r));
const rows = [];
for (const x of inp.rows || []) {
  const r = { lever: x.lever, number: x.number, sweep: sw.id, report: String(sw.report), head: sw.head, stale: hs.stale,
    seeds: x.seeds || sw.seeds || null, point: x.point || null, base: x.base || sw.base || null,
    from: typeof x.from === 'number' ? x.from : null, to: typeof x.to === 'number' ? x.to : null,
    step: (typeof x.from === 'number' && typeof x.to === 'number') ? null : (x.step || (x.from !== undefined ? String(x.from) + ' -> ' + String(x.to) : null)),
    before: x.before === undefined ? null : x.before, after: x.after === undefined ? null : x.after,
    delta: x.delta !== undefined ? x.delta : (x.before != null && x.after != null ? +(x.after - x.before).toFixed(5) : null), per_unit: null,
    approx: !!x.approx, source: x.source || sw.source || null, note: x.note || null };
  if (r.delta != null && r.from != null && r.to != null && r.to !== r.from && !x.noPerUnit) r.per_unit = +(r.delta / (r.to - r.from)).toFixed(5);
  const e = validateRow(r, numbers, levers);
  if (have.has(key(r))) e.push('duplicate of a row already in the map');
  if (e.length) errs.push((x.lever || '?') + '/' + (x.number || '?') + ': ' + e.join('; ')); else rows.push(r);
}
if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
if (check) { console.log('ok:', rows.length, 'rows would be added to', sw.id, '(' + (hs.stale ? 'STALE' : 'current') + ')'); process.exit(0); }
if (args.includes('--replace') && j.sweeps[sw.id]) { for (const L of Object.values(j.levers)) L.entries = L.entries.filter((r) => r.sweep !== sw.id); }
for (const n of inp.new_numbers || []) j.gated_numbers[n.id] = { label: n.label, unit: n.unit || '', gate: n.gate || '', source: n.source || '' };
for (const l of inp.new_levers || []) j.levers[l.id] = { label: l.label, kind: l.kind, unit: l.unit || '', owner_choice: !!l.owner_choice, entries: [] };
for (const r of rows) j.levers[r.lever].entries.push(r);
j.heads[sw.head] = hs;
j.sweeps[sw.id] = { report: String(sw.report), head: sw.head, rows: rows.length };
for (const n of inp.noise || []) j.noise.push(n);
fs.writeFileSync(FILE, JSON.stringify(j, null, 1) + '\n');
console.log('appended', rows.length, 'rows to', sw.id);
require('./render.js');
