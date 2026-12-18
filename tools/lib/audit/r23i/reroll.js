// R2.3i (Claude's default; measuring only): B3_TWEAK=tools/lib/audit/r23i/reroll.js with B3_REROLL=TAG plays the same leagues
// (the league from the seed, its players, schedule and parks unchanged) with every game's dice re-rolled: the season's seed,
// which B3.season reads for each game's random numbers ('season:' + S.seed + ':' + game id) and for coin-flip tie-breaks, gets
// '#TAG' added. That is the noise a packet's engine change meets on the gate seeds, so the 0.05-run cap is tested against it
// (state.md 243). Unset B3_REROLL: no change.
'use strict';
module.exports = (B3) => {
  const tag = process.env.B3_REROLL;
  if (!tag) return;
  const create = B3.season.create;
  B3.season.create = function (L, opts) { const S = create.call(this, L, opts); S.seed = S.seed + '#' + tag; return S; };
};
