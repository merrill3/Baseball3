'use strict';
// R2.3b2 prototype point D (measure only; protolib.js says what it is): point A's thresholds, and the switch allowed at any batter, not only at a half-inning's start.
module.exports = (B3) => require('./protolib')(B3, { hi: 1.5, mid: 0.9, clFrom: 8, suFrom: 6, midInning: true });
