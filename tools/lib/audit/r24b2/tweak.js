// R2.4b: r24b/tweak.js (keeps the league and season, salts the own draws) plus the fitting levers, so a round needs no new copy.
// LEVERS='{"use":{"SL":1.1},"reach":{"ST":1.085},"side":{"ST":1.9}}'   (loaded by B3_TWEAK; unset: the copy as it is)
'use strict';
const base = require('../r24b/tweak.js');
module.exports = (B3) => {
  base(B3);
  const L = process.env.LEVERS ? JSON.parse(process.env.LEVERS) : {};
  Object.assign(B3.tune.CPU.pitch.use, L.use);
  for (const k of ['reach', 'side']) for (const t in L[k] || {}) B3.tune.TYPE[t][k] = L[k][t];
};
