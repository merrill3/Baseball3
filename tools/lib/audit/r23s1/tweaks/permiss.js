'use strict';
// R2.3s1 (d), an emulation, not a tune number: each type's whiffs set to MLB's by its own bat reach. Before each swing the reach
// (SWING.radius) is x f[type]; with R23S1_MODE=foul (Claude's default) SWING.foulBack is / f[type] too, so the fair core stays the
// same inches and every whiff the wider reach saves becomes a foul (balls in play keep their quality); with R23S1_MODE=radius the fair
// core grows with the reach (as R2.3e1's SWING.radius 2.95). f from R23S1_F, JSON like {"SI":1.27}; a type not named keeps 1.
module.exports = (B3) => {
  const f = JSON.parse(process.env.R23S1_F || '{}'), mode = process.env.R23S1_MODE || 'foul', S = B3.tune.SWING;
  const R0 = S.radius, F0 = S.foulBack, res = B3.pitch.resolve;
  B3.pitch.resolve = function (g, pitch, swing) {
    const k = f[pitch.type] || 1;
    if (k === 1 || !swing || !swing.swing) return res.apply(this, arguments);
    S.radius = R0 * k; if (mode === 'foul') S.foulBack = F0 / k;
    try { return res.apply(this, arguments); } finally { S.radius = R0; S.foulBack = F0; }
  };
};
