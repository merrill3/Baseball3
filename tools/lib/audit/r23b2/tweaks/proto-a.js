'use strict';
// R2.3b2 prototype point A (measure only; protolib.js says what it is): LI >= 1.5 is need 0, >= 0.9 need 1; the closer from the 8th, setup from the 6th.
module.exports = (B3) => require('./protolib')(B3, { hi: 1.5, mid: 0.9, clFrom: 8, suFrom: 6 });
