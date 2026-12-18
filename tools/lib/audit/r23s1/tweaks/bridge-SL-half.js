'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): MOVE.bridge.type.SL 0.957 -> 0.4785 (the slider's hook unit x 2: its scatter and Mastery's inches both move it half as far)
module.exports = (B3) => { B3.tune.MOVE.bridge.type.SL = 0.4785; B3.tune.moveClear(); };
