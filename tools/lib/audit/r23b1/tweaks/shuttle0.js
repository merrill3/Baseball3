'use strict';
// R2.3b1 sweep point (B3_TWEAK, tools/lib/load.js): staff.MOVES.shuttles 1 -> 0 (no bullpen shuttle)
module.exports = (B3) => { B3.staff.MOVES.shuttles = 0; };
