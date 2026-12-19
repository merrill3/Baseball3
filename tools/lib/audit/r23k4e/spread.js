'use strict';
// R2.3k4e (state.md 315): the four spread levers' targets and readings. Usage: node spread.js ENGINE.json [MLB.json] [YEAR]
// PRE-SET (Claude's default, written before the first engine number was read): per count group (k4b's scatter.js groups: 0-0,
// even (balls = strikes, not 0-0), ahead (strikes > balls), behind (balls > strikes)), the within-pitcher plate-spot SD (around the
// pitcher-season x type x group mean; scatter.js 'byCount'), px and pz pooled: sqrt of the pitch-weighted mean over types of
// (px^2 + pz^2) / 2. MLB: k4b's mlb.json, 2024 (the packet's year). Also prints the release-to-plate link (pair-gap r with l, x / z).
const path = require('path');
const E = require(path.resolve(process.argv[2])), M = require(path.resolve(process.argv[3] || path.join(__dirname, '../r23k4b/out/mlb.json'))), y = process.argv[4] || '2024';
const G = ['0-0', 'even', 'ahead', 'behind'];
function pooled(types) {
  const o = {};
  for (const g of G) { let n = 0, v = 0; for (const t of Object.keys(types)) { const c = types[t].byCount && types[t].byCount[g]; if (!c || !c.pitches) continue; n += c.pitches; v += c.pitches * (c.px * c.px + c.pz * c.pz) / 2; } o[g] = Math.sqrt(v / n); }
  return o;
}
const e = pooled(E.scatter.types), m = pooled(M.years[y].types), out = {};
for (const g of G) out[g] = { engine: +e[g].toFixed(3), mlb: +m[g].toFixed(3), ratio: +(e[g] / m[g]).toFixed(4) };
const c = E.scatter.pairs.corr;
console.log(JSON.stringify({ spread: out, link: { x: c.rlx, z: c.rlz }, countGroups: E.countGroups }));
module.exports = { pooled };
