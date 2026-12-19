'use strict';
// R2.3b2 prototype point B (measure only; protolib.js says what it is): LI >= 2.0 is need 0, >= 1.1 need 1; the closer from the 8th, setup from the 7th.
module.exports = (B3) => require('./protolib')(B3, { hi: 2.0, mid: 1.1, clFrom: 8, suFrom: 7 });
