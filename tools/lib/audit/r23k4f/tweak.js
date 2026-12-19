'use strict';
// R2.3k4f (state.md 326): the fit's settings, as a B3_TWEAK (tools/lib/load.js), on the build (`git apply tools/lib/audit/r23k4f/
// build.patch`: k4e's build plus CPU.pitch.typeSpotCount; every key off by default, so play is the starting head's).
// B3_K4F = 'name=value,...':
//   set=1     k4e's set=1 (r23k4e/tweak.js: k4d's release types, relThrow, typeSpot residual, spotSd, drift 3.5 in x, the linked
//             offsets at k4e's measured rho)
//   relc      PITCH.relc (k4e's measured link point, 1.35; held)
//   cf=1      CPU.pitch.typeSpotCount from out/count-factors.json (per type; cf=2 the pooled four for every type, information only)
//   ss        spotSd's scale (CPU.pitch.spotSd x ss on both axes; the between-pitcher lever)
//   m0, me, ma, mb   PITCH.countSd [0-0, even, ahead, behind] (the four spread levers)
//   za, zb    CPU.pitch.zoneScale [even or ahead, behind] (the two zone levers)
const path = require('path');
const K4E = require(path.join(__dirname, '../r23k4e/tweak.js'));
const CF = require(path.join(__dirname, 'out/count-factors.json'));

module.exports = function (B3) {
  const L = {}; for (const kv of (process.env.B3_K4F || '').split(',')) { if (!kv) continue; const [k, v] = kv.split('='); L[k] = Number(v); }
  if (!Object.keys(L).length) return;
  const pass = ['set', 'relc', 'm0', 'me', 'ma', 'mb', 'za', 'zb'].filter((k) => L[k] !== undefined).map((k) => k + '=' + L[k]).join(',');
  const keep = process.env.B3_K4E; process.env.B3_K4E = pass; K4E(B3); process.env.B3_K4E = keep === undefined ? '' : keep;
  const C = B3.tune.CPU.pitch;
  if (L.cf === 1) C.typeSpotCount = CF.byType;
  if (L.cf === 2) { C.typeSpotCount = {}; for (const t of Object.keys(CF.byType)) C.typeSpotCount[t] = CF.pooled.slice(); }
  if (L.ss !== undefined && C.spotSd) for (const t of Object.keys(C.spotSd)) C.spotSd[t] = { x: C.spotSd[t].x * L.ss, z: C.spotSd[t].z * L.ss };
};
