'use strict';
// R2.3s1 sweep point (B3_TWEAK, tools/lib/load.js): the fastballs' chase 0.7 -> 0 for all three (FF, SI, FC), to read the shared off-plate term
module.exports = (B3) => { for (const k of ['FF', 'SI', 'FC']) B3.tune.TYPE[k].chase = 0; };
