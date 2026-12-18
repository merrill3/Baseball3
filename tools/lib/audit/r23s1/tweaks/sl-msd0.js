'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): the slider's moveSd [0.5, 0] -> [0, 0] (a flat slider's spread no longer shrinks)
module.exports = (B3) => { B3.tune.TYPE.SL.moveSd = [0, 0]; };
