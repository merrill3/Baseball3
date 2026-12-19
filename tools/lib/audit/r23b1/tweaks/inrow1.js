'use strict';
// R2.3b1 sweep point (B3_TWEAK, tools/lib/load.js): staff.REST.inRow 2 -> 1 (never two days in a row; OWNER'S CHOICE is never three: measured only)
module.exports = (B3) => { B3.staff.REST.inRow = 1; };
