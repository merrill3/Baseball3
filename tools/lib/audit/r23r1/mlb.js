'use strict';
// R2.3r1 (docs/overhaul/phase2-r23.md 6.3 item 1e): errors and wild pitches, measured on MLB (audit cache v2, 2024-26).
// Measuring only: nothing here goes into js/ or tune.js. Usage:
//   node tools/lib/audit/r23r1/mlb.js CACHE [--json=FILE] [--years=2024,2025,2026]
// CACHE is audit-cache-v2's folder (docs/overhaul/runbook.md "Getting the cache"); it also holds the release's raw files read
// here: mlbapi_YYYY.json (primary positions, for the catcher), bref_field.html (league fielding totals by year: E, WP, PB, SB),
// bref_baserun_YYYY.html (teams' ROE), frame_YYYY.csv (Savant framing), pop_YYYY.csv (catchers' pop time and arm),
// pit_YYYY.csv (pitchers' BB %, a check). The engine's side is engine.js beside this file.
//
// ---- PRE-REGISTRATION (written before any number of this packet was computed; Claude's defaults unless marked) ----
// What the cache has and hasn't (looked at before writing this, as format only): no `des` text, no fielder columns, no
//   wild-pitch / passed-ball / balk / steal events (Statcast's `events` is on a PA's last pitch only). So every runner event
//   between pitches is INFERRED from the base-out state of consecutive pitches of one PA (runner ids on_1b..on_3b, outs).
//   The release's bref_field.html table of league totals by year (E, WP, PB, SB a team-game) was seen while checking its
//   format; it is used only as a check on the inference, never to set a cut. statsapi (play-by-play) is not reachable here.
// Team-games = 2 x distinct game_pk. Every rate is a team-game unless said.
//
// (b) WILD PITCHES, PASSED BALLS, BALKS (the inference)
// - A "step" = pitch i and pitch i+1 of the same PA (same game, at_bat_number, pitch_number + 1). Each runner is followed by id:
//   base at i -> base at i+1, or gone (scored if the outs didn't rise by his disappearance, out if they did). Steps with any out
//   added (CS, pickoffs, runners out) are kept apart and don't count as advances.
// - A step "advances" when no out is added and at least one runner gains a base. Its pattern = each runner's bases gained.
// - Dead-ball steps: pitch i's description is foul or foul_bunt (the ball is dead, no runner can advance on that pitch). An advance
//   there happened between pitches with no pitch: a balk or an error on a pickoff / return throw. Live steps: every other
//   description (ball, blocked_ball, called_strike, swinging_strike(_blocked), foul_tip, pitchout, missed_bunt, automatic_*).
// - The between-pitch bucket (balks + pickoff-throw errors) = dead-ball advances per dead-ball step with runners on x every step
//   with runners on (the rate assumed not to depend on what the pitch before was). Balks alone can't be told from pickoff
//   errors here; the share of those advances where every runner moved exactly one base (a balk's pattern) is reported.
// - WP + PB on live steps, by location excess: grid of pitch i's plate_x (0.5 ft bins, |x| to 3 ft, beyond pooled) x plate_z
//   (0.5 ft bins from -1 to 6 ft, beyond pooled). Runner context = the occupied bases (7 groups). The steal baseline per context
//   = the advance rate on live steps whose pitch is in the core (|plate_x| <= 1.0, 1.5 <= plate_z <= 3.5). Excess in a cell =
//   advances - sum over its steps of their context's baseline. WP + PB (within-PA) = the sum of positive cell excesses.
//   The "wild region" W = the cells whose excess per step exceeds 5x the league's mean baseline, chosen on 2025 and used for every
//   season. (Steals of a pitch in W count in the baseline, so the excess is WP + PB + anything else location-driven.)
// - PB against WP: the cache can't tell them. Pre-set: excess in cells with plate_z >= 1.0 and |plate_x| <= 1.5 (a pitch the catcher
//   should hold) is "PB-like", the rest "WP-like"; their split is set beside B-Ref's PB / (WP + PB) as a check, not fitted.
// - WP / PB on a PA's last pitch (missed by the steps): (i) ball four with a runner who gains more than the force gives; (ii) strike
//   three (events strikeout) where the batter is on base at the next PA's first pitch (the dropped third strike: reached on a WP,
//   PB or error; the engine has no dropped third strike). Both counted from the next PA's first pitch in the same half-inning.
// - Runners' moves on WP / PB: the patterns of W-region advances minus the core's (steal) pattern shares x W's baseline count:
//   each runner +1 / +2 / scores; scores from second; by the occupied bases. And by the base-out state (8 base states x outs).
// - The WP / PB pitches: the excess by type (FF SI FC SL ST CU CH FS, folded as k1), by count (balls-strikes), by how far below the
//   zone's bottom (sz_bot) and how far wide (|plate_x| - 0.83), each as the excess per step and its share of the total.
// - The run value of a WP / PB advance: MLB's RE24 matrix (built from the cache, as runledger.js does) on the inferred steps.
//
// (a) ERRORS
// - Total errors: B-Ref's league E a team-game by year (bref_field.html). Reached on error (ROE): events field_error a team-game;
//   B-Ref's teams' ROE (bref_baserun) as a check.
// - ROE by batted-ball type (bb_type; bunts apart) x fielder. The fielder isn't in the cache: it's inferred from the spray
//   angle phi (deg, from hc_x, hc_y: atan2(hc_x - 125.42, 198.27 - hc_y), 0 = center, minus = third-base side) and the distance
//   D (ft, 2.5 x the hc distance from home, Savant's scale): an air ball (line, fly, popup) with D > 180 -> LF (phi < -15),
//   CF, RF (phi > 15); a popup with D < 60 -> C; everything else (grounders, short air balls) -> 3B (phi < -28), SS (-28..-5),
//   P (|phi| <= 5 and D < 90), SS / 2B by sign (|phi| <= 5, D >= 90), 2B (5..28), 1B (> 28). Bunts -> P / C / 3B / 1B by the same
//   angles with D < 60 -> C. Chances by fielder = every ball in play so assigned (outs, hits, errors); ROE per chance by fielder x
//   type is the rate r2 can build on.
// - Errors that don't put the batter on = total E - ROE (a team-game, by year). Their kinds, where the cache shows them: (i) the
//   between-pitch bucket above (pickoff-throw errors are inside it, with balks); (ii) a steal with an extra base: a live step on a
//   core pitch where a runner gains 2+ bases with no out (a steal plus a throwing error, or a ball through); (iii) the rest (throws
//   after hits and outs, dropped throws on force plays, errors on a runner's advance) as the remainder, not split.
//   Bases each: (ii) measured; the rest not measurable here (reported as unknown, with r2's default of one base named as such).
// - The earned-run effect: the cache has no earned runs. MLB's earned share (.911-.923, DESIGN.md section 7, from Session 64's
//   sources) is cited, not re-measured; the engine's own split of its unearned runs (ROE vs placed runner) is measured in engine.js.
//
// (c) THE CATCHER'S PART
// - The catcher inferred as k1 did (r23k1/mlb.js): the one batter with MLB primary position C who batted for the fielding side in
//   that game; game-sides with 0 or 2+ are dropped (the kept share reported).
// - Per catcher-season: y = the excess on live W-region steps with runners on (advance minus its context's baseline); the rate =
//   mean y. Also pitcher-adjusted: y minus the pitcher-season's mean y in the same half (k1's way). A second view with a bigger
//   sample: the blocked share = W-region pitches (any base state) described blocked_ball / swinging_strike_blocked.
// - Stability: split halves by game (k1's hash of game_pk); r, Spearman-Brown SB = 2r / (1 + r); year to year r (2024->25 and
//   2025->26 pooled); true SD = sqrt(cov of the halves); 95 % intervals by a bootstrap over units (500, seed 20261218). Floors:
//   80 W steps with runners on a half, 160 a season (blocked share: 150 W pitches a half, 300 a season).
//   Stable = SB's interval and the year-to-year r's interval both exclude 0.
// - Against framing (frame_YYYY rv_tot / pitches x 1000) and arm (pop_YYYY pop_2b_sba; maxeff_arm_2b_3b_sba): Pearson r per
//   catcher-season with a bootstrap interval.
// - The rule (pre-set) for r3: if the catcher's excess is stable AND its size (true SD x W steps with runners a team-game x the run
//   value of an advance x 10 / 12.2 per +10) is at least the floor's 0.05 runs a team-game per +10 * 0.5 (half the floor), blocking
//   reads a catcher rating (Hands the candidate; a link to framing or arm with |r| >= 0.3 and an interval clear of 0 names that one
//   instead). Else blocking is league-wide.
//
// (d) THE PITCHER'S PART
// - Per pitcher-season: the W share of his pitches (all base states) and the excess per W step with runners on (catcher-adjusted:
//   y minus the catcher-season's mean, same half). Stability as in (c); floors: 300 pitches a half (W share), 60 W steps with runners
//   on a half (excess); seasons double.
// - Against command: his BB % (walks / PA, from the cache) and his zone % (zones 1-9 / pitches): Pearson r per pitcher-season (with
//   both floors met), and the W share by thirds of BB % (the Session 37 question: MLB's dirt pitches flat in walks?).
// - The rule (pre-set) for r3: the WP chance per W pitch is league-wide unless the pitcher's excess is stable (as in (c)); the
//   number of W pitches is the pitcher's, from his location (the engine's dirt pitches must then follow MLB's W share by thirds
//   of BB %; engine.js measures the engine's).
//
// Anything added after the first look at the numbers is marked "ADDED AFTER THE FIRST LOOK" where it's computed.
// ---- END OF PRE-REGISTRATION ----
