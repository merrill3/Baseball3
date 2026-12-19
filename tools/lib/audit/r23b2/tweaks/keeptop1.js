'use strict';
// R2.3b2 point (b1's knob, copied) (B3_TWEAK, tools/lib/load.js): staff.MOVES.keepTop 3 -> 1 (only the bullpen's best is never shuttled)
module.exports = (B3) => { B3.staff.MOVES.keepTop = 1; };
