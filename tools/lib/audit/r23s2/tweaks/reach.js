'use strict';
// R2.3s2: a fit point for TYPE[t].reach (a B3_TWEAK, tools/lib/load.js). R23S2_REACH is JSON like {"SI":1.3}; a type not named keeps
// tune.js's value.
module.exports = (B3) => {
  const f = JSON.parse(process.env.R23S2_REACH || '{}');
  for (const t in f) B3.tune.TYPE[t].reach = f[t];
};
