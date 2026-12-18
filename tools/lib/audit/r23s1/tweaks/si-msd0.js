'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): the sinker's moveSd [0.15, 0.3] -> [0, 0] (its move no longer scales the spread)
module.exports = (B3) => { B3.tune.TYPE.SI.moveSd = [0, 0]; };
