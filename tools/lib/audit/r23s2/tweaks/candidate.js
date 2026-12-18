'use strict';
// R2.3s2 (state.md 257): the packet's candidate point, not shipped (a gate failed: the tag-up test, from ldLean's hook form). A
// B3_TWEAK (tools/lib/load.js) that puts back what the candidate commit 82afec7 had in tune.js: the fitted reach per type (seeds 1-2;
// pitch.js reads TYPE[t].reach, absent = 1) and the architect's four named fielding settings (state.md 256).
//   B3_TWEAK=tools/lib/audit/r23s2/tweaks/candidate.js node tools/seasontest.js --seed=1
module.exports = (B3) => {
  const reach = { FF: 1.039, SI: 1.303, FC: 1.083, SL: 1.01, CU: 1.052, CH: 1.022, FS: 0.951 };
  for (const t in reach) B3.tune.TYPE[t].reach = reach[t];
  Object.assign(B3.tune.BALL, { grassOn: 0.6, grassFrom: 150, ldLean: -8, pivot: 0.65 });
};
