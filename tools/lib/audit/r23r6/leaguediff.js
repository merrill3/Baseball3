// R2.3r6: the league line, before against after (seasontest on the same seeds), each value's move against the drift base's
// league band (3.5 x the base's SD x sqrt(2 / seeds), r5's form). Prints: id, before mean, after mean, move, band, move / band,
// largest ratio first.  Usage: node tools/lib/audit/r23r6/leaguediff.js BEFORE_DIR AFTER_DIR [--seeds=13,14,15]
'use strict';
const path = require('path');
const base = require('../drift/base-r23.json');
const args = process.argv.slice(2), files = args.filter((a) => !a.startsWith('--'));
const sa = args.find((a) => a.startsWith('--seeds=')), seeds = (sa ? sa.slice(8) : '13,14,15').split(',');
const mean = (dir) => { const o = {}; for (const k of seeds) { const L = require(path.resolve(dir, 's' + k + '.json')).line; for (const id in L) if (typeof L[id] === 'number') o[id] = (o[id] || 0) + L[id] / seeds.length; } return o; };
const B = mean(files[0]), A = mean(files[1]), lr = base.league_rule, rows = [];
for (const id of Object.keys(A)) {
  const v = base.values['league|' + id];
  const band = v && v.sd > 0 ? lr.x * v.sd * Math.sqrt(2 / seeds.length) : null;
  const mv = A[id] - (B[id] || 0);
  rows.push({ id, b: B[id], a: A[id], mv, band, r: band ? Math.abs(mv) / band : null });
}
rows.sort((x, y) => (y.r || 0) - (x.r || 0));
const f = (x) => (x === null || x === undefined ? '-' : +x.toFixed(4));
for (const r of rows) console.log([r.id, f(r.b), f(r.a), f(r.mv), f(r.band), r.r === null ? '-' : r.r.toFixed(2)].join('  '));
