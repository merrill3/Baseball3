'use strict';
// R2.3b2 point (b1's knob, copied) (B3_TWEAK, tools/lib/load.js): CPU.pull.middleRest 12 -> 0
module.exports = (B3) => { B3.tune.CPU.pull.middleRest = 0; };
