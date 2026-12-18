'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): MOVE.bridge.type.FS 0.974 -> 0.487 (the splitter's hook unit x 2)
module.exports = (B3) => { B3.tune.MOVE.bridge.type.FS = 0.487; B3.tune.moveClear(); };
