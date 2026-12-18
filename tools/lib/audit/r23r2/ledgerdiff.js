// R2.3r2 (state.md 300): every run-ledger part, before against after, for the pre-set rule's ledger clause (phase2-r23.md
// 6.3 item 1g): no part moves more than 0.05 runs a team-game except the error classes (class.*_E), the advancement part
// of the hit classes (class.*_1B/2B/3B advance) and the totals.
// Usage: node tools/lib/audit/r23r2/ledgerdiff.js BEFORE_LEDGER.json AFTER_LEDGER.json [--bar=0.05] [--json=FILE]
'use strict';
const fs = require('fs');
const args = process.argv.slice(2);
const opt = {};
const files = [];
for (const a of args) { const m = /^--([^=]+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; else files.push(a); }
if (files.length !== 2) { console.error('usage: ledgerdiff.js BEFORE.json AFTER.json [--bar=0.05] [--json=FILE]'); process.exit(2); }
const bar = opt.bar ? +opt.bar : 0.05;
const [A, B] = files.map((f) => JSON.parse(fs.readFileSync(f, 'utf8')));
function parts(L) {
  const o = {};
  for (const c of L.classes) for (const k of ['rate', 'context', 'advance']) o['class.' + c.cls.replace(/ /g, '_') + '.' + k] = c[k];
  for (const g of L.groups) for (const k of ['count', 'quality', 'conversion']) o['group.' + g.group + '.' + k] = g[k];
  for (const r in L.rolled) for (const k in L.rolled[r]) o['roll.' + r + '.' + k] = L.rolled[r][k];
  o.innings = L.innings.part;
  o.running = L.running.part;
  for (const k in L.totals) o['total.' + k] = L.totals[k];
  return o;
}
const exempt = (id) => /^class\.[A-Z]+_E\./.test(id) || /^class\.[A-Z]+_(1B|2B|3B)\.advance$/.test(id) || /^total\./.test(id);
const pa = parts(A), pb = parts(B);
const rows = [];
for (const id of Object.keys(Object.assign({}, pa, pb))) {
  const a = pa[id] || 0, b = pb[id] || 0, d = b - a;
  rows.push({ id: id, before: a, after: b, move: d, exempt: exempt(id), over: Math.abs(d) > bar });
}
rows.sort((x, y) => Math.abs(y.move) - Math.abs(x.move));
const fails = rows.filter((r) => r.over && !r.exempt);
console.log('ledger parts over ' + bar + ' (exempt ones marked):');
for (const r of rows.filter((r) => r.over)) console.log('  ' + r.id.padEnd(44) + r.before.toFixed(3).padStart(8) + ' -> ' + r.after.toFixed(3).padStart(7) + '  ' + (r.move >= 0 ? '+' : '') + r.move.toFixed(3) + (r.exempt ? '  (exempt)' : '  MISS'));
console.log('runs a team-game (RE identity): engine ' + A.runs.eng_re.toFixed(3) + ' -> ' + B.runs.eng_re.toFixed(3) + ', MLB ' + B.runs.mlb_re.toFixed(3));
console.log(fails.length ? 'ledger clause: MISS (' + fails.length + ' parts)' : 'ledger clause: pass');
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify({ bar: bar, pass: !fails.length, rows: rows }, null, 1));
