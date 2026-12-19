'use strict';
// R2.3b2 prototype point C (measure only; protolib.js says what it is): LI >= 1.2 is need 0, >= 0.7 need 1; the closer from the 7th, setup from the 6th.
module.exports = (B3) => require('./protolib')(B3, { hi: 1.2, mid: 0.7, clFrom: 7, suFrom: 6 });
