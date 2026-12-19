// R2.3r5: judges the after on the fresh seeds 10-12 under r5's pre-set rule (phase2-r23.md 6.3 item 1m; state.md 322, 321):
// r3's corrected x1.15 table (tools/lib/audit/r23r3/rule.js, state.md 304/308) for WP, PB, balks + pickoff errors, ROE,
// advance-only errors, total errors, runs and the earned share (.9035-.9265), each seed; HR as drift against the before on
// seeds 10-12 (the drift guard's league band: 3.5 x the base's SD x sqrt(2/3)); the ledger as r3's (bar 0.0575 outside the
// exempt list, class.FB_HR judged as drift with the base's ledger band, 4 x SD x sqrt(2/3)); the answer key under 0.2 % of
// runs on each seed. The key's line is printed as measured (the rule's) and, beside it, without the kinds the report names
// as readings for the architect (9.16(i) the reliever's clause, the walk-off play): those numbers are information, not a
// second rule.  Usage: node tools/lib/audit/r23r5/judge.js AFTER_DIR BEFORE_DIR [--json=FILE]
'use strict';
const fs = require('fs'), path = require('path');
const R = require('../r23r3/rule');
const base = require('../drift/base-r23.json');
const args = process.argv.slice(2), opt = {}, files = [];
for (const a of args) { const m = /^--(\w+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; else files.push(a); }
const [dir, bdir] = files;
const seeds = [10, 11, 12], F = 1.15, KEY_BAR = 0.2;
const read = (d, f) => JSON.parse(fs.readFileSync(path.join(d, f), 'utf8'));
const M = {}, MB = {};
for (const k of seeds) { M[k] = read(dir, 'm' + k + '.json').seasons[0]; MB[k] = read(bdir, 'm' + k + '.json').seasons[0]; }
const out = { seeds, factor: F, parts: [], hr: null, ledger: null, key: [], verdict: null };
let allPass = true;
for (const p of R.PARTS) {
  if (p.drift) continue;
  const by = seeds.map((k) => M[k][p.id]), b = R.band(p, F), pass = by.every((x) => R.partPass(p, x, F));
  out.parts.push({ id: p.id, name: p.name, by_seed: by, band: b, pass, before: seeds.map((k) => MB[k][p.id]) });
  if (!pass) allPass = false;
}
// HR as drift (state.md 308): the mean of seasontest's HR on seeds 10-12, after against before
const meanHR = (m) => seeds.reduce((a, k) => a + m[k].hr_tg, 0) / seeds.length;
const vHR = base.values['league|league.hr'], lr = base.league_rule;
const hrBand = lr.x * vHR.sd * Math.sqrt(2 / seeds.length);
out.hr = { after: seeds.map((k) => M[k].hr_tg), before: seeds.map((k) => MB[k].hr_tg), after_mean: meanHR(M), before_mean: meanHR(MB), band: hrBand };
out.hr.move = out.hr.after_mean - out.hr.before_mean; out.hr.pass = Math.abs(out.hr.move) <= hrBand;
if (!out.hr.pass) allPass = false;
// the ledger
const lb = R.parts(read(bdir, 'ledger.json')), la = R.parts(read(dir, 'ledger.json'));
const misses = R.ledgerMisses(lb, la, F), lrl = base.ledger_rule, drift = [];
for (const id of Object.keys(la)) {
  if (!R.driftId(id)) continue;
  const v = base.values['ledger|' + id.replace(/\.(rate|context|advance)$/, '|$1')];
  const band = v && v.sd > 0 ? lrl.x * v.sd * Math.sqrt(2 / seeds.length) : Math.max(lrl.floor_rel * Math.abs(v ? v.base : 0), lrl.floor_abs);
  const move = (la[id] || 0) - (lb[id] || 0);
  drift.push({ id, before: lb[id], after: la[id], move, band, pass: Math.abs(move) <= band });
}
const largest = Object.keys(la).map((id) => ({ id, move: (la[id] || 0) - (lb[id] || 0) })).sort((a, b) => Math.abs(b.move) - Math.abs(a.move)).slice(0, 14)
  .map((x) => ({ id: x.id, move: +x.move.toFixed(4), exempt: R.exempt(x.id), drift: R.driftId(x.id) }));
out.ledger = { bar: +(R.LEDGER_BAR * F).toFixed(4), misses, fb_hr: drift, largest, pass: !misses.length && drift.every((d) => d.pass) };
if (!out.ledger.pass) allPass = false;
// the answer key
const DISPUTE = /more than one pitcher|the walk-off play/;
for (const k of seeds) {
  const o = M[k].oracle;
  const disputed = Object.entries(o.by_kind).filter(([kind]) => DISPUTE.test(kind)).reduce((a, [, n]) => a + n, 0);
  const row = { seed: k, runs: o.runs, disagree: o.disagree, pct: o.disagree_pct, pass: o.disagree_pct < KEY_BAR,
    one_pitcher_pct: o.one_pitcher_disagree_pct, disputed, rest: o.disagree - disputed, rest_pct: +(100 * (o.disagree - disputed) / o.runs).toFixed(3), by_kind: o.by_kind };
  out.key.push(row);
  if (!row.pass) allPass = false;
}
out.verdict = allPass ? 'every part passes' : 'misses: ' + [].concat(out.parts.filter((p) => !p.pass).map((p) => p.name), out.hr.pass ? [] : ['HR drift'],
  out.ledger.pass ? [] : ['ledger'], out.key.filter((r) => !r.pass).map((r) => 'answer key seed ' + r.seed)).join(', ');
const f4 = (x) => (typeof x === 'number' ? +x.toFixed(4) : x);
for (const p of out.parts) console.log(p.name.padEnd(24) + p.by_seed.map(f4).join(' / ').padEnd(30) + (p.pass ? 'pass' : 'MISS') + ' [' + p.band.join('-') + ']   before ' + p.before.map(f4).join(' / '));
console.log('HR (drift)'.padEnd(24) + out.hr.after.map(f4).join(' / ').padEnd(30) + (out.hr.pass ? 'pass' : 'MISS') + ': mean ' + f4(out.hr.after_mean) + ' vs before ' + f4(out.hr.before_mean) + ' (' + f4(out.hr.move) + ', band ' + f4(hrBand) + ')');
console.log('ledger (bar ' + out.ledger.bar + '): ' + (misses.length ? misses.map((m) => m.id + ' ' + m.move.toFixed(3)).join(', ') : 'no miss') + '; FB_HR drift: ' + drift.map((d) => d.id + ' ' + d.move.toFixed(4) + ' (band ' + d.band.toFixed(3) + ') ' + (d.pass ? 'pass' : 'MISS')).join(', '));
console.log('largest ledger moves: ' + largest.map((x) => x.id + ' ' + x.move + (x.exempt ? ' (exempt)' : x.drift ? ' (drift)' : '')).join(', '));
for (const r of out.key) console.log('answer key seed ' + r.seed + ': ' + r.disagree + ' of ' + r.runs + ' (' + r.pct + ' %) ' + (r.pass ? 'pass' : 'MISS') + '; one pitcher ' + r.one_pitcher_pct + ' %; without the named readings ' + r.rest + ' (' + r.rest_pct + ' %); ' + JSON.stringify(r.by_kind));
console.log('verdict: ' + out.verdict);
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify(out, null, 1) + '\n');
