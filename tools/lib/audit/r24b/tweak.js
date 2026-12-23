// R2.4bm, Q6: keeps the league and the season for leagueline, and salts the own draws (salted.sh). Loaded by B3_TWEAK.
'use strict';
module.exports = (B3) => {
  if (process.env.SALT) B3.SALT = process.env.SALT;
  const G = globalThis.__r24b = { B3 };
  const cr = B3.season.create;
  B3.season.create = function (L) { const S = cr.apply(this, arguments); G.L = L; G.S = S; return S; };
};
