'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): the approach-angle term off for sinkers only (SWING.vaa.types.SI 1 -> 0)
module.exports = (B3) => { B3.tune.SWING.vaa.types.SI = 0; };
