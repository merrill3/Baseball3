'use strict';
// R2.3b1 sweep point (B3_TWEAK, tools/lib/load.js): CPU.pull.middleRest 12 -> 24
module.exports = (B3) => { B3.tune.CPU.pull.middleRest = 24; };
