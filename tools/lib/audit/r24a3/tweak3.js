// r24a2/tweak.js, and BLIND=1: the pitch mix does not see the changeup's seam inches (fork.md, arm A4).
'use strict';
const base = require('../r24a2/tweak.js');
module.exports = (B3) => {
  base(B3);
  const T = B3.tune;
  if (process.env.BLIND) { const f = T.moveExpect; T.moveExpect = (type, q, spin, own) => f(type, q, spin, type === 'CH' && own ? Object.assign({}, own, { m: 0 }) : own); }
};
