'use strict';
// R2.3b2 prototype point E (measure only; protolib.js says what it is): point A's thresholds with the head's own innings gates (the closer from the 9th, setup from the 7th), so leverage alone, not the earlier arms, differs from the head.
module.exports = (B3) => require('./protolib')(B3, { hi: 1.5, mid: 0.9, clFrom: 9, suFrom: 7 });
