'use strict';
// R2.3b2 prototype point F (measure only; protolib.js says what it is): between A and B: LI >= 1.75 is need 0, >= 1.0 need 1; the closer from the 8th, setup from the 6th.
module.exports = (B3) => require('./protolib')(B3, { hi: 1.75, mid: 1.0, clFrom: 8, suFrom: 6 });
