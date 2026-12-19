'use strict';
// R2.3k4e (state.md 315): the fit's settings, as a B3_TWEAK (tools/lib/load.js), on the build (`git apply tools/lib/audit/r23k4e/build.patch`:
// k4d's build plus the linked offsets and Command's scatter by count group; every key off by default, so play is the starting head's).
// B3_K4E = 'name=value,...':
//   set=1     k4d's set (r23k4d/tweak.js: PITCH.relType from k4d's clean SDs, relThrow 1.2 / 0.8 in, CPU.pitch.typeSpot, spotSd,
//             drift 3.5 in on x; relt 1) plus the linked offsets at this packet's measured rho (out/relrho.json, the 2024-26 mean:
//             PITCH.relRho from the release, CPU.pitch.spotRho from the spot); norho=1 drops the link (k4d's draws, information)
//   relc      PITCH.relc (set on seed 1 to MLB's link, +0.22 x / +0.19 z +- 0.04)
//   m0, me, ma, mb   PITCH.countSd [0-0, even, ahead, behind] (the four spread levers)
//   za, zb    CPU.pitch.zoneScale [even or ahead, behind] (the two zone levers)
const path = require('path');
const REL = require(path.join(__dirname, '../r23k4d/out/rel-type.json'));
const SPT = require(path.join(__dirname, '../r23k4b/out/spot-spread.json'));
const SPOT = require(path.join(__dirname, '../r23k4/spot-values.js'));
const RHO = require(path.join(__dirname, 'out/relrho.json')).mean;

module.exports = function (B3) {
  const L = {}; for (const kv of (process.env.B3_K4E || '').split(',')) { if (!kv) continue; const [k, v] = kv.split('='); L[k] = Number(v); }
  if (!Object.keys(L).length) return;
  const P = B3.tune.PITCH, C = B3.tune.CPU.pitch, d = (k, x) => (L[k] === undefined ? x : L[k]);
  if (L.set) {
    P.relType = REL; P.relt = 1; P.relThrow = { x: 1.2, z: 0.8 };
    C.typeSpot = SPOT.resid;
    C.spotSd = {}; for (const t of Object.keys(SPT)) C.spotSd[t] = { x: SPT[t].x, z: SPT[t].z };
    C.drift = { x: 3.5, z: 0 };
    P.relRho = { x: RHO.rel_x.rho, z: RHO.rel_z.rho }; C.spotRho = { x: RHO.spot_x.rho, z: RHO.spot_z.rho };
    if (L.norho) { P.relRho = null; C.spotRho = null; }
    P.relc = d('relc', 0);
  }
  if (['m0', 'me', 'ma', 'mb'].some((k) => L[k] !== undefined)) P.countSd = [d('m0', 1), d('me', 1), d('ma', 1), d('mb', 1)];
  if (L.za !== undefined || L.zb !== undefined) C.zoneScale = [d('za', 1), d('zb', 1)];
};
