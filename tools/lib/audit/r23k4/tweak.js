'use strict';
// R2.3k4: the candidate, as a B3_TWEAK (tools/lib/load.js), for the fit and the before/after. Nothing here goes into js/ by itself;
// the shipped values are copied into tune.js by hand. B3_K4 = 'MODE:S':
//   MODE  'resid' (Claude's default, the ship candidate): CPU.pitch.typeSpot = MLB's type gap (out/mlb-spot.json, pooled 2024-26,
//         pitch-weighted) less the engine's own gap on the starting head (out/before-spots.json), so the engine's gap lands on MLB's.
//         'raw' (the option not taken, run for the report): typeSpot = MLB's gap as it stands, on top of the engine's own gap.
//         'off': no typeSpot (the zone scale alone).
//   S     the one fitted lever: every cell of CPU.pitch.zone (the in-zone share table) x S. 1 = as now.
// No random draw.
const SPOT = require('./spot-values');

module.exports = function (B3) {
  const [mode, s] = (process.env.B3_K4 || '').split(':');
  if (!mode) return;
  const P = B3.tune.CPU.pitch, S = Number(s || 1);
  if (mode !== 'off') P.typeSpot = SPOT[mode];
  if (S !== 1) P.zone = P.zone.map((r) => r.map((c) => Math.min(0.98, c * S)));
};
