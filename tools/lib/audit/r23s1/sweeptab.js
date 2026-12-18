'use strict';
// R2.3s1: one line per sweep point (out/NAME-s1.json, out/NAME-s2.json), seeds 1-2's mean, against base's same seeds.
//   node tools/lib/audit/r23s1/sweeptab.js NAME ... [--json=FILE]
const fs = require('fs');
const path = require('path');
const a = process.argv.slice(2), names = a.filter((s) => !s.startsWith('--'));
const jsonOut = (a.find((s) => s.startsWith('--json=')) || '').slice(7) || null;
const TY = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
function read(n) {
  const fs_ = [1, 2].map((s) => path.join(__dirname, 'out', n + '-s' + s + '.json')).filter((f) => fs.existsSync(f));
  if (!fs_.length) return null;
  const E = fs_.map((f) => JSON.parse(fs.readFileSync(f, 'utf8')));
  const avg = (fn) => E.reduce((s, e) => s + fn(e), 0) / E.length;
  const sum = (k) => { const s = { n: 0, sw: 0, wh: 0 }; for (const e of E) { const c = e.cells[k]; if (c) { s.n += c.n; s.sw += c.sw; s.wh += c.wh; } } return s; };
  const wh = (k) => { const s = sum(k); return 100 * s.wh / s.sw; };
  const o = { seeds: E.length, k: avg((e) => e.league.k), runs: avg((e) => e.league.runs), avg: avg((e) => e.league.avg), slg: avg((e) => e.league.slg),
    hr: avg((e) => e.league.hr), bb: avg((e) => e.league.bb), ppa: avg((e) => e.league.ppa), ba300: avg((e) => e.league.ba300) };
  for (const t of TY) o[t] = wh(t + '|all');
  o.SIin = wh('SI|zone:in'); o.SIout = wh('SI|zone:out');
  return o;
}
const base = read('base'), rows = {};
const f = (x, d) => (x >= 0 ? '+' : '') + x.toFixed(d);
console.log('point'.padEnd(14) + 'K     runs   AVG    ' + TY.join('    ') + '  SIin  SIout');
for (const n of ['base'].concat(names)) {
  const o = read(n); if (!o) { console.log(n + ': no output'); continue; }
  rows[n] = o;
  if (n === 'base') { console.log('base'.padEnd(14) + o.k.toFixed(2) + ' ' + o.runs.toFixed(3) + ' ' + o.avg.toFixed(3) + '  ' + TY.map((t) => o[t].toFixed(1)).join('  ') + '  ' + o.SIin.toFixed(1) + '  ' + o.SIout.toFixed(1)); continue; }
  console.log(n.padEnd(14) + f(o.k - base.k, 2) + ' ' + f(o.runs - base.runs, 3) + ' ' + f(o.avg - base.avg, 3) + '  ' + TY.map((t) => f(o[t] - base[t], 1)).join('  ') + '  ' + f(o.SIin - base.SIin, 1) + '  ' + f(o.SIout - base.SIout, 1));
}
if (jsonOut) fs.writeFileSync(jsonOut, JSON.stringify(rows, (k, v) => (typeof v === 'number' ? Math.round(v * 1000) / 1000 : v), 1) + '\n');
