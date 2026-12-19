// R2.3r6: judges the after under r6's pre-set rule (phase2-r23.md 6.3 item 1p with r6's fixes (a)-(i); state.md 336, 337),
// written before the after's data. On each seed (13-15, or 16-18 for R5):
//  - key v2 (rescore2.js, team-level) disagrees with the engine's team-level flags (te) on under 0.2 % of runs (fix (h): B-Ref's
//    team ER is a team-level count, so the gate reads the team-level count; the pitchers' count is reported beside it);
//  - the earned share, TEAM-LEVEL, .9035-.9265;
//  - r3's corrected x1.15 table (tools/lib/audit/r23r3/rule.js, state.md 304/308) for WP, PB, balks + pickoff errors, ROE and
//    advance-only errors; total errors (ROE + advance-only + pickoff + CI + steal throw) on r3's corrected band 0.4063-0.4637
//    (Claude's default: the packet's text writes 0.406-0.474 and names r3's corrected table, whose upper end is 0.4637; the
//    stricter is judged, the value is printed against both);
//  - catcher's interference 0.010-0.028; steal-throw errors 0.004-0.018 (fix (b));
//  - runs and HR as drift against the before on the same seeds (fix (a)): the drift guard's league band, 3.5 x the base's SD
//    x sqrt(2/3) (r5's form);
//  - the ledger as r3's (bar 0.0575 outside the exempt list; class.FB_HR as drift), with the new play class exempt (fix (g):
//    catcher's interference lands in class 'other'; the steal throw is between pitches, in the running part, already exempt).
// gametest and test.js are run and read separately (run.sh doesn't run them).
// Usage: node tools/lib/audit/r23r6/judge.js AFTER_DIR BEFORE_DIR [--seeds=13,14,15] [--json=FILE]
'use strict';
const fs = require('fs'), path = require('path');
const R = require('../r23r3/rule');
const base = require('../drift/base-r23.json');
const args = process.argv.slice(2), opt = {}, files = [];
for (const a of args) { const m = /^--(\w+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; else files.push(a); }
const [dir, bdir] = files;
const seeds = (opt.seeds || '13,14,15').split(',').map(Number), F = 1.15, KEY_BAR = 0.2;
const read = (d, f) => JSON.parse(fs.readFileSync(path.join(d, f), 'utf8'));
const M = {}, MB = {};
for (const k of seeds) { M[k] = read(dir, 'm' + k + '.json').seasons[0]; MB[k] = read(bdir, 'm' + k + '.json').seasons[0]; }
const PARTS = [];
for (const p of R.PARTS) if (['wp_tg', 'pb_tg', 'bkpoe_tg', 'roe_tg', 'adv_tg', 'errors_tg'].indexOf(p.id) >= 0) { const b = R.band(p, F); PARTS.push({ id: p.id, name: p.name, lo: b[0], hi: b[1] }); }
PARTS.push({ id: 'earned_share_team', name: 'earned share (team)', lo: 0.9035, hi: 0.9265 });
PARTS.push({ id: 'ci_tg', name: 'catcher\'s interference', lo: 0.010, hi: 0.028 });
PARTS.push({ id: 'sbe_tg', name: 'steal-throw errors', lo: 0.004, hi: 0.018 });
const out = { seeds, parts: [], drift: [], ledger: null, key: [], verdict: null };
let allPass = true;
for (const p of PARTS) {
  const by = seeds.map((k) => M[k][p.id]), pass = by.every((x) => x >= p.lo - 1e-9 && x <= p.hi + 1e-9);
  const bef = seeds.map((k) => MB[k][p.id === 'earned_share_team' ? 'earned_share' : p.id]);
  out.parts.push({ id: p.id, name: p.name, by_seed: by, band: [p.lo, p.hi], pass, before: bef });
  if (!pass) allPass = false;
}
out.total_errors_packet_text = { band: [0.406, 0.474], pass: seeds.every((k) => M[k].errors_tg >= 0.406 && M[k].errors_tg <= 0.474) };
// runs and HR as drift (fix (a))
const lr = base.league_rule;
for (const [id, key, mk] of [['runs', 'league|league.runs', 'runs_tg'], ['HR', 'league|league.hr', 'hr_tg']]) {
  const v = base.values[key], band = lr.x * v.sd * Math.sqrt(2 / seeds.length);
  const a = seeds.map((k) => M[k][mk]), b = seeds.map((k) => MB[k][mk]);
  const am = a.reduce((s, x) => s + x, 0) / a.length, bm = b.reduce((s, x) => s + x, 0) / b.length;
  const d = { id, after: a, before: b, after_mean: am, before_mean: bm, move: am - bm, band, pass: Math.abs(am - bm) <= band };
  out.drift.push(d); if (!d.pass) allPass = false;
}
// the ledger
const exempt = (id) => R.exempt(id) || /^class\.other\./.test(id);
const lb = R.parts(read(bdir, 'ledger.json')), la = R.parts(read(dir, 'ledger.json'));
const bar = R.LEDGER_BAR * F, misses = [];
for (const id of new Set(Object.keys(lb).concat(Object.keys(la)))) { const d = (la[id] || 0) - (lb[id] || 0); if (Math.abs(d) > bar && !exempt(id) && !R.driftId(id)) misses.push({ id, move: d }); }
const lrl = base.ledger_rule, fb = [];
for (const id of Object.keys(la)) {
  if (!R.driftId(id)) continue;
  const v = base.values['ledger|' + id.replace(/\.(rate|context|advance)$/, '|$1')];
  const band = v && v.sd > 0 ? lrl.x * v.sd * Math.sqrt(2 / seeds.length) : Math.max(lrl.floor_rel * Math.abs(v ? v.base : 0), lrl.floor_abs);
  const move = (la[id] || 0) - (lb[id] || 0);
  fb.push({ id, move, band, pass: Math.abs(move) <= band });
}
const largest = Object.keys(la).map((id) => ({ id, move: (la[id] || 0) - (lb[id] || 0) })).sort((a, b) => Math.abs(b.move) - Math.abs(a.move)).slice(0, 14)
  .map((x) => ({ id: x.id, move: +x.move.toFixed(4), exempt: exempt(x.id), drift: R.driftId(x.id) }));
out.ledger = { bar: +bar.toFixed(4), misses, fb_hr: fb, largest, pass: !misses.length && fb.every((d) => d.pass) };
if (!out.ledger.pass) allPass = false;
// key v2
for (const k of seeds) {
  const o = M[k].oracle;
  const row = { seed: k, runs: o.runs, disagree: o.disagree, pct: o.disagree_pct, pass: o.disagree_pct < KEY_BAR, by_kind: o.by_kind,
    count_mismatch_halves: o.count_mismatch_halves, pitchers_pct: o.pitchers.disagree_pct, pitchers_by_kind: o.pitchers.by_kind };
  out.key.push(row); if (!row.pass) allPass = false;
}
out.verdict = allPass ? 'every part passes' : 'misses: ' + [].concat(out.parts.filter((p) => !p.pass).map((p) => p.name), out.drift.filter((d) => !d.pass).map((d) => d.id + ' drift'),
  out.ledger.pass ? [] : ['ledger'], out.key.filter((r) => !r.pass).map((r) => 'key v2 seed ' + r.seed)).join(', ');
const f4 = (x) => (typeof x === 'number' ? +x.toFixed(4) : x);
for (const p of out.parts) console.log(p.name.padEnd(26) + p.by_seed.map(f4).join(' / ').padEnd(30) + (p.pass ? 'pass' : 'MISS') + ' [' + p.band.join('-') + ']   before ' + p.before.map(f4).join(' / '));
console.log('total errors on the packet\'s written 0.406-0.474: ' + (out.total_errors_packet_text.pass ? 'pass' : 'MISS'));
for (const d of out.drift) console.log((d.id + ' (drift)').padEnd(26) + d.after.map(f4).join(' / ').padEnd(30) + (d.pass ? 'pass' : 'MISS') + ': mean ' + f4(d.after_mean) + ' vs before ' + f4(d.before_mean) + ' (' + f4(d.move) + ', band ' + f4(d.band) + ')');
console.log('ledger (bar ' + out.ledger.bar + '): ' + (misses.length ? misses.map((m) => m.id + ' ' + m.move.toFixed(3)).join(', ') : 'no miss') + '; FB_HR drift: ' + fb.map((d) => d.id + ' ' + d.move.toFixed(4) + ' (band ' + d.band.toFixed(3) + ') ' + (d.pass ? 'pass' : 'MISS')).join(', '));
console.log('largest ledger moves: ' + largest.map((x) => x.id + ' ' + x.move + (x.exempt ? ' (exempt)' : x.drift ? ' (drift)' : '')).join(', '));
for (const r of out.key) console.log('key v2 seed ' + r.seed + ': ' + r.disagree + ' of ' + r.runs + ' (' + r.pct + ' %) ' + (r.pass ? 'pass' : 'MISS') + '; vs the pitchers\' flags ' + r.pitchers_pct + ' % ' + JSON.stringify(r.pitchers_by_kind) + (r.disagree ? ' ' + JSON.stringify(r.by_kind) : ''));
console.log('verdict: ' + out.verdict);
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify(out, null, 1) + '\n');
