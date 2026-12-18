'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): the splitter's moveSd [0.5, 0] -> [0, 0]
module.exports = (B3) => { B3.tune.TYPE.FS.moveSd = [0, 0]; };
