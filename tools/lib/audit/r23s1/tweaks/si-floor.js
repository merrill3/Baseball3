'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): every sinker term at once: surprise, bite, moveSd and chase 0, its vaa term off (the floor the type's own terms can reach)
module.exports = (B3) => { const t = B3.tune.TYPE.SI; t.surprise = 0; t.bite = 0; t.moveSd = [0, 0]; t.chase = 0; B3.tune.SWING.vaa.types.SI = 0; };
