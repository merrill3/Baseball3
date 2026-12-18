'use strict';
// R2.3s2 re-run (state.md 257 "Re-run"): the candidate without ldLean (the architect's ruling), not shipped (HR on seed 3 read 1.223,
// over 1.21). A B3_TWEAK (tools/lib/load.js) that puts back what the re-run commit afb5e7c had in tune.js: the fitted reach per type
// (pitch.js reads TYPE[t].reach, absent = 1) and the architect's three named fielding settings; n1's ldLean hook stays off.
//   B3_TWEAK=tools/lib/audit/r23s2/tweaks/rerun.js node tools/seasontest.js --seed=1
module.exports = (B3) => {
  const reach = { FF: 1.039, SI: 1.303, FC: 1.083, SL: 1.01, CU: 1.052, CH: 1.022, FS: 0.951 };
  for (const t in reach) B3.tune.TYPE[t].reach = reach[t];
  Object.assign(B3.tune.BALL, { grassOn: 0.6, grassFrom: 150, pivot: 0.65 });
  delete B3.tune.BALL.ldLean;
};
