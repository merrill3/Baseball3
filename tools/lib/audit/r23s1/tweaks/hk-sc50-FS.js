'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): an emulation, not a tune number: a splitter's own scatter reaches the hooks at half weight (1 -> 0.5)
module.exports = (B3) => { const W = { FS: 0.5 }; const T = B3.tune, h = T.moveHook; T.moveHook = function (type, b, qm, sp, own, air, sc) { const k = W[type]; if (k === undefined || !sc) return h.apply(this, arguments); return h.call(this, type, b, qm, sp, own, air, { v: sc.v * k, h: sc.h * k }); }; };
