'use strict';
// R2.3k4c (state.md 301): the report's tables for the before and each point, seed 1 (k4b's engine.js json).
// Usage: node tables.js RUNS_DIR NAME [NAME ...]
//   (1) spot gaps by type pair (k1b's per-pair table, the plate-spot term 'l', mean and SD in inches; MLB 2024 from
//       r23k1b/out/mlb.json byPairForm), the 12 most common MLB pairs between different types, with each pair's matched share
//   (2) the tunnel's chase readings (k2's measure, residual points): matched / middle / unmatched [MLB +4.27 / - / -4.23, state.md 267]
const fs = require('fs'), path = require('path');
const D = process.argv[2], names = process.argv.slice(3);
const M = require(path.join(__dirname, '../r23k1b/out/mlb.json')).years['2024'].byPairForm;
const E = names.map((n) => JSON.parse(fs.readFileSync(path.join(D, n + '-s1.json'), 'utf8')));
const pairs = Object.keys(M).filter((k) => k.split('>')[0] !== k.split('>')[1]).sort((a, b) => M[b].share - M[a].share).slice(0, 12);
const f = (v) => v[0].toFixed(1) + '±' + v[1].toFixed(1);
console.log('spot gap by type pair, seed 1 (in; x glove side, z up; mean±SD) and matched share %: ' + names.join(' | ') + ' | MLB 2024');
for (const p of pairs) {
  const cell = (o) => (o ? 'x ' + f(o.terms.l.x) + ' z ' + f(o.terms.l.z) + ' m ' + (100 * o.matched).toFixed(1) : '-');
  console.log('  ' + p.padEnd(6), E.map((e) => cell(e.byPair[p])).join(' | ') + ' | ' + cell(M[p]));
}
console.log('\ntunnel chase readings (residual points, matched / middle / unmatched; same-type)  [MLB +4.27 / - / -4.23]');
for (const n of names) for (const s of [1, 2]) {
  const t = JSON.parse(fs.readFileSync(path.join(D, n + '-s' + s + '.json'), 'utf8')).tunnel;
  console.log('  ' + (n + ' s' + s).padEnd(12), [t.matched, t.middle, t.unmatched].map((x) => (x >= 0 ? '+' : '') + x.toFixed(2)).join(' / ') + '  (same ' + t.same.toFixed(2) + ')');
}
