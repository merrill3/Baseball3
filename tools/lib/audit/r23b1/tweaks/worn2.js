'use strict';
// R2.3b1 sweep point (B3_TWEAK, tools/lib/load.js): staff.MOVES.worn 1 -> 2 (worn = out for 2+ days)
module.exports = (B3) => { B3.staff.MOVES.worn = 2; };
