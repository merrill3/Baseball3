// R2.3j3b2: the judgement. The pre-set rule (rule.js), widened by step 0's factor (out/noise/noise.json), on seeds 1-3.
//   node judge.js AFTER_DIR BEFORE_DIR [--json=FILE] [--beside=FIT.json]
// AFTER_DIR / BEFORE_DIR: drift.sh outputs (measure.json; ledger1-3.json, one season each). Every season part on each seed; Lift's
// balls-in-play slope on seeds 1-3 pooled; the ledger on seeds 1-3 pooled (the mean of the one-season ledgers' parts) against the
// before's, parts off (iii)'s list moving more than the widened bar fail. HR on its band as written (step 0: a level, not widened).
// --beside: a measure.json of the same engine on other seeds (seeds 4-6), shown beside HR (1l). Exit 1 when a part fails.
'use strict';
const fs = require('fs'), path = require('path');
const R = require('./rule');
const { ledgerParts } = require('../drift/drift');
const args = process.argv.slice(2), opt = {}, files = [];
for (const a of args) { const m = /^--([^=]+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; else files.push(a); }
const [ad, bd] = files;
const rd = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const N = rd(path.join(__dirname, 'out/noise/noise.json')), f = N.f;
const A = rd(path.join(ad, 'measure.json')), B = rd(path.join(bd, 'measure.json'));
const seeds = ['s1', 's2', 's3'];
const led = (d) => R.meanParts([1, 2, 3].map((s) => ledgerParts(rd(path.join(d, 'ledger' + s + '.json')))));
const fx = (x, d) => (Number.isFinite(x) ? x.toFixed(d) : '-');
const rows = [], fails = [];
for (const p of R.PARTS) {
  const asLevel = N.levels.includes(p.id); // HR: its band as written
  const ff = asLevel ? 1 : f, [lo, hi] = R.band(p, ff);
  const vals = seeds.map((s) => (p.hitter ? A.hitters.bloops[s] : p.get(A.seasons[s])));
  const bef = seeds.map((s) => (p.hitter ? B.hitters.bloops[s] : p.get(B.seasons[s])));
  const ok = vals.map((v) => R.pass(p, v, ff)), okW = vals.map((v) => R.pass(p, v, 1));
  if (ok.includes(false)) fails.push(p.id);
  rows.push({ id: p.id, name: p.name, band: [lo, hi], written: [p.lo, p.hi], vals, before: bef, pass: !ok.includes(false), passWritten: !okW.includes(false), level: asLevel });
}
for (const p of R.POOLED) {
  const v = A.hitters.bipSlope, ok = R.pass(p, v, f);
  if (!ok) fails.push(p.id);
  rows.push({ id: p.id, name: p.name, band: R.band(p, f), written: [p.lo, p.hi], vals: [v], before: [B.hitters.bipSlope], pass: ok, passWritten: R.pass(p, v, 1) });
}
const LB = led(bd), LA = led(ad);
const moved = R.ledgerMisses(LB, LA, 1), off = moved.filter((x) => !x.allowed && Math.abs(x.d) > R.LEDGER_BAR * f);
const offW = moved.filter((x) => !x.allowed);
if (off.length) fails.push('ledger');
console.log('R2.3j3b2 judgement: seeds 1-3, the widened rule (f = ' + f + '; HR on its band as written)\n');
console.log('| part | widened band | s1 | s2 | s3 | before s1 / s2 / s3 | widened | as written |');
console.log('|---|---|---|---|---|---|---|---|');
for (const r of rows) {
  const d = /slope|LA|Pct|whiff|HR %/.test(r.name) || r.id.startsWith('whiff') || r.id === 'oppFBHR' || r.id === 'kPct' || r.id === 'meanLA' || r.id === 'bipSlope' ? 2 : 3;
  const v = r.vals.length === 1 ? ['(pooled) ' + fx(r.vals[0], d), '', ''] : r.vals.map((x) => fx(x, d));
  console.log('| ' + r.name + ' | ' + fx(r.band[0], d) + ' to ' + fx(r.band[1], d) + (r.level ? ' (as written)' : '') + ' | ' + v.join(' | ') + ' | ' + r.before.map((x) => fx(x, d)).join(' / ') + ' | ' + (r.pass ? 'pass' : '**fail**') + ' | ' + (r.passWritten ? 'pass' : 'fail') + ' |');
}
console.log('\nthe ledger (seeds 1-3 pooled against the before): parts moving more than 0.05 (the bar as written); widened bar ' + (R.LEDGER_BAR * f).toFixed(4));
for (const x of moved) console.log('  ' + (x.allowed ? 'on list  ' : 'OFF LIST ') + x.k.padEnd(26) + ' ' + fx(x.before, 3).padStart(7) + ' -> ' + fx(x.after, 3).padStart(7) + '  (' + (x.d >= 0 ? '+' : '') + fx(x.d, 3) + ')' + (!x.allowed && Math.abs(x.d) > R.LEDGER_BAR * f ? '  FAIL (over the widened bar)' : ''));
console.log('off the list over 0.05: ' + offW.length + '; over the widened bar: ' + off.length + (off.length ? ' (' + off.map((x) => x.k).join(', ') + ')' : ''));
if (opt.beside) {
  const S = rd(opt.beside).seasons;
  console.log('\nHR beside it on seeds 4-6 (the same engine): ' + ['s4', 's5', 's6'].map((s) => s + ' ' + fx(S[s] && S[s].hr, 3)).join(', '));
}
console.log('\nverdict: ' + (fails.length ? 'FAIL (' + fails.join(', ') + ')' : 'every part passes'));
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify({ f, rows, ledger: { moved, offWidened: off.map((x) => x.k), offWritten: offW.map((x) => x.k) }, fails }, null, 1) + '\n');
process.exitCode = fails.length ? 1 : 0;
