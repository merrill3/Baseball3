'use strict';
// R2.3k4d (state.md 310): the fit's settings, as a B3_TWEAK (tools/lib/load.js), on the build (`git apply tools/lib/audit/r23k4d/build.patch` first: k4c's build.patch,
// the offsets drawn lazily, CPU.pitch.zoneScale by count group; every key off by default, so play is the starting head's).
// B3_K4D = 'name=value,...':
//   set=1     every part on with its measured input: PITCH.relType from THIS packet's step 0a (r23k4d/out/rel-type.json, the clean
//             across-pitcher SDs), PITCH.relThrow 1.2 / 0.8 in (k4b's), CPU.pitch.typeSpot (r23k4/spot-values.js, residual form),
//             CPU.pitch.spotSd (r23k4b/out/spot-spread.json), CPU.pitch.drift 3.5 in on x (k4b's); relt 1.
//   relc      PITCH.relc (step 0a's refit to MLB's link).
//   za, zb    CPU.pitch.zoneScale [even or ahead, behind] (the two fitted levers).
const path = require('path');
const REL = require(path.join(__dirname, 'out/rel-type.json'));
const SPT = require(path.join(__dirname, '../r23k4b/out/spot-spread.json'));
const SPOT = require(path.join(__dirname, '../r23k4/spot-values.js'));

module.exports = function (B3) {
  const L = {}; for (const kv of (process.env.B3_K4D || '').split(',')) { if (!kv) continue; const [k, v] = kv.split('='); L[k] = Number(v); }
  if (!Object.keys(L).length) return;
  const P = B3.tune.PITCH, C = B3.tune.CPU.pitch, d = (k, x) => (L[k] === undefined ? x : L[k]);
  if (L.set) {
    P.relType = REL; P.relt = 1; P.relThrow = { x: 1.2, z: 0.8 };
    C.typeSpot = SPOT.resid;
    C.spotSd = {}; for (const t of Object.keys(SPT)) C.spotSd[t] = { x: SPT[t].x, z: SPT[t].z };
    C.drift = { x: 3.5, z: 0 };
    P.relc = d('relc', 0);
  }
  if (L.za !== undefined || L.zb !== undefined) C.zoneScale = [d('za', 1), d('zb', 1)];
};
