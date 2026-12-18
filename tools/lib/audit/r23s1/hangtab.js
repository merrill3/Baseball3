'use strict';
// R2.3s1 (b, c): the hanger rows (pitchladder R21f.hanger.*) per sweep point, seeds 1-3's mean, against the base: the drift guard's
// pinned seeds (tools/lib/audit/drift/base-r23.json; seed 1 re-run here on today's head gives the same numbers) or out/pl-base-sS.json
// if present. Runs per 100 pitches, least-breaking tenth less most-breaking tenth within the pitcher.
//   node tools/lib/audit/r23s1/hangtab.js NAME ... [--json=FILE]
const fs = require('fs');
const path = require('path');
const a = process.argv.slice(2), names = a.filter((s) => !s.startsWith('--'));
const jsonOut = (a.find((s) => s.startsWith('--json=')) || '').slice(7) || null;
const TY = ['all', 'FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
const MLB = { all: 1.225, FF: 1.649, SI: 1.269, FC: 0.177, SL: 0.328, CU: 0.991, CH: 1.43, FS: -0.212 };
const B = require('../drift/base-r23.json').values;
const num = (s) => parseFloat(String(s));
function read(n) {
  const o = {};
  for (const t of TY) {
    const v = [];
    for (const s of [1, 2, 3]) {
      const f = path.join(__dirname, 'out', 'pl-' + n + '-s' + s + '.json');
      if (fs.existsSync(f)) { const r = JSON.parse(fs.readFileSync(f, 'utf8')).rows.find((x) => x.id === 'R21f.hanger.' + t); if (r) v.push(num(r.engine)); }
      else if (n === 'base') v.push(B['pitch|R21f.hanger.' + t + '|est'].seeds[s]);
    }
    o[t] = v.length ? v.reduce((x, y) => x + y, 0) / v.length : NaN; o[t + '_n'] = v.length;
  }
  return o;
}
const rows = { mlb: MLB }, base = read('base'); rows.base = base;
const f = (x) => (x >= 0 ? '+' : '') + x.toFixed(2);
console.log('point'.padEnd(13) + TY.map((t) => t.padStart(7)).join(''));
console.log('MLB'.padEnd(13) + TY.map((t) => MLB[t].toFixed(2).padStart(7)).join(''));
console.log('base'.padEnd(13) + TY.map((t) => base[t].toFixed(2).padStart(7)).join(''));
for (const n of names) { const o = read(n); rows[n] = o; console.log(n.padEnd(13) + TY.map((t) => (Number.isFinite(o[t]) ? f(o[t] - base[t]) : '-').padStart(7)).join('') + '  (seeds ' + o.all_n + ')'); }
if (jsonOut) fs.writeFileSync(jsonOut, JSON.stringify(rows, (k, v) => (typeof v === 'number' ? Math.round(v * 1000) / 1000 : v), 1) + '\n');
