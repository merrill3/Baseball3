// Applied to every sandbox (B3_TWEAK): the levers of env LEVERS (JSON) onto B3.tune, and hooks that keep the league, the season and Mastery's z.
'use strict';
const path = require('path');
module.exports = (B3) => {
  const L = JSON.parse(process.env.LEVERS || '{}'), T = B3.tune;
  for (const k of ['mIn', 'play', 'playC', 'seamPlay', 'spinPlay', 'spinRide', 'mMid', 'seam']) if (L[k] && T.MOVE[k]) Object.assign(T.MOVE[k], L[k]);
  if (L.f !== undefined) T.TYPE.FF.usualSd = [0.3 * L.f, 0.8 * L.f];
  if (L.g !== undefined) T.TYPE.CH.usualSd = [0.5 * L.g, 0];
  T.moveClear();
  if (process.env.SALT) B3.SALT = process.env.SALT; // read by residOf on the sandbox copies only (salted.sh)
  if (process.env.ZERO) B3.ZERO = true;
  const G = globalThis.__r24a = { B3, mz: {} };
  const cr = B3.season.create;
  B3.season.create = function (Lg) { const S = cr.apply(this, arguments); G.L = Lg; G.S = S; return S; };
  const inp = B3.ratings.inputs;
  B3.ratings.inputs = function (p) {
    const o = inp.apply(this, arguments);
    if (p.pitches && !G.mz[p.id]) {
      const e = B3.ratings.effective(p), m = {};
      for (const t of p.pitches) m[t] = B3.ratings.steps('mastery', e.mastery[t]) / T.MOVE.stepsSd[t];
      G.mz[p.id] = { m, spin: o.pit.spin };
    }
    return o;
  };
};
