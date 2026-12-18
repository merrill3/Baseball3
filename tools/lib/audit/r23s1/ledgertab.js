'use strict';
// R2.3s1 (c): the run ledger's parts per sweep point (out/ledger-NAME.json, one seed, 3 seasons), against base's.
//   node tools/lib/audit/r23s1/ledgertab.js NAME ...
// Columns: engine runs a team-game (RE identity), K a team-game, then the change from base in each rolled-up part's sum
// (rate + context + advance) and in innings / running. A part that moves more than 0.05 runs a team-game is a named move.
const fs = require('fs'), path = require('path');
const names = process.argv.slice(2);
const R = ['strikeouts', 'walks + HBP', 'GB', 'LD', 'FB', 'PU'];
function read(n) { const f = path.join(__dirname, 'out', 'ledger-' + n + '.json'); return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null; }
function row(j) {
  const o = { runs: j.runs.eng_re, k: j.classes.find((c) => c.cls === 'K').eng_per_tg, inn: j.innings.part, run: j.running.part };
  for (const r of R) { const p = j.rolled[r]; o[r] = p.rate + p.context + p.advance; }
  return o;
}
const b = read('base'); if (!b) { console.log('no base ledger'); process.exit(1); }
const B = row(b), f = (x) => (x >= 0 ? '+' : '') + x.toFixed(3);
console.log('point'.padEnd(16) + 'runs    K/tg   ' + R.map((r) => r.padEnd(12)).join('') + 'innings  running');
console.log('base'.padEnd(16) + B.runs.toFixed(3) + '  ' + B.k.toFixed(2) + '  ' + R.map((r) => f(B[r]).padEnd(12)).join('') + f(B.inn) + '   ' + f(B.run));
for (const n of names) {
  const j = read(n); if (!j) { console.log(n.padEnd(16) + 'no ledger'); continue; }
  const o = row(j), d = (k) => o[k] - B[k], flag = (k) => (Math.abs(d(k)) > 0.05 ? '*' : ' ');
  console.log(n.padEnd(16) + f(d('runs')) + '  ' + (d('k') >= 0 ? '+' : '') + d('k').toFixed(2) + '  ' + R.map((r) => (f(d(r)) + flag(r)).padEnd(12)).join('') + f(d('inn')) + '   ' + f(d('run')));
}
console.log('(MLB runs ' + b.runs.mlb_re.toFixed(3) + ', K/tg ' + b.classes.find((c) => c.cls === 'K').mlb_per_tg.toFixed(2) + '; base parts are engine minus MLB, the rest are changes from base; * moves > 0.05)');
