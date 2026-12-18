'use strict';
// R2.3k4c (state.md 301): the fit's settings, as a B3_TWEAK (tools/lib/load.js), on top of the build (pitch.js place,
// manager.js spot). Nothing shipped, so the build is NOT in js/: apply it first with `git apply tools/lib/audit/r23k4c/build.patch`
// (made against 23c020c; with every key off it plays identically, gametest 405e6d40). B3_K4C = 'name=value,...':
//   set=1     turns every part on with its measured input: PITCH.relType (r23k4b/out/rel-type.json), PITCH.relThrow 1.2 / 0.8 in
//             (k4b's), CPU.pitch.typeSpot (r23k4/spot-values.js, residual form), CPU.pitch.spotSd x spts (r23k4b/out/spot-spread.json),
//             CPU.pitch.drift 3.5 in on x (k4b's).
//   relt, relc, spts   PITCH.relt, PITCH.relc, the spot spread's share (default 1, 0, 1).
//   relcx, relcz       a per-axis relc: the pre-set fallback, never needed (one relc read both axes) and not built.
//   zs        CPU.pitch.zoneScale (the one fitted lever).
//   relx, relz, driftx  the per-throw release draw and the drift, inches (defaults 1.2, 0.8, 3.5).
const path = require('path');
const REL = require(path.join(__dirname, '../r23k4b/out/rel-type.json'));
const SPT = require(path.join(__dirname, '../r23k4b/out/spot-spread.json'));
const SPOT = require(path.join(__dirname, '../r23k4/spot-values.js'));

module.exports = function (B3) {
  const L = {}; for (const kv of (process.env.B3_K4C || '').split(',')) { if (!kv) continue; const [k, v] = kv.split('='); L[k] = Number(v); }
  if (!Object.keys(L).length) return;
  const P = B3.tune.PITCH, C = B3.tune.CPU.pitch, d = (k, x) => (L[k] === undefined ? x : L[k]);
  if (L.set) {
    P.relType = REL; P.relt = d('relt', 1); P.relThrow = { x: d('relx', 1.2), z: d('relz', 0.8) };
    C.typeSpot = SPOT.resid; const s = d('spts', 1);
    C.spotSd = {}; for (const t of Object.keys(SPT)) C.spotSd[t] = { x: s * SPT[t].x, z: s * SPT[t].z };
    C.drift = { x: d('driftx', 3.5), z: 0 };
    P.relc = d('relc', 0);
  }
  if (L.zs) C.zoneScale = L.zs;
};
