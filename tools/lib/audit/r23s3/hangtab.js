'use strict';
// R2.3s3: the hanger rows (pitchladder R21f.hanger.*) per point, seeds 1-3's mean, with each seed, against the drift base's pinned
// seeds (tools/lib/audit/drift/base-r23.json) and MLB 2025's intervals. Runs per 100 pitches.
//   node tools/lib/audit/r23s3/hangtab.js NAME ... [--json=FILE]
const fs = require('fs');
const path = require('path');
const a = process.argv.slice(2), names = a.filter((s) => !s.startsWith('--'));
const jsonOut = (a.find((s) => s.startsWith('--json=')) || '').slice(7) || null;
const TY = ['all', 'FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
const B = require('../drift/base-r23.json').values;
const out = {};
function read(n) {
  const o = {};
  for (const t of TY) {
    const v = [];
    for (const s of [1, 2, 3]) {
      if (n === 'base') { v.push(B['pitch|R21f.hanger.' + t + '|est'].seeds[s]); continue; }
      const f = path.join(__dirname, 'out', 'pl-' + n + '-s' + s + '.json');
      if (!fs.existsSync(f)) continue;
      const r = JSON.parse(fs.readFileSync(f, 'utf8')).rows.find((x) => x.id === 'R21f.hanger.' + t);
      if (r) { v.push(parseFloat(String(r.engine))); if (!out.mlb) out.mlb = {}; out.mlb[t] = String(r.mlb); }
    }
    o[t] = { mean: v.length ? v.reduce((x, y) => x + y, 0) / v.length : NaN, seeds: v };
  }
  return o;
}
for (const n of ['base'].concat(names)) out[n] = read(n);
console.log('point'.padEnd(10) + TY.map((t) => t.padStart(8)).join(''));
if (out.mlb) console.log('MLB'.padEnd(10) + TY.map((t) => parseFloat(out.mlb[t]).toFixed(2).padStart(8)).join(''));
for (const n of ['base'].concat(names)) console.log(n.padEnd(10) + TY.map((t) => out[n][t].mean.toFixed(2).padStart(8)).join('') + '   SL ' + out[n].SL.seeds.map((x) => x.toFixed(2)).join(' / ') + ', FS ' + out[n].FS.seeds.map((x) => x.toFixed(2)).join(' / '));
if (out.mlb) console.log('MLB intervals: SL ' + out.mlb.SL + ', FS ' + out.mlb.FS);
if (jsonOut) fs.writeFileSync(jsonOut, JSON.stringify(out, (k, v) => (typeof v === 'number' ? Math.round(v * 1000) / 1000 : v), 1) + '\n');
