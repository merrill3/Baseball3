'use strict';
// R2.3k4b: the measured inputs of two candidate levers (tweak.js), from out/mlb.json (2024-26, the three seasons' mean) and the
// engine at k4's closest point (out/runs/k4-s1.json). Usage: node values.js
//   out/rel-type.json     per type: MLB's mean release offset against the same pitcher-season's FF (dx glove side, dz up, in) and
//                         its true SD across pitchers (sdx, sdz, in): the 'relt' lever.
//   out/spot-spread.json  per type: the SD (ft) to add across pitchers to k4's league typeSpot so the engine's true between-pitcher
//                         SD of the type's plate-spot gap lands on MLB's: sqrt(MLB^2 - engine^2): the 'spts' lever.
const fs = require('fs'), path = require('path');
const O = path.join(__dirname, 'out'), M = require(path.join(O, 'mlb.json')).years, E = require(path.join(O, 'runs/k4-s1.json')).scatter.types;
const yrs = Object.keys(M), mean = (f) => yrs.reduce((s, y) => s + f(M[y]), 0) / yrs.length, r3 = (x) => Math.round(x * 1000) / 1000;
const rel = {}, spt = {};
for (const t of ['SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']) {
  if (!M[yrs[0]].types[t] || !M[yrs[0]].types[t].between.rx) continue;
  const b = (v, k) => mean((m) => m.types[t].between[v][k]);
  rel[t] = { dx: r3(b('rx', 'mean')), dz: r3(b('rz', 'mean')), sdx: r3(b('rx', 'true')), sdz: r3(b('rz', 'true')) };
  const e = E[t === 'ST' ? 'SL' : t];
  const ex = e && e.between.px ? e.between.px.true : 0, ez = e && e.between.pz ? e.between.pz.true : 0;
  spt[t] = { x: r3(Math.sqrt(Math.max(0, b('px', 'true') ** 2 - ex * ex)) / 12), z: r3(Math.sqrt(Math.max(0, b('pz', 'true') ** 2 - ez * ez)) / 12) };
}
fs.writeFileSync(path.join(O, 'rel-type.json'), JSON.stringify(rel, null, 1));
fs.writeFileSync(path.join(O, 'spot-spread.json'), JSON.stringify(spt, null, 1));
console.log(JSON.stringify({ rel, spt }));
