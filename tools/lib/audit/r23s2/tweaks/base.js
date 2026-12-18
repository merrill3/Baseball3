'use strict';
// R2.3s2 re-run: the starting head's engine (a B3_TWEAK; a no-op on the shipped head, which is the base): no reach, grassOn off, pivot 0.45. For the
// "before" engine cache behind popups.js.
module.exports = (B3) => {
  for (const t in B3.tune.TYPE) delete B3.tune.TYPE[t].reach;
  delete B3.tune.BALL.grassOn; delete B3.tune.BALL.grassFrom;
  B3.tune.BALL.pivot = 0.45;
};
