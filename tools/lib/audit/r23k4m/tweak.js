'use strict';
// R2.3k4m (state.md 320): the build's settings and one part off at a time, as a B3_TWEAK (tools/lib/load.js), on the scratch worktree
// where tools/lib/audit/r23k4e/build.patch is applied (js/ in the packet's branch is the starting head's; the build never goes in).
// B3_K4E = k4e's settings string (r23k4e/tweak.js reads it; the packet's point is its fit point q2:
//   set=1,relc=1.35,za=1.7,zb=3,m0=1.33,me=1.16,ma=0.79,mb=1.25).
// B3_K4M = 'off=part+part,...' applied AFTER k4e's tweak (the levers' values stay as set). Parts (the four of the packet's (c)):
//   type    location by type: CPU.pitch.typeSpot = null (manager.js spot(): the target keeps the table's spot)
//   spot    the spot offsets: CPU.pitch.spotSd = null (the pitcher's own spot offset for each type, linked or not)
//   drift   the per-game aim drift: CPU.pitch.drift = null
//   relc    the release link: PITCH.relc = 0 (the plate no longer follows the release offset; the release offsets themselves,
//           PITCH.relType / relThrow, stay: they move the release the hitter sees, not the plate spot)
//   levers  the fitted levers at 1: PITCH.countSd = null, CPU.pitch.zoneScale = null (information row: the levers' own part)
const k4e = require('../r23k4e/tweak');
module.exports = function (B3) {
  k4e(B3);
  const o = {}; for (const kv of (process.env.B3_K4M || '').split(',')) { if (!kv) continue; const [k, v] = kv.split('='); o[k] = v; }
  const off = (o.off || '').split('+').filter(Boolean), P = B3.tune.PITCH, C = B3.tune.CPU.pitch;
  for (const p of off) {
    if (p === 'type') C.typeSpot = null; else if (p === 'spot') C.spotSd = null; else if (p === 'drift') C.drift = null;
    else if (p === 'relc') P.relc = 0; else if (p === 'levers') { P.countSd = null; C.zoneScale = null; } else throw new Error('unknown part ' + p);
  }
};
