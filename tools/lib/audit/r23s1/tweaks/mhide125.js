'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): PITCH.moveHide 2.5 -> 1.25 (every type: how much harder a pitch of more move is to pick up)
module.exports = (B3) => { B3.tune.PITCH.moveHide = 1.25; };
