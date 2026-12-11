// Packet X1, part 4: the brief's closing sections (what it changes, Claude's defaults, caveats, how to reproduce).
'use strict';
function lines(x, obj, h) {
  const { R } = x, f = h.f, m = (k, o, y) => f(R[y || 2025].main[k][x.consts.OUT.findIndex((q) => q[0] === o)].r, 2);
  return [
    '**What it changes in Phase 2.**',
    '- **No interaction hook for any pair of the matrix.** Each pair\'s effect is the two ratings\' main effects meeting in one gate (log5-like); Phase 2 sizes the physics to the main effects and adds nothing on top for "counters". Targets `L2.mirror.*`: Layer 3 re-runs X1 on the new engine and each cell\'s L* must fall inside MLB\'s 2025 interval, so the physics must not make interactions larger than about ±10–15 % in the corners either. This bears on the synergy pairs (X4, G-SYN): an explicit bonus that makes a large interaction would fail these targets.',
    `- **Which gate each rating enters** (main effects, 2025): Velocity + Extension in gate 3 (whiff r ${m('velocity', 'whiff')}, squared-up against ${m('velocity', 'sq')}) and on off-speed whiffs off the plate (${m('velocity', 'oo_whiff')}, the speed separation P6 tests), little on chase (${m('velocity', 'chase')}); Command in gate 2 (walks ${m('command', 'bb')}) and, as a trade, fewer whiffs (${m('command', 'whiff')}); full Stuff in gate 3 (whiff ${m('stuff', 'whiff')}, squared-up ${m('stuff', 'sq')}); Arm Slot rarity nowhere (|r| ≤ 0.18). Batters: Discipline in gates 1 and 2 (chase ${m('discipline', 'chase')}, off-speed chase ${m('discipline', 'oo_chase')}, walks ${m('discipline', 'bb')}); Vision in gate 1 (off-speed chase ${m('vision', 'oo_chase')}); Contact in gate 3 (whiff ${m('contact', 'whiff')}, squared-up ${m('contact', 'sq')}, and softer contact: exit speed ${m('contact', 'ev')}); Timing weakly in gate 3 (squared-up ${m('timing', 'sq')}); Launch\'s proxy acts on none of these outcomes (|r| ≤ 0.15).`,
    '- Arm Slot\'s rows: additive only, as P3\'s "no value of its own" predicted; nothing here argues for a rarity-specific counter by Vision or Timing.',
    '- Craftiness\'s two rows stay untested until H3\'s pitch-pair check; Phase 2 should not size a Craftiness interaction from this matrix.',
    '',
    '**Claude\'s defaults** (each decided without the owner; listed for the architect and owner to keep or change).',
    '- Odd and even dates by day of the month (X2\'s split): proxies and each player\'s rates for log5 from the odd dates, outcomes on the even dates. 2025 decides, 2026 replicates; 2024 not used.',
    '- The cell\'s "lift" for the gate is the corner double ratio of the 3 × 3 lift table (top × top times bottom × bottom over the off-corners), oriented so > 1 = counters: under pure log5 it is 1 whatever the main effects. Exit speed and launch angle use an additive expectation (batter + pitcher − league) and a double difference; descriptive only.',
    '- One primary outcome per cell, set by the batter skill\'s gate (Timing, Launch → squared-up; Contact → whiff; Vision → off-speed chase off the plate; Discipline → chase); the other eight outcomes are reported, not judged.',
    '- Classes: strong if L* ≥ 1.10, moderate if 1.05–1.10 (both pass), contradicted if the interval lies below 1 with L* ≤ 0.95 and 2026 below 1, else additive only; inconclusive only on the n floor (150 pitchers, 150 batters, 300 events per corner). Fixed in code (commit 8c5c1d3) and the placebo rule (353c85e) before any result was read.',
    '- Each player\'s odd-date rate shrunk toward the league by empirical Bayes (k = within ÷ between variance, method of moments, per outcome and side; values in the JSON\'s notes), so the expected rates aren\'t inflated by half-season noise.',
    '- Intervals: two-way bootstrap (pitchers and batters each resampled, a pair weighted by the product of their counts), 1,000 resamples, seed 20261214.',
    '- Proxies: Velocity = primary fastball speed + 1.6761 mph per foot of extension above 6.438 (P6\'s perceived-speed slope); Movement = X2\'s Stuff on break (speed, extension, release height, arm angle and the speed gap set to their group means, minus the group\'s intercept); Arm Slot = P3\'s rarity (not standardized; terciles use ranks); Command = mean of z(X2\'s Location) and z(− location spread in strike-intent counts, P4\'s proxy); Timing = − timing_sd, Contact = zone contact, Launch = − vwe_sd, Vision = − gap, Discipline = − chase (B1\'s definitions on odd dates; timing_sd against the odd dates\' own league model).',
    '- Contact without B2\'s squared-up residual (allowed, not required): one pre-registered measure per proxy. Discipline without swing/take run value: B1\'s `swing_take` is run value over every pitch (hitting value, not a decision measure).',
    '- Squared-up: B2\'s rule (plate speed from the trajectory, MLB\'s 0.915 plate/release ratio when one is missing; competitive swings by the batter\'s season 10th-percentile bat speed). Pitchers: 250+ batters faced without intentional walks (287 / 275, against P1\'s 289 / 277).',
    '- A placebo cell (batter terciles drawn at random) as the method\'s own check; a post-hoc full-Stuff variant (descriptive, no verdict), added after the run showed Stuff on break has no main effect.',
    '- Engine not run (its cache lacks the columns most cells need; see above).',
    '',
    '**Caveats.**',
    '- **Power.** The gate asks for |lift − 1| ≥ 0.05; the intervals are about ±0.11 wide, so "additive only" means "no interaction beyond about ±10–15 %", not "none". 0 of 99 intervals exclude the null in each season against about 5 by chance: the two-way bootstrap counts some pair-level noise twice and is on the wide side.',
    `- **Movement's proxy is nearly empty.** Stuff on break has no main effect on any outcome (whiff r ${m('movement', 'whiff')}, ${m('movement', 'whiff', 2026)} in 2026), so its three rows test a proxy that carries little; X2's per-pitch break terms are heavily shrunk (its caveat). The post-hoc full Stuff, which does act (whiff r ${m('stuff', 'whiff')}), gives the same additive picture: × Contact, × Vision and × Launch all have intervals spanning 1 in both seasons.`,
    '- Launch\'s proxy (vwe_sd) and Arm Slot rarity have near-zero main effects too, so those rows say little either way; Timing\'s is weak (squared-up r 0.17 / 0.20).',
    '- Terciles mix composition: a top-velocity tercile also throws more fastballs, a top-Command one more strikes; the double ratio removes each side\'s main effect, not who faces whom (pairs are not randomized).',
    '- Log5 is the null model: a matchup that combines additively rather than in odds would show as a small, symmetric "interaction"; the placebo checks the method, not that form.',
    '- Deception is retired: its read is tested only through Movement, Velocity and Arm Slot; the off-speed-chase cells (gate 1) are where its replacement must show, and they show nothing beyond log5.',
    '- Size: X1.js about 275 lines, the brief\'s three files about 150 (text and labels).',
    '',
    '**Reproduce.** Download the cache (runbook, "Getting the cache"), then `node tools/audit.js run X1 --cache=$CACHE` (about 1 minute; reads `tools/lib/audit/out/X2-model.json`).',
  ];
}
module.exports = { lines };
