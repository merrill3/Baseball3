'use strict';
// R2.3k4: the candidate, as a B3_TWEAK (tools/lib/load.js), for the fit and the closest point (state.md 280). Nothing here is in
// js/ or tune.js: the pre-set rule failed. B3_K4 = 'MODE:S':
//   MODE  'resid' (Claude's default, the ship candidate): CPU.pitch.typeSpot = MLB's type gap (out/mlb-spot.json, pooled 2024-26,
//         pitch-weighted) less the engine's own gap on the starting head (out/before-spots.json), so the engine's gap lands on MLB's.
//         'raw' (the option not taken, run for the report): typeSpot = MLB's gap as it stands, on top of the engine's own gap.
//         'off': no typeSpot (the zone scale alone).
//   S     the one fitted lever: every cell of CPU.pitch.zone (the in-zone share table) x S. 1 = as now.
// The location hook lives here, not in js/ (the rule failed, so nothing ships; it was manager.js cpu.pitch in 145b682, the same
// sum): typeSpot[type] = {x, z} ft, x toward the glove side (mirrored for a lefty), z up, added to the CPU's target, in-zone
// and off-plate alike. No random draw.
const SPOT = require('./spot-values');

module.exports = function (B3) {
  const [mode, s] = (process.env.B3_K4 || '').split(':');
  if (!mode) return;
  const P = B3.tune.CPU.pitch, S = Number(s || 1);
  if (mode !== 'off') {
    P.typeSpot = SPOT[mode];
    const cpu = B3.manager.cpu, aim = cpu.pitch;
    cpu.pitch = function (d, g) {
      const a = aim(d, g), o = P.typeSpot[a.type];
      if (!o) return a;
      const glove = B3.pitch.who(g).throws === 'L' ? -1 : 1; // a right-hander's glove side is +x (the catcher's view)
      return Object.assign({}, a, { x: a.x + glove * o.x, z: a.z + o.z });
    };
  }
  if (S !== 1) P.zone = P.zone.map((r) => r.map((c) => Math.min(0.98, c * S)));
};
