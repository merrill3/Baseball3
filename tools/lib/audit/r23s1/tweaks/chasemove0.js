'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): SWING.chaseMove true -> false (every off-speed type: its chase no longer scales with its move)
module.exports = (B3) => { B3.tune.SWING.chaseMove = false; };
