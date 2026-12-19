'use strict';
// R2.3b1 sweep point (B3_TWEAK, tools/lib/load.js): staff.REST.pen [[50,3],[35,2],[20,1]] -> [[40,3],[25,2],[12,1]] (OWNER'S CHOICE, DESIGN.md 8: measured only)
module.exports = (B3) => { B3.staff.REST.pen.splice(0, 3, [40, 3], [25, 2], [12, 1]); };
