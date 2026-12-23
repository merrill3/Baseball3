// r24b/tweak.js (salt, keeps league and season) plus the trial's levers: LEVERS='{"use":{...},"rispFb":0.85}'.  (B3_TWEAK)
'use strict';
const base = require('../r24b/tweak.js');
module.exports = (B3) => {
  base(B3);
  const L = process.env.LEVERS ? JSON.parse(process.env.LEVERS) : {};
  if (L.use) Object.assign(B3.tune.CPU.pitch.use, L.use);
  if (L.rispFb !== undefined) B3.tune.CPU.pitch.rispFb = L.rispFb;
};
