// R2.3r3: judges the after (seeds 1-3) under both tables, side by side (the owner's ruling, Dec 18 18:35 UTC): the x1.75 table
// committed first (2afebcf: every part banded, HR and class.FB_HR included, ledger bar 0.0875) and the corrected x1.15 table
// (2e4b7ae, state.md 308: HR and class.FB_HR judged as drift by driftcheck, ledger bar 0.0575). A part passes only if both pass.
// Usage: node tools/lib/audit/r23r3/judge.js AFTER_DIR BEFORE_LEDGER.json [--json=FILE]
'use strict';
const fs = require('fs');
const R = require('./rule');
const args = process.argv.slice(2), opt = {}, files = [];
for (const a of args) { const m = /^--(\w+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; else files.push(a); }
const [dir, beforeFile] = files;
const seeds = [1, 2, 3];
const M = {};
for (const k of seeds) { const j = JSON.parse(fs.readFileSync(dir + '/m' + k + '.json', 'utf8')); M[k] = j.seasons ? j.seasons[0] : j; }
const before = R.parts(JSON.parse(fs.readFileSync(beforeFile, 'utf8')));
const after = R.parts(JSON.parse(fs.readFileSync(dir + '/ledger.json', 'utf8')));
const T = { 'x1.75': { f: 1.75, hrBand: true }, 'x1.15': { f: 1.15, hrBand: false } };
const out = { seeds: {}, parts: [], ledger: {} };
for (const p of R.PARTS) {
  const row = { id: p.id, name: p.name, by_seed: seeds.map((k) => M[k][p.id]) };
  for (const [name, t] of Object.entries(T)) {
    if (p.drift && !t.hrBand) { row[name] = 'drift (driftcheck)'; continue; }
    const b = R.band(p, t.f);
    row[name] = { band: b, pass: row.by_seed.every((x) => R.partPass(p, x, t.f)) };
  }
  out.parts.push(row);
}
for (const [name, t] of Object.entries(T)) {
  let miss = R.ledgerMisses(before, after, t.f);
  if (t.hrBand) { // the first table had no drift carve-out: add the FB_HR parts back
    const bar = R.LEDGER_BAR * t.f;
    for (const id of Object.keys(after)) if (R.driftId(id) && Math.abs((after[id] || 0) - (before[id] || 0)) > bar) miss.push({ id, before: before[id], after: after[id], move: after[id] - before[id] });
  }
  out.ledger[name] = { bar: +(R.LEDGER_BAR * t.f).toFixed(4), misses: miss };
}
const moved = Object.keys(after).map((id) => ({ id, move: (after[id] || 0) - (before[id] || 0) })).sort((a, b) => Math.abs(b.move) - Math.abs(a.move)).slice(0, 12);
out.ledger.largest_moves = moved.map((x) => ({ id: x.id, move: +x.move.toFixed(4), exempt: R.exempt(x.id), drift: R.driftId(x.id) }));
for (const r of out.parts) {
  const cell = (c) => (typeof c === 'string' ? c : (c.pass ? 'pass' : 'MISS') + ' [' + c.band.join('-') + ']');
  console.log(r.name.padEnd(24) + r.by_seed.join(' / ').padEnd(28) + ' x1.75 ' + cell(r['x1.75']).padEnd(26) + ' x1.15 ' + cell(r['x1.15']));
}
for (const name of Object.keys(T)) console.log('ledger ' + name + ' (bar ' + out.ledger[name].bar + '): ' + (out.ledger[name].misses.length ? out.ledger[name].misses.map((m) => m.id + ' ' + m.move.toFixed(3)).join(', ') : 'pass'));
console.log('largest ledger moves: ' + out.ledger.largest_moves.map((x) => x.id + ' ' + x.move + (x.exempt ? ' (exempt)' : x.drift ? ' (drift)' : '')).join(', '));
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify(out, null, 1) + '\n');
