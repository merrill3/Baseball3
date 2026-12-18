'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): an emulation, not a tune number: a slider's and a splitter's own throw-to-throw scatter no longer reaches the hooks (weight 1 -> 0 in B3.tune.moveHook; the break still scatters as thrown)
module.exports = (B3) => { const W = { SL: 0, FS: 0 }; const T = B3.tune, h = T.moveHook; T.moveHook = function (type, b, qm, sp, own, air, sc) { const k = W[type]; if (k === undefined || !sc) return h.apply(this, arguments); return h.call(this, type, b, qm, sp, own, air, { v: sc.v * k, h: sc.h * k }); }; };
