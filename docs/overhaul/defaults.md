# Claude's defaults: the running list

The rules: `part1-charter.md` section 5 (owner's choice, Dec 18, 2026). Tiers: **C** calibration and tooling, **S** scope-shaping, **A** decided while the owner was away (owner's choice, Dec 18; charter 5.1). Questions for what a player sees go to the owner, so they aren't listed here. Mark: keep / changed / revisit (the owner's, once reviewed; blank until then). Earlier defaults stay where they were recorded (`state.md`, the phase plans); this list starts with R2.3's second half.

| Date | Tier | Default | Option not taken | Where | Mark |
|---|---|---|---|---|---|
| Dec 18 | S | Wave A runs seven packets at once; report sections pre-assigned | one at a time (slower) | phase2-r23 6.4 #2 | |
| Dec 18 | S | Zone intent ships without a measuring packet first (one size, one MLB target, a pre-set rule) | measure, then ship (one more packet) | 6.4 #3 | |
| Dec 18 | S | The Lift fix moves the opposite-field push to late or misread contact; `offLoss` isn't the hold | `offLoss` hold, as d4b needed | 6.4 #4 | |
| Dec 18 | S | The sinker and the fielding gaps ship on one run budget with no hold | ship apart, hold the runs between | 6.4 #5 | |
| Dec 18 | S | Errors with extra bases, wild pitches and a hitter's spray direction stay off R2.3 for the owner | build them now | 6.4 #7 | |
| Dec 18 | S | The final review and the mid-point review are one session | two sessions (more independent) | 6.4 #8 | |
| Dec 18 | S | The 35–50° opposite-field residual is logged, not a packet (needs a new term) | a sidespin drag term in R2.3 | state 250 | |
| Dec 18 | S | A reach per type is the sinker's lever, inside the plan (not a new mechanism) | e1's league-wide `radius` 2.97 | state 251 | |
| Dec 18 | S | The hangers and Spin per type get their own small packet (s3), apart from the run budget | fold them into s2 | state 251 | |
| Dec 18 | S | Whiffs that barely depend on location: logged for a later pitch-location pass | a packet now | state 251 | |
| Dec 18 | C | Game Calling for old saves drawn from the player's id | a flat 50 | 6.4 #6 | |
| Dec 18 | C | The slice's form: cos (`sliceLift` 0.0226, `slicePow` 2.43) | the linear form with a cutoff | state 250 | |
| Dec 18 | S | s2 (strikeouts and fielding) runs before j3 (Lift), with an interim runs band of 4.3–4.7, and the runs are read as one after j3 | j3 first with a hold that s2 then undoes | state 256 | |
| Dec 18 | S | n1's off hooks stay in `ball.js`; `grassOn` and `ldLean` ship in s2, `leadMargin` stays off | revert the hooks | state 256 | |
| Dec 18 | S | The center tappers, runners on grounders and liners falling in are logged for a later fielding pass | packets now | state 256 | |
| Dec 18 | C | `total.gap` flagged alone with the runs inside their band is read as dice (still named) | a code exemption | state 255 | |
| Dec 18 | S | The Lift fix = contact depth from timing (direction and exit speed by depth, fitted to MLB's depth fifths) + Gate 1's read per pitch from the break's deviation; all j1's three candidates, each on its own MLB target | one candidate alone; `misLate` / `sprayLA` only (can't pass d5's rule) | state 258 | |
| Dec 18 | S | j3 split into j3a (build off and fit) and j3b (ship) | one packet | state 258 | |
| Dec 18 | C | The depth is a quantile map of timing to MLB's depth (the engine's timing spread is about 4× MLB's in depth units), so the whiffs aren't touched | narrowing the timing spread | state 258 | |
| Dec 18 | C | Game Calling kept in `INERT`, outside the defense cap, until k2 | in `DEF` now (its extra would scale the others) | state 254 | |
| Dec 18 | C | Game Calling's draw: 50 + 12.2 × a z from the id, no tier lean, for new and old leagues | Framing's tier lean for new players only | state 254 | |
| Dec 18 | C | Version-2 saves keep today's shape check when read (version 3 only adds a rating) | check after the upgrade only | state 254 | |
| Dec 18 | S | `MOVE.spinType` scales Spin's on-line effect at the type's norm (a fixed size a type); the release-dependent part stays | a weight on the pitcher's own break, or an inches-per-z key a type | state 252 | |
| Dec 18 | S | FS's `scType` at 0, the floor (its hanger row +0.16, inside MLB's interval) | a negative weight | state 252 | |
| Dec 18 | S | `spinType` also enters `moveExpect` (the CPU's pitch values) and the thrown break | the hook alone | state 252 | |
| Dec 18 | C | SL's `scType` 0.13 from a three-seed fit (0.35 against MLB 0.33; 0.19 read 0.43) | 0.19 | state 252 | |
| Dec 18 | C | `spinQ` (Mastery's variance split) unchanged by `spinType` | refit it | state 252 | |
| Dec 18 | C | The scatter test runs with `MOVE.scType` empty (R2.1f's mechanism at full weight) | lower its 0.03 margin | state 252 | |
| Dec 18 | C | The season-time gate not judged on the Duet machine (base reads 129 s there); `--skip-time` | read 99–126 s against 90 | state 252 | |
| Dec 18 | C | j3a round 2's forms: `depthLoss` a shape (mean 1), `devRead` centred | air-only loss; uncentred read | state 263, 266 | |
| Dec 18 | S | s2's `ldLean` dropped (breaks tag-ups, barely moves liner double-ups); HR rule kept strict, so s2 folds into j3b if it misses | fix the lean's timing now; loosen HR for the interim | state 264 | |
| Dec 18 | C | The Stopped at and Docs version lines keep only the current state; each update replaces them (no "Before that"), and the history lives in `state.md` and `docs/archive/` | keep appending | plan.md, Docs version 306 | |
| Dec 18 | S | R2.3v: a tell read per ordered pitcher-pair (previous → this type) | unordered pairs | state 278 | |
| Dec 18 | S | R2.3v: exposure read as tells minus middle-label pairs in each bin (a difference in differences) | the raw penalty by bin | state 278 | |
| Dec 18 | S | R2.3v: a sensitivity run added after the first look (lower floors, labels at the pair means' terciles); the pre-registered verdicts stand | replace the pre-registered run | state 278 | |
| Dec 18 | S | R2.3v: "worth showing" bars: 0.02 runs a team-game per SD; descriptive SB ≥ 0.7 and y2y r ≥ 0.5; labels kappa ≥ 0.4 | k1's rating floor, 0.05 per +10 | state 278 | |
| Dec 18 | C | R2.3v: cluster bootstrap over pitchers / batters; floors 15 / 25 / 20 / 30 a half (distance / penalty / cell / batter) | a bootstrap over units | state 278 | |
| Dec 18 | C | R2.3v: k1's `mlb.js` exported (module guard) so v reuses its path, cuts and residuals | copy the code | state 278 | |
| Dec 18 | S | j3c's mix = the run ledger's six groups (pop-ups 50°+, soft fly < 95 mph) | Statcast's `bb_type` labels | state 265 | |
| Dec 18 | S | `depthLA` knots at MLB's balls-in-play depth fifths, fitted offline to the mean LA by fifth | fly-ball fifths; fit the whole distribution | state 265 | |
| Dec 18 | S | In j3c's combos `depthLA` sets the mean LA; `attack` stays at G's 10.35 | refit `attack` too | state 265 | |
| Dec 18 | S | j3c's C3 adds `offUnder` 1.00 so runs and HR land with no hold | stop at C2 (runs 4.67, HR 1.28) | state 265 | |
| Dec 18 | C | s2's reach emulated in j3c's tweak (base `pitch.js` untouched); each lever swept once each way, three seeds | port s2's code; a grid | state 265 | |
| Dec 18 | S | k1b reads the pairing rate on H3's definition (MLB 21.3 %); k2's true-30-ft reading gives MLB 14.7 % | re-target k2 at 14.7 % and stop | state 272 | |
| Dec 18 | S | k1b compares engine and MLB through the engine's flight formula (MLB 19.9 %); the 1.4-pt formula residual is named, not fixed | calibrate the formula to Statcast's path first | state 272 | |
| Dec 18 | S | k1b doesn't sweep release consistency (the engine's one release point is already perfectly consistent; MLB's offsets only lower the share) | build a per-type release lever | state 272 | |
| Dec 18 | C | k1b's choice lever is k2's rejection for every pitcher alike; the aim lever moves non-fastball targets only | weight by Game Calling; move both halfway | state 272 | |
| Dec 18 | S | k4b's spread target: the pooled H3 pair gap SD, x and z, within 3 % of MLB 2024's, set before any number was read | matching each type's plate SD | state 287 | |
| Dec 18 | C | k4b's unit: the pitcher-season-type with 30+ pitches; between-pitcher SDs with sampling noise taken out | per-game units | state 287 | |
| Dec 18 | C | k4b's release-plate link carries the release offset less the type's mean, so k4's type spots keep their means | carry the whole offset | state 287 | |
| Dec 18 | C | k4b's set: type release SD × 0.7 and the link 1 : 1 are fits; the drift (3.5 in x) and the other parts are MLB's measures | measure each from Statcast | state 287 | |
| Dec 18 | S | k3: Craftiness's rng draw kept and discarded, so every league is identical (not merely alike) | stop drawing it and prove the league changes only by the missing key | state 276 | |
| Dec 18 | S | k3: the audit tools' and the Savant prototype's mentions of Craftiness left as they are (records of past measurements, not the game) | scrub them too | state 276 | |
| Dec 18 | C | k3: `STEPS[3]` deletes Craftiness from every player in the five org lists, not only pitchers | pitchers only | state 276 | |
| Dec 18 | C | k3: the version-3 test reads a stored save written by the version-3 game (`fixtures/save-v3.json.gz`, 212 KB) | build a version-3 save in the test from version 2 + `STEPS[2]` | state 276 | |
| Dec 18 | C | k3: `player-page-check.js` counts Craftiness among its retired words (stricter) | only stop expecting it | state 276 | |
| Dec 18 | S | j3f: the levers swept from today's head, the set run on the head (two seed sets) and once at K1 | sweep at K1 (its runs already over the band) | state 292 | |
| Dec 18 | S | j3f: a fielding or carry lever judged on the paired replay of the engine's own balls, the seasons kept for runs, HR and the ledger (seasons move 0.6 between seed sets) | more seasons a point (about 12) | state 292 | |
| Dec 18 | S | j3f: the read and the carry emulated as per-play multipliers (outfielders' first step, `BALL.lift`) on balls under 80 mph at 15–50°; depth moves the three outfielders along their angles | a carry curve by exit speed | state 292 | |
| Dec 18 | S | j3f: direction pull / center / opposite at ±15°, Savant's spray for MLB, the engine's `spray` column for the engine | finer direction bins | state 292 | |
| Dec 18 | C | j3f: seed set 4–6 as the noise check; slopes from `r23j3e/curve.js`; the ledger gap from `runledger.js`'s RE identity; the engine's spray at face value (no grounder correction) | — | state 292 | |
| Dec 18 | S | r1: wild pitches, passed balls and balks inferred from runners' bases between pitches (no play text; stats API refused) | get the play-by-play feed first | state 290 | |
| Dec 18 | S | r1: r3's WP + PB targets are B-Ref's totals (0.29 + 0.05); the location numbers give only the shape | target the inferred level (0.21–0.32) | state 290 | |
| Dec 18 | S | r1: catcher and pitcher reads on W1 (1× the steal baseline, added after the first look); the pre-registered 5× region reported beside it | report on the 5× region alone (catcher unmeasurable) | state 290 | |
| Dec 18 | S | r1: total-errors target is MLB's 0.42–0.45 a team-game, not 289's "about 0.5" | keep 0.5 | state 290 | |
| Dec 18 | S | r1: balks and pickoff-throw errors stay one between-pitch bucket for r3 | split by a guessed ratio | state 290 | |
| Dec 18 | C | r1: fielder from spray; 30-step cells; leave-one-out pitcher/catcher adjustment; BB% and zone% counted from the pitches | — | state 290 | |
| Dec 18 | — | **The fourth tier, "Decided while you were away"** (major but reversible; a pre-set rule or written fork; Phase 2 branch only; never an owner's choice or what a player sees): **owner's choice, yes as written** (`state.md` 294) | keep three tiers | charter 5.1 | owner's choice |
| Dec 18 | A | k4c: 3f's fork taken (A at MLB's measured link failed, so k4b's named point was built and judged); it failed too, so nothing shipped | stop after A | state 301 | |
| Dec 18 | S | k4c: one `relc` for both axes (1.05 reads +0.23 / +0.17), fitted before the zone fit | a `relc` per axis | state 301 | |
| Dec 18 | S | k4c: the zone scale fitted to the before's zone % only, never to BB % | fit inside the zone band to land BB too | state 301 | |
| Dec 18 | S | k4c: nothing passed, so the build is kept as `r23k4c/build.patch`, not in `js/` with its keys off | ship the build with every key off | state 301 | |
| Dec 18 | S | k4c: one extra point (B at zone ×1.70) run as information only, never shippable | no extra point | state 301 | |
| Dec 18 | C | k4c: per pitcher × type release and spot offsets drawn from the player's id, new and old leagues alike; no save change | draw and store at creation | state 301 | |
| Dec 18 | C | k4c: per-throw release draw and the aim drift from the game's dice; drift once per pitcher × type per game, x only | one drift per pitcher per game | state 301 | |
| Dec 18 | C | k4c: release offsets for every type but the four-seamer; `relc` moves the plate by the offset less the type's mean | offsets on the four-seamer too | state 301 | |
| Dec 18 | C | k4c: k4's rule read per seed (seeds 1 and 2 each), BB within 0.38 of the before's three-seed mean, ledger as k4b read it; driftcheck's stricter 0.31 reported beside it | a seed-pooled reading | state 301 | |
| Dec 18 | C | k4c: no ladders on the points (a ship gate, and nothing ships); the before's ladders made | ladders on every point | state 301 | |
| Dec 18 | S | r2's ledger clause read as written: the ROE cut seen in `roll.GB` and the grounder groups' conversion counts as a miss | read the error classes' rollups as exempt | state 300 | |
| Dec 18 | S | r2 ships nothing; the candidate kept as `tools/lib/audit/r23r2/candidate.patch` | keep the mechanism with `ERR.adv` 0 (would ship the ROE cut alone) | state 300 | |
| Dec 18 | S | r2's total-errors bar kept at 0.41–0.46 (the owner's MLB 0.42–0.45 and 295 agree); ROE and advance-only midpoints sum to 0.37 | loosen the bar | state 300 | |
| Dec 18 | C | An advance-only error on a hit is the outfielder's who picked it up, only short of home, and it voids any throw for an out | the throw still made | state 300 | |
| Dec 18 | C | A relay's error only when a relay to first is thrown; the batter takes second if open; the play is an FC | the batter stays at first | state 300 | |
| Dec 18 | C | Box text "X advances on an error by the left fielder." | other wording | state 300 | |
| Dec 18 | C | The log's `err` carries `r` (ids moved), the play's `adv` and `scored`; no draw when `ERR.adv` is 0 | always draw | state 300 | |
| Dec 18 | C | The relay error's script: the throw reaches first with an `error` event | a throw past the bag (broke the script's speed check) | state 300 | |
| Dec 18 | C | `ERR.adv` fitted by a line through 0.02, 0.022 and 0.03 on seeds 1–2: 0.0224 | bisection | state 300 | |
| Dec 18 | S | j3g: "the rest" = the walks' and HBP's part of wOBA (additive weights, so balls in play + rest = the whole slope exactly); 292's split by per-ball rows differs by 0.13 in the low tercile | 292's split | state 305 | |
| Dec 18 | S | j3g: BB % = walks / PA, partial slope read literally (wOBA residualized on BB %, then on LA) with the Frisch–Waugh partial beside it, and with BB + HBP % | FWL alone | state 305 | |
| Dec 18 | S | j3g: each cache's own EV-p90 terciles and LA SD; bootstrap over hitter-seasons within a group (membership fixed, seed 1, 1,000 draws, one draw gives every statistic) | re-drawing the terciles each draw | state 305 | |
| Dec 18 | S | j3g: engine points are one seed set (seeds 1–3, `point.js`, three seasons) at head, C3 and K1; the intervals are read, not the digits | a second seed set | state 305 | |
| Dec 18 | C | j3g: Pearson r (with the bootstrap interval) for the LA–BB % and LA–K % links, points per SD beside it | — | state 305 | |
| Dec 18 | — | `pathPull` halved in j3b (3.88° → 1.94° a SD; Lift still pulls more): **owner's choice** | keep 3.88 | state 298 | owner's choice |
| Dec 18 | S | j3b's Lift gate is the balls-in-play slope inside MLB's interval (j3g), replacing d5's whole slope; the walks–lift and K–lift ties go to R2.4 | whole slope + a draw tie now | state 297, 298 | |
| Dec 18 | S | j3b's one fitted lever is E1's strength (a blend of C3's and E1's depth loss) | a hold | state 298 | |
| Dec 18 | S | The outfield 15 ft deeper ships in j3b, named, not fitted | its own fidelity packet | state 297 | |
| Dec 18 | S | Overnight, Opus medium packets go to cloud sessions the architect starts | wait for the owner to paste them in Duet | state 298 | |
| Dec 18 | S | j3b's fit stops at its bound t = 0 (runs 4.50 / 4.46 there), not carried below it | a negative t (a second lever in effect) | state 302 | |
| Dec 18 | S | j3b's closest point is t = 0 (closest on every failed part and the runs) | report K1 (t = 1) as written | state 302 | |
| Dec 18 | S | `PIT.soft` stays 0.89: d3's soft-1 test not run, since nothing ships and the paired worth is −1.23 / −1.49 | run a soft-1 variant anyway | state 302 | |
| Dec 18 | S | j3b's ledger part read against the starting head's ledger (the before), not the pinned base | the pinned base (an older head) | state 302 | |
| Dec 18 | C | j3b: `depthLoss` blended on the union of C3's and E1's knots (exact C3 at t = 0, E1 at t = 1) | E1's knots only (loses C3's kinks at t = 0) | state 302 | |
| Dec 18 | C | j3b: the rule's cache measures from `measure.js` on cache v2 2024–26 pooled (whiffs by type, GIDP, pop-ups, hard fly balls, opposite HR, pull share; flydir's 15° cuts); the fit's runs from `seasontest.js` | s1's and n1's quoted numbers | state 302 | |
| Dec 18 | — | The noise check: a pre-set rule the unchanged engine fails more than 1 in 10 is widened (equally, MLB intervals never narrowed) before the packet runs: **owner's choice** | rules as tight as written | charter 5.6, state 299 | owner's choice |
| Dec 18 | — | A lever for each gated target a mechanism moves, each named and MLB-fitted: **owner's choice** | one fitted lever a packet | charter 5.7, state 299 | owner's choice |
| Dec 18 | S | Packets that failed an unchecked rule (r2, the k4 re-run) re-run on fresh seeds under the checked rule, not re-judged on their shown numbers | re-judge the same runs | charter 5.8, state 299 | |
| Dec 18 | C | The noise check: at least six seed sets, the whole rule at once, bands widened by one common factor | per-gate checks | charter 5.6 | |
| Dec 18 | S | k4d: "the same zone definition" = the engine's zone box on `plate_x` / `plate_z`, written before any MLB number was read; Savant's attack zone shown as information | the attack zone | state 310 | |
| Dec 18 | S | k4d: MLB's count-group targets from 2024, cache v2 (2025, 2026 beside them) | a three-year mean | state 310 | |
| Dec 18 | S | k4d: `relc` kept at 1.05 (reads +0.23 / +0.16 at the clean SDs, inside MLB's ± 0.04) | refit it | state 310 | |
| Dec 18 | S | k4d: the behind-count scale at its ceiling (every cell at the 0.98 cap) for the closest point, since no value reaches MLB's zone % | stop before any point | state 310 | |
| Dec 18 | S | k4d: nothing passed, so the build is kept as `tools/lib/audit/r23k4d/build.patch`, nothing in `js/` | ship it keys off | state 310 | |
| Dec 18 | C | k4d noise check: six cyclic triples of seeds 4–9, each read as seeds 1–3; matched share and gap SD re-centred on the before's own values; six sets, so none may fail | six disjoint triples | state 310 | |
| Dec 18 | C | k4d: the widened factor applies to every band, the time cap included; runs and HR widened around their centres | widen all but the time cap | state 310 | |
| Dec 18 | C | k4d: a PA counts in a count group when any of its pitches came in it (MLB and engine alike) | the last pitch's count | state 310 | |
| Dec 18 | C | k4d: offsets drawn lazily, a memo of frozen draws per pitcher id × type in `ratings.js` | store them on the player | state 310 | |
| Dec 18 | A | k4d: four seed-1 calibration runs read before the widened rule was committed; the factor comes only from the head's seeds 4–9 | noise check first | state 310 | decided while you were away |
| Dec 18 | S | r3's noise check: 20 trials (every triple of seeds 4–9), whole rule at once, ledger as the triple's mean one-season ledger against r2's before | six single seeds | state 304 | |
| Dec 18 | S | r3's noise check reads the parts the head can't show (WP, PB, balks, advance-only errors, the cut ROE and total) as centre + deviation × √(6/5); runs, HR, earned share as they are | leave them out | state 304 | |
| Dec 18 | S | r3's widening: ×1.75 first (set by the head's HR level), replaced by the architect's correction: HR and `class.FB_HR` judged as drift, the factor recomputed without them, ×1.15 (correction arrived after the build and fit, before judging) | keep ×1.75 | state 304, 308 | |
| Dec 18 | C | Balk share of the 0.07 bucket = B-Ref balks 2024–26 (535 in 14,576 team-games, 0.0367) ÷ 0.07 = 0.52; the rest is pickoff-throw errors | an even split | state 304 | |
| Dec 18 | C | r3's fit: each lever to its own target on seeds 1–2, three points, a line through the origin (least squares) | a finer sweep | state 304 | |
| Dec 18 | S | WP, PB, balks and pickoff errors are drawn after any pitch that leaves the plate appearance open, with runners on; a wild pitch or passed ball replaces that pitch's steal check | only after balls; a separate pickoff loop | state 304 | |
| Dec 18 | C | WP/PB location: the engine's zone bottom 1.7208 ft (ZONE.bottom + the ball's radius) for r1's depth key; core-of-zone pitches never | the MLB sz_bot | state 304 | |
| Dec 18 | S | Dropped third strike: a third strike more than 1 ft under the zone, first open or two outs; the batter's later run is earned | any third strike in the dirt | state 304 | |
| Dec 18 | S | PB on the catcher's fielding line and the box note; a pickoff-throw error is E-1 on the pitcher's line | a separate line | state 304 | |
| Dec 18 | S | r3 gives the unearned-runs-by-source table though 306's fork doesn't strictly apply (WP seed 2 and total errors seed 1 also miss under ×1.15) | leave it out | state 304 | |
| Dec 19 | S | j3b2 step 0's "unchanged engine" = j3b's closest point (the packet's starting engine), not the head | the head `10472aa` (would measure j3b's move, not the rule's noise) | state 316 | |
| Dec 19 | S | j3b2: HR left out of the common factor as a level (1.236 on seeds 4–9) and judged on its band as written, 1.07–1.21, on each of seeds 1–3, seeds 4–6 beside it | widen HR's band by the factor too (would pass the unchanged level) | state 316 | |
| Dec 19 | S | j3b2: the runs' level on seeds 4–9 (4.63) flagged, not decided; runs read centred as a moved part | treat runs as a level | state 316 | |
| Dec 19 | S | j3b2: the fit made on seeds 4–7, so seeds 1–3 judge out of sample | fit on seeds 1–3 | state 316 | |
| Dec 19 | S | j3b2: the outfield offset at the top of its range (15 ft), the bloops under MLB's everywhere in 0–15 | past 15 ft (off the range) | state 316 | |
| Dec 19 | S | j3b2: `grassOn` lands on 1.0, its physical ceiling (the doubles fit put it there) | let it pass 1 | state 316 | |
| Dec 19 | S | j3b2: the doubles target is the packet's 1.61 (cache v2 2024–26 reads 1.579) | fit to 1.579 | state 316 | |
| Dec 19 | S | j3b2: nothing ships (triples); the fitted point kept as `r23j3b2/out/closest/engine.patch` on `10472aa` | — (the rule's outcome) | state 316 | |
| Dec 19 | S | j3b2: two information points (offset 7.5 and 0, seeds 4–7) run after the judgement, not judged, no refit | leave them out | state 316 | |
| Dec 19 | C | j3b2 noise trials: all 20 triples of seeds 4–9; the ledger between disjoint triples; moved parts centred × √(6/5); season parts per seed, slope and ledger pooled | six cyclic triples; per-seed ledger | state 316 | |
| Dec 19 | C | j3b2: one-season caches and ledgers, pooled by the mean of parts; bloops' terciles cut on the three seeds' pooled hitter-seasons | three-season caches | state 316 | |
| Dec 19 | C | j3b2: `depthDeep` overrides one knot of `depthLoss` (no renormalisation); `ofDeep` applied in `ball.js` defense with `FIELD.pos` back at 282 / 325 | renormalise the table; move `FIELD.pos` | state 316 | |
| Dec 19 | C | j3b2: the fit stepped by hand (secant on depthDeep and grassOn), MLB targets from cache v2 2024–26 pooled | a grid | state 316 | |
| Dec 19 | S | k4e: ρ measured per kind (release +0.43 x / +0.48 z links the release offsets; plate spot +0.34 / +0.42 links the spot offsets), sampling noise out, 2024-26 mean | the release's ρ for both | state 315 | |
| Dec 19 | S | k4e: the packet's stop taken when the behind group hit the 0.98 cell cap at MLB's spread (about 48 % against 57.28); no seeds 1-3 judged, no closest point | judge a closest point anyway | state 315 | |
| Dec 19 | S | k4e: nothing in `js/`; the build kept as `tools/lib/audit/r23k4e/build.patch` (keys off: checksum 405e6d40) | ship the build with keys off | state 315 | |
| Dec 19 | C | k4e: the noise check reads k4d's seeds 4-9 runs (`js/` identical, determinism checked on the before and seed 4) | re-run seeds 4-9 | state 315 | |
| Dec 19 | C | k4e: one `relc` (1.35) at the point where both axes miss MLB's link equally, every lever at 1 | the smallest passing `relc`; one per axis | state 315 | |
| Dec 19 | C | k4e: spread target = the within-pitcher plate-spot SD by count group, px and pz pooled over axes and types, pitch-weighted | per type or per axis | state 315 | |
| Dec 19 | C | k4e: zone % on the engine's own zone against MLB's attack zone; the ledger's FB group read without FB HR (drift) | the attack zone recomputed on the engine | state 315 | |
| Dec 19 | C | k4e: shared z per pitcher and axis drawn from the id, mixed at the throw by ρ (no stale mix in the id cache) | mix at draw time | state 315 | |
| Dec 19 | S | r4 reads the fork on its stated 1 % test (2.12 % disagree: the scoring rule first) and gives the bug-sized split (0.19 % over-flags; 1.40 % a missing carry-forward) beside it | count only clean bugs against the 1 % | state 314 | |
| Dec 19 | S | The re-scoring is compared by earned-run count on each play and half-inning, not run by run | identity-level matching (it gave 2.3–3.9 % on the first versions) | state 314 | |
| Dec 19 | S | MLB's (R − ER) ÷ E is given as measured (it holds passed-ball, interference and placed-runner runs) | subtract an estimate of those shares | state 314 | |
| Dec 19 | S | The placed runner is outside the reconstruction and makes no out in it | treat him as reaching on an error (an out) | state 314 | |
| Dec 19 | C | MLB side: B-Ref team pitching R − ER over fielding E, 30 teams a season, the League Average row dropped; the cache's regular season ends 2024-09-30, 2025-09-28, 2026-09-27; a plate appearance is a row with an `events` that isn't a caught-stealing, pickoff, stolen-base, wild-pitch, passed-ball, balk or other-advance | the pitching page's R and ER for the fielding E only; no date cut | state 314 | |
| Dec 19 | C | Engine side: seeds 1–3, three seasons each (season k of seed S is the league `S:k`, k = 0 the ledger's own), 43,770 team-games, on r3's candidate in a scratch worktree | one season a seed | state 314 | |
| Dec 19 | C | Re-scorer conventions (aid = bases an error, passed ball or pickoff-throw error gave; runners pushed ahead, not held; home runs score all; a dropped third strike's reach is a wild pitch; a ROE play lets runners keep their moves) with strictROE, k3AsPB and lenient variants; its first version's bugs fixed and disclosed | one convention set, no variants | state 314 | |
| Dec 19 | S | j3t: the four levers' names in the engine are read as `BALL.dare` for the batter-runner's stretch (no `RUN` key for it), the deceleration of a ball rolling 150+ ft out, `ofDeep` split corners / CF; five scratch keys (`ofDeepCorner`, `ofDeepCF`, `rollDecelOF`, `dareBat`, `dareBat3`) in a read-only hook, scratch worktree only | sweep only existing keys (`dare`, `rollDecel`), which move second base and every grounder | state 324 | |
| Dec 19 | S | j3t: the sweeps are judged on j3b2's pre-set rule as written, not its widened one | the widened bands | state 324 | |
| Dec 19 | S | j3t: the named set comes from an order written before the data (a lever alone; else fewest levers, fewest new keys, smallest move; additive prediction, verified once) and is named though it misses narrowly (doubles s1 by 0.02, pooled bloops by 0.003) | name a post-hoc passing set (`wallBack` .1 + `dareBat3` -.4 + `rollDecel` 6, passes on seeds 1-6, reported as information) | state 324 | |
| Dec 19 | C | j3t part (b): MLB's balls replayed with each batter's real sprint speed, spray clamped to +-44.5 degrees (the first run dropped 5.7 % as foul), six replays a ball with common random numbers, bases empty, average fielders, the standard park | replay.js's way (drop fouls, one speed) | state 324 | |
| Dec 19 | C | j3t part (a): hang time from the engine's flight of each real air ball, the fielder as the nearest outfielder to the landing spot (the cache has neither) | skip them | state 324 | |
| Dec 19 | S | r5: four readings where the answer key and 9.16's text part (the batter's-error play, the relief clause, a walk-off's runners left on base, a runner who reached on an error) are reported for the architect, not settled; the packet runs to the end and the key's gate is read on the raw count | stop at the first one before judging | state 321 | |
| Dec 19 | S | r5: the batter's-error play follows the key's primary (runners keep their moves); flagged against 9.16's benefit of the doubt (it decides the earned share: strict .920–.925) | build the strict reading | state 321 | |
| Dec 19 | S | r5: the relief pitcher's clause (Session 64) stays in the rebuilt rule | drop it to match the key | state 321 | |
| Dec 19 | S | r5: nothing ships; the r2 + r3 + r5 candidate kept as `tools/lib/audit/r23r5/candidate.patch` | ship the scoring fix alone | state 321 | |
| Dec 19 | C | r5: the earned-run rule runs on the logged events (an `emit` hook; `B3.game.earnedHalf` replays a half), so it repeats from the log | track the reconstruction on runner objects at each call site | state 321 | |
| Dec 19 | C | r5: a batter up again in the same half starts afresh in the reconstruction; the relief clause = the reconstruction's outs less the error-reached batters before the reliever came in | carry the earlier mark | state 321 | |
| Dec 19 | C | r5: ladders on seed 10 before and after; the drift guard (base on seed 1, seasons 1–3) compared only the ledger, so ladder flips and a league-line diff with the base's bands stand in | ladders on seed 1 | state 321 | |
| Dec 19 | C | r5: HR drift band 3.5 × SD × √(2/3) = 0.103 (the base's league band); `class.FB_HR` 4 × SD × √(2/3) (its ledger band); the key compared run by run in log order | other bands | state 321 | |
| Dec 19 | S | k4m: the fork's first half read literally: weighted mean distance of each type's gap to the same pitcher-season's four-seamer in the same count group, behind against even + ahead pooled (0-0 out of it); the noise-corrected reading and the readings against each group are printed beside it | judge on the noise-corrected rms or on 0-0 + even + ahead | state 320 | |
| Dec 19 | S | k4m: the fork's second half read on the engine's own zone box, with location by type and the spot offsets off together, from k4e's point q2 on seeds 1–2 (and from the build with levers at 1 as the clean reading) | the attack-zone bins as the judge | state 320 | |
| Dec 19 | S | k4m: the head's matched-share shortfall is read against MLB's `formH3` (19.94, the packet's 19.9), not `h3` (21.27); corrected after the first (e) table | the `h3` benchmark | state 320 | |
| Dec 19 | S | k4m names no lever; the count shape of MLB's gaps is given as a measurement (ratios to the even + ahead gap), the architect's ruling decides k4f | a recommended k4f lever | state 320 | |
| Dec 19 | C | k4m (a): panel of pitcher-season × type units with 15+ pitches of the type and of the four-seamer in each of the four groups; weight = the unit's pitches over the four groups, the same in every group; a pitcher bootstrap (200 draws) for the interval | per-group unit sets; a bigger minimum | state 320 | |
| Dec 19 | C | k4m (e): a pair's count group is its second pitch's count (0-0 is therefore empty; the first pitch's count is printed beside); the shortfall split into rate and mix | the first pitch's count as the key | state 320 | |
| Dec 19 | C | k4m (c) parts off alone with the levers kept (q2); the same from the build with levers at 1 added after the first table was read, to take q2's fitted levers out of the share. Parts: location by type = `typeSpot`, spot offsets = `spotSd`, drift, release link = `relc` 0 | q2 only; the release offsets (`relType`, `relThrow`) as part of the link | state 320 | |
| Dec 19 | C | k4m: MLB's (b) is read in this packet's own pass (it reproduces k4e's targets); the head is the unpatched build in the scratch worktree (every key off), seeds 1–2 | k4b's saved mlb.json for (b) | state 320 | |
| Dec 19 | S | b1: the rule's R2 (section 8's busiest reliever 60–80) kept as written though MLB 2024–26 fails it (84–96 in all 6 league-seasons); the target vs MLB flagged for the owner (proposal row [59]) | re-point R2 to MLB after the data | state 327 | |
| Dec 19 | S | b1: a reliever appearance = any pitcher but the team's first; ranks by relief innings; closer and setup man defined by use on both sides (most 9th / 8th entries with a lead of 1–3) | rank by all innings; the engine's labels against MLB's saves | state 327 | |
| Dec 19 | S | b1: MLB's margins rebuilt from the cache's base-out states (no score column; a run on a half's last play is lost); no B-Ref tables | fetch reliever tables for the margins | state 327 | |
| Dec 19 | S | b1: the owner's-choice rest rules (`REST.pen`, `REST.inRow`) swept as measurements only, never in a named set | treat them as levers | state 327 | |
| Dec 19 | S | b1: nothing named (no combination passes R1: ranks 6–8 stay 41–49 against 32–43); the closest set given with why it moves away from MLB's usage | name the closest set | state 327 | |
| Dec 19 | S | b1: `tenure.js` added after the sweep as a diagnosis (not part of the rule) | stop at the sweep's tables | state 327 | |
| Dec 19 | C | b1: rank bands = max(MLB seasons' range, 2 × head seed SD on seeds 1–6, 3 innings); R3 starters ±0.10 IP and ±1.5 pitches of the head a seed; two points a lever; greedy combinations up to 4 | other band forms | state 327 | |
| Dec 19 | S | k4f: the stop taken as written: the behind group at the 0.98 cap reaches 51.7 (spot offsets full) / 54.3 (off) at MLB's spread against 57.28; no seeds 1–3, no closest point judged | fit the rest and judge a closest point | state 326 | |
| Dec 19 | S | k4f: nothing in `js/`; the build kept as `tools/lib/audit/r23k4f/build.patch` (keys off play as the head, checksum 405e6d40) | ship the build with every key off | state 326 | |
| Dec 19 | S | k4f: the count factor multiplies k4's residual `typeSpot` offset, x and z alike (the packet's wording) | scale MLB's whole type gap; z only | state 326 | |
| Dec 19 | C | k4f: count factors per type = the type's gap in the group ÷ its even-and-ahead gap, 2024–26 means of k4m's raw distances | the mean of per-year ratios; noise-corrected distances | state 326 | |
| Dec 19 | C | k4f: the noise check's centre is the six sets' own mean, per-seed parts pooled over positions, each ledger part on its own mean | a centre per position | state 326 | |
| Dec 19 | C | k4f: `spotSd`'s scale as one multiplier on both axes, in the tweak (no new engine key) | a new tune key; per-axis scales | state 326 | |
| Dec 19 | C | k4f: seeds 4–9 runs reused from k4d (`js/` identical); fit probes start from k4e's q2 levers with the count factors added | re-run seeds 4–9; start at levers 1 | state 326 | |
| Dec 19 | — | The reach check before a shipping packet: **owner's choice** | none | charter 5.9, state 331 | owner's choice |
| Dec 19 | — | A seven-item plan review before every packet or wave: **owner's choice** | none | charter 5.10, state 331 | owner's choice |
| Dec 19 | S | k4 closed after five runs; the head's locations stay, the pairing shortfall logged | a sixth run on the cap or relc | state 329 | |
| Dec 19 | S | k2's tunnel term centred so the league's chase is unchanged; its asymmetric form reads the arsenal's expected matching (no memory across games) | an uncentred term with a BB lever; a per-pitcher history | state 331 | |
| Dec 19 | S | The noise check re-centres every part on the unchanged engine's mean (spread only) | widen to absorb the start's level | charter 5.6, state 323 | |
| Dec 19 | S | k2b: nothing ships (the matched chase residual +5.58 on seed 1 against 3.27–5.27); the build kept as a patch | ship with the matched side out | state 330 | |
| Dec 19 | S | k2b: `tunnelHit` held at its floor 0 (the fit asked for less than 0, a tunnel that cuts chase) | a negative `tunnelHit` | state 330 | |
| Dec 19 | S | k2b: no compromise point fitted to the gate (`tunnelMiss` 0.32 sits inside both bands but leaves MLB's −4.23) | judge that point | state 330 | |
| Dec 19 | S | k2b: the time miss (+29 %) reported with its cause and an unjudged fix (`speed.patch`, +4.5 %) | re-judge with the fix | state 330 | |
| Dec 19 | S | k2b: Game Calling's choice by rejection over whole plans (R2.3k2's form) | weights on the types only | state 330 | |
| Dec 19 | S | k2b: the norm covers every pitch the term may act on, same-type and middle pairs included, weighted by the chase chance | divide only matched and unmatched pitches | state 330 | |
| Dec 19 | C | k2b: the arsenal's expected matched-choice rate from the planned paths aimed at the zone's middle; `callLeague` its mean over league seed 1's staffs (0.0303) | a simulated plan mix per pitcher | state 330 | |
| Dec 19 | C | k2b: Game Calling read as rated, in `B3.ratings.CALL`, outside the groups and the cap | add it to `DEF` and the cap | state 330 | |
| Dec 19 | C | k2b: the catchers' choice-excess SD from three Game Calling levels on one league (slope × the catchers' z spread), judged on seeds 1 and 2 | per-catcher excess by split halves | state 330 | |
| Dec 19 | C | k2b: Game Calling priced at the pooled paired worth, 0.0089 per +10 (SE 0.0071) | price at 0 as noise | state 330 | |
| Dec 19 | C | k2b: the fits on league seed 1 only; seeds 2–3 read only in the judgment | fit on seeds 1–2 | state 330 | |
| Dec 19 | C | k2b: the noise check reads k4d's seeds 4–9 runs; the catcher SD, with no spread on the unchanged engine, stays out of the factor | new seeds 4–9 runs | state 330 | |
| Dec 19 | — | The packet routine R1–R6 (charter 5.11), R5 in its softer form: **owner's choice** | — | state 333 | owner's choice |
| Dec 19 | — | Failure allowed, bending not; the outcomes log read for over-correction (charter 5.12): **owner's choice** | — | state 333 | owner's choice |
| Dec 19 | — | Every routine packet in the cloud: **owner's choice** | Duet | state 333 | owner's choice |
| Dec 19 | S | T1 after the current queue; T2 now; T3 by the architect, not a packet | all at once | routine.md 8 | |
| Dec 19 | S | T2 compiled from the reports' printed numbers and tables, nothing re-run; a row is one gated number moved by one lever change on one head | re-read every sweep's raw out/ files | state 334 | |
| Dec 19 | S | Stale = js/ at the row's head differs from the checkout (or the checksum differs when the head is gone); stale rows kept and marked | mark by date | state 334 | |
| Dec 19 | S | per_unit only for one numeric key moved alone; combos (POINT.*) carry delta only; no extrapolation or fitted slope | a fitted slope per lever | state 334 | |
| Dec 19 | S | Two sweeps that disagree are both kept; sweeps with different bases (S, C3, the head) are separate sweeps, never merged | one merged figure per lever | state 334 | |
| Dec 19 | S | Whiffs, hangers and ledger parts are gated numbers in the map (89 numbers), not only the nine named in the packet | the packet's nine | state 334 | |
| Dec 19 | C | j3d read from `claude/r23j3d-lift` as a git object (state 271), not merged; its output files not re-checked against the report | merge the branch | state 334 | |
| Dec 19 | S | r6: fix (h) reads "not equal" (B-Ref NYY 2024 team ER 604 vs its pitchers' 607), so the earned-share gate reads the team-level count; the engine gains a `te` flag per run | gate on the pitchers' count | state 337 | |
| Dec 19 | S | r6: total errors judged on r3's corrected 0.4063–0.4637 (the stricter); the packet's written 0.474 printed beside | the written 0.474 | state 337 | |
| Dec 19 | S | r6: the steal-throw error moves the runner thrown at one base and any runners ahead of it in a row one each; nobody else | every runner moves | state 337 | |
| Dec 19 | S | r6: catcher's interference rolled once per plate appearance, at the batter's first swing (none without a swing) | at the first pitch, swing or not | state 337 | |
| Dec 19 | S | r6: `ERR.ci` and `ERR.stealThrow` fitted by a one-point linear scale on seeds 13–14, not refitted | a second fit run on the same seeds | state 337 | |
| Dec 19 | C | r6: the CI pitch logged with result `I` (exported as Statcast's foul, event `catcher_interf`); the box's batting key `CI` (a PA, no AB; not a season stat) | a pitch code shared with fouls | state 337 | |
| Dec 19 | C | r6: the steal throw logged as event `sbe` after its pitch's steals; its play-by-play joined to the steal's line | a field on the `sb` event | state 337 | |
| Dec 19 | C | r6: both new chances flat (no Hands, no catcher rating) | × Hands as the other errors | state 337 | |
| Dec 19 | C | r6: the strict reading flat, no "certain advance" exception (fix (e)) | an exception for certain advances | state 337 | |
| Dec 19 | C | r6: key v2 compared run by run in log order against the team flags; the pitchers' flags beside it as information | count-level comparison | state 337 | |
| Dec 19 | — | The busiest reliever's target is MLB's 84–96 innings, replacing section 8's 60–80: **owner's choice** | keep 60–80 | DESIGN.md 8, state 342 | owner's choice |
| Dec 19 | S | No bullpen packet in R2.3: the rank curve is roster churn (franchise work), the usage pattern a later manager pass | lengthen middle relievers' outings | state 342 | |
| Dec 19 | — | 🚩 Heavy reliever workload must cost something (lost stuff and/or fatigue and injury risk), sized by design, not data; any packet on workload, fatigue, injuries or the bullpen reads it first: **owner's direction** | free innings at MLB's usage | DESIGN.md 8, plan.md backlog, state 343 | owner's choice |
| Dec 19 | — | j3b3 owns the run level: runs 4.3–4.6 on the mean of fresh seeds 25–30; L1's fork if it misses: **owner's choice** | runs on 1–3 alone | state 346 | owner's choice |
| Dec 19 | — | Fit seeds and judge seeds kept apart; level parts on six+ fresh seeds; R5 reworded (level parts judged once on the six-seed mean): **owner's choice** | judging on fitting seeds | charter 5.13, R5; state 347 | owner's choice |
| Dec 19 | C | A one-page "rules changed" note at every hand-off | none | routine.md 9, state 348 | |
| Dec 19 | C | A packet's completion message says only "report pushed"; step 0 committed before the build | verdicts in the message | phase2-r23 2, routine.md 9 | |
| Dec 19 | C | The extra-inning rate read beside r6 and in L1 | not read | routine.md 9 | |
| Dec 19 | S | j3b3: two befores on seeds 19–21: the start (j3b2's closest point) for the levels (whiffs, HR drift), the head for the ledger (fix (e)'s classes are moves against the head) and the main drift check | one before for everything | state 340 | |
| Dec 19 | S | j3b3: fix (e) judged word for word (each named class toward MLB against the head, any size), tightened from step 0's softer code before any judged number of the point; same verdict either way | step 0's past-the-bar reading | state 340 | |
| Dec 19 | C | j3b3 seeds: noise 10–15, fit 1–6, judge 19–21, run level 25–30 (charter 5.13) | noise on 4–9 (j3b2's fit seeds) | state 340 | |
| Dec 19 | C | j3b3 step 0: every per-seed and pooled part re-centred; runs and the whiffs out of the factor; HR in it (f = 1.3) | HR's band unwidened | state 340 | |
| Dec 19 | S | j3b3: all seven whiff types judged as drift against the start (fix (f)) | FS and CU as levels, the rest on ±1.0 | state 340 | |
| Dec 19 | C | j3b3: HR as drift against the start read, not gated (fix (g): "the band stays") | gate it | state 340 | |
| Dec 19 | C | j3b3: GIDP fitted to 0.650 (j3b2's measure on cache v2, fix (c)) | (b)'s 0.655 | state 340 | |
| Dec 19 | C | j3b3: the outfield offset left at its 15 ft bound (bloops .639; MLB's .669 out of reach) | past 15 ft | state 340 | |
| Dec 19 | C | j3b3: seeds 22–24 not run (R5 re-judges only a pass) | run them for information | state 340 | |
| Dec 19 | S | j3b3: nothing ships; the owner's exit (a) doesn't apply (the miss is the ledger, not triples) | ship with the ledger miss logged | state 340 | |
| Dec 19 | C | j3b3 flag: `RUN.dareBat3` is copied into every player's run inputs (anchor.test.js fails); a ship updates the fixture or keeps it out | move it to BALL | state 340 | |
| Dec 19 | — | j3b3's exit if triples are the only miss: ship with the shortfall logged: **owner's choice** | close the goal | state 349 | owner's choice |
| Dec 19 | — | The busiest reliever's target MLB's 84–96 confirmed: **owner's choice** | revert to 60–80 | state 349 | owner's choice |
| Dec 19 | — | A bullpen-roles measuring packet in R2.3 now (siding with the independent review over the architect): **owner's choice** | after R2.3 | state 349 | owner's choice |
| Dec 19 | — | k2 closed for R2.3 as a measurement; the tunnel and Game Calling's choice reopen with k4 in the pitch-location pass; Game Calling stays inert: **owner's choice** | restate the target; reopen k4 now | state 351 | owner's choice |
| Dec 19 | S | b2 (state 350): win expectancy built from cache v2 (kernel table by inning, half and x = lead ± run expectancy; one table for both sides and the engine), Tango's leverage index, read at the first batter; the margin error said, not corrected | a typed-in table; a raw cell table; a logistic | state 350, `r23b2/we.js` | |
| Dec 19 | S | b2: position players pitching (100+ plate appearances, 30 or fewer outs pitched in the season) left out of MLB's measures (273 appearances) | keep them | state 350, `r23b2/mlb.js` | |
| Dec 19 | S | b2: roles by use on both sides (closer, setup, long = 4.5+ outs an appearance over 8+, middle); the engine's labels apart; tied 9ths as their own row | rank by labels or saves | state 350, `r23b2/measures.js` | |
| Dec 19 | S | b2: the pre-set rule (five role measures, bands from MLB's seasons and the head's seed SD, R3 starters held, R4 runs, R5 workload); **R5 amended after reading the head (81.9 busiest on 25–30): "not above 96 innings, most games at most 75", the lower 84 only printed** | the rule as first written | state 350, `r23b2/report.js` | |
| Dec 19 | S | b2: the leverage-ordered entry is a measure-only prototype under B3_TWEAK, never a build proposal; points E, F and the combinations were added after reading A–D on seeds 25–30, so "named" means "exists on 25–30" (seeds 1–3 the independent look) | a build; a fit on 25–30 | state 350, `r23b2/tweaks/protolib.js` | |
| Dec 19 | C | b2: b1's knobs re-swept alone only for the four nearest (`middleOuts` 3, `oneInning` all, `keepTop` 1, `middleRest` 0) and with the best prototype point | b1's 21 points again | state 350 | |
| Dec 19 | — | The finish line: at most 8 more packets to finish R, then ship what passes and log the rest: **owner's choice** | no cap | state 354 | owner's choice |
| Dec 19 | S | Counting: packets dispatched from now; b2, second readers, independent reviews and the merge don't count; a failed packet counts | count b2 and readers | state 354 | |
| Dec 19 | — | R2.3 ends early: at most 2–3 more packets; R2.4 and R2.5 not rushed or capped (replaces the 8-packet line): **owner's choice** | the 8-packet cap | state 355 | owner's choice |
| Dec 19 | S | j3s: the Speed property judged on Session 20's yardstick (`runningdefense.js`'s speed part, MLB +0.34 a ft/s), by a rule committed before the data | a new speed-tercile cut from cache v2 | state 360 | |
| Dec 19 | S | j3s: the rule's lenient reading (within 2 SE of MLB *or* no further than the head's); it fails both | MLB ± 2 SE alone | state 360 | |
| Dec 19 | S | j3s: stopped at the Speed finding; the re-check (25–30, 22–24, browser checks) not run, seeds kept fresh | run it for information | state 360 | |
| Dec 19 | S | j3s: the five pinned tests updated in the kept `tests.patch`, not in `tools/tests/` (nothing ships); the *when* error test restated from the squarest timing, flagged | commit them on their own | state 360 | |
| Dec 19 | S | k4o's "build" = k4f's point e (the fit's last point); the head beside; a corrected-factor variant ("buildfix") beside, never in its place (k4m's even / ahead labels are swapped) | k4f's other points; silent correction | state 358 | |
| Dec 19 | S | k4o's probe target = MLB's chase / waste split by count, each of `chase`, `buryOff`, `insideOff` alone and the three scaled together per group | the waste share of all pitches as the target | state 358 | |
| Dec 19 | S | The fork's "a point" = any point of the sweep: literal branch (ii); points that keep every group's split within 3 points: (ii-0). Both printed, the architect rules | choosing one after the fact | state 358 | |
| Dec 19 | C | MLB's interval = pitcher bootstrap (1,000) ∪ the three seasons' range; "farther out" = seeds 31–36 mean over the upper bound and 5 of 6 seeds; mismatch read on `formH3` both sides (unmatched / all pairs) | one season; real path against the formula | state 358 | |
| Dec 19 | C | Distance off the edge = the farthest single side, feet, 0.02 ft histogram; zone % = heart + shadowIn on both sides | corner hypotenuse; the engine's `inZone` | state 358 | |
| Dec 19 | C | The probe's response runs extended down once (0.3 / 0.2 / 0.15); the zone-aimed landing table and the split-kept reading added after the first read (named) | stopping at the first grid | state 358 | |
| Dec 19 | S | k2r stops after step 1: `formH3` like-for-like +4.08 / −4.60 is within 0.5 of the real path's +4.27 / −4.23 (fix 7), and the matched window's top (5.08) is at the engine's floor (5.05–5.58) | running step 2 on the borderline reach | state 365 | |
| Dec 19 | S | "About MLB's real-path values" (fix 7) = both residuals within 0.5; reach: stop under +5.05, borderline 5.05–5.58 (the architect rules); both set in the script's header before any number | other thresholds | state 365 | |
| Dec 19 | S | The engine's judged tunnel measure (`r23k4/engine.js` `tunnel()`, k2b's judge) reads `form30`, not the packet's `formH3`; MLB measured on both and on the real path | choosing one silently | state 365 | |
| Dec 19 | C | Target = pooled 2024–26 (strata over the pooled sample), seasons beside; tolerance max(1.0, bootstrap half-width) with strata recomputed per draw, the seasons' range reported not added | 2024 alone; the union | state 365 | |
| Dec 19 | C | j3m's arms beyond the packet's list: `attack`, `depthPull` (+ depthMap, `sprayLA` back), `lateLoss`, TYPE `reach`, `devRead`, `ballkeys` | only the packet's six named parts | state 372 | |
| Dec 19 | C | Two pair arms after reading the singles (`attack+reach`, `attack+depthPull`), pre-written in `fork.md`'s addendum; the weaker of level and slope governs a share | pairs of the top two on one metric only | state 372 | |
| Dec 19 | C | Grounders' spray: neither GBS factor, pull / center / opposite at ±15° on the batter's side, Savant `hc_x` / `hc_y` against the engine's `sp` | GBS 0.95 on both | state 372 | |
| Dec 19 | C | j3m: 3,000 games a cell, seeds 55–57 as `j3m-s<seed>-L<Speed>:<n>`; SE over seeds / √3, paired SEs for differences; both Speed yardsticks read (they agree to 0.01) | more games; one yardstick | state 372 | |
| Dec 19 | S | j3s2: the whiffs' "combined engine's start" read as j3b3's own point (c931fd9 + its closest patch, no r6), written in `rule.md` before data | the head (r6 without j3b3) | state 370 | |
| Dec 19 | S | j3s2: the re-check run in full after the restated Speed line was seen to fail on its fixture (no lever moves, so the numbers stand) | stop at the restatement, seeds 22–30 kept fresh | state 370 | |
| Dec 19 | S | j3s2: nothing ships, so `js/` and `tools/tests/` stay the head's; the combined engine kept as `out/closest/` patches | leave it in `js/` | state 370 | |
| Dec 19 | C | j3s2: the level parts' mean = the mean of the six seeds' values (pooled count beside); the head's 20-set Speed ratio measured beside; infield-hit and grounder caveats cited from 360 / 372 (same `js/`), not re-run; no ladders or drift check | pooled count; re-measure the caveats | state 370 | |
| Dec 19 | S | x2: ladders run on all six seeds 58–63 (reference seed 58), not seed 58 alone, so the ladder bands have spread | seed 58 only (every ladder band the 4 % floor) | state 379 | |
| Dec 19 | S | x2: ladder band 4.7 × the six seeds' range (7 × of three seeds scaled by the expected range 2.53 / 1.69); not reshuffle-tested, flagged for the architect | 7 × on six seeds (about 50 % wider); a reshuffle test inside x2 | state 379 | |
| Dec 19 | S | x2: `base-r24.json`'s run seeds are 58, 59, 60 (league mean, pooled ledger), so packets on the head run the base's seeds and 58–63 stop being fresh for a judge | run seeds 1–3 (fitted on, run a little cool) | state 379 | |
| Dec 19 | C | x2: the kit also holds `league/` (earned share, errors, GIDP, doubles, triples per seed, MLB on cache v2) and `seeds1-3/` (the head on the old base's seeds, drift check against base-r23) | only the item's runs | state 379 | |
| Dec 19 | C | x2: the ledger base is six one-season ledgers (58–63) with the pooled 58:3 ledger as the base value, base-r23's form | one pooled ledger (no spread) | state 379 | |
| Dec 19 | C | x2: the drift check against base-r23 is reported as counts and the biggest moves, not mapped row by row to r6's and j3b3's reports (base-r23 dates from state 291) | map every row | state 379 | |
| Dec 19 | — | j3b3 ships with its caveats; the contact pass first after R2.3: **owner's choice** | don't ship; one more build | state 375 | owner's choice |
| Dec 19 | — | j3b3 shipped: doubles judged on the three-seed mean (R5); the Speed test on the mean of 20 contact sets at the 2× bar: **owner's choice** (the final review calls the Speed test loosened in effect, after the data) | keep the per-seed read | state 377, 381 | owner's choice |
| Dec 19 | S | x2 without a second reader (no rule or verdict) | a reader on a tooling run | state 378 | |
| Dec 19 | C | x2: ladders on all six seeds; ladder band 4.7 × the range; run seeds 58–60; the kit holds more than listed; the ledger's spread from six one-season ledgers | (each in 379) | state 379 | |
| Dec 19 | C | The reshuffle test of `base-r24.json` owed to the final review (run there: 0.56 % overall, the league line 4 %) | run it in x2 | state 380, 381 | |
| Dec 19 | S | The R2.3 final review's findings logged in the backlog; the tools fix (`engine.js`'s between-pitch events) before the contact pass; the contact pass widened | packets now | state 381 | |
| Dec 19 | — | Earned runs on the strict reading of 9.16 (runners on the batter's-error play hold in the reconstruction): **owner's choice** | the looser reading | DESIGN.md 2, state 382 | owner's choice |
| Dec 19 | S | R2.4t: the league line's and ledger's drift bands widened at this re-pin, each kind to its own 1 % on the reshuffle (seeds 64–69), the smallest multiplier, never narrower | a later packet | state 383 | |
| Dec 19 | S | Seeds 64–69 become noise seeds (R2.4t's reshuffle) and aren't judged on again; new packets' seeds from 73 on (64–72 read by the final review) | fresh seeds for the reshuffle (73–78) | state 383 | |
| Dec 19 | C | R2.4t on Sonnet, no second reader (a tooling packet: 378's default kept); branches `claude/r24*`, the watcher's `PAT` | Opus; a reader | state 383 | |
| Dec 19 | S | The contact pass as measure-then-ship: c1 (levers' reach, the coupling rows) then c2 (ship) | a shipping packet with a hand-worked reach check | state 385 | |
| Dec 19 | S | c1's levers: attack, depthPull, sprayLA, sprayTop, pullAt0, reach, depthLoss + depthDeep, depthLA, launchCurveUnder, the low-angle carry, an infield fielding key, wallBack; two pair arms by a pre-set rule; one confirm arm | the j3m parts only | phase2-r24 2.2 | |
| Dec 19 | C | c1 on Opus medium; bands MLB's 2024–26 range (widened to pooled ± bootstrap SE where narrower); seeds sweep 73–75, noise 79–84, judge 85–90 | Sonnet; pooled ± 2 SE | state 385 | |
| Dec 19 | S | R2.4's order m → a → b → c → d (movement before the sweeper; generation before the Overall) | generation first | phase2-r24 3.2, state 387 | |
| Dec 19 | S | `PIT.soft`'s re-check goes to R2.5 (a level constant, after generation) | R2.4 | phase2-r24 3.1 | |
| Dec 19 | S | T1 (rule format and judge) built before R2.4's first shipping packet | keep hand-written judges | phase2-r24 3.1 | |
| Dec 19 | C | R2.4m's fork: the seam part is shown only if it repeats year to year at r ≥ 0.5 | another threshold | phase2-r24 3.2 | |
| Dec 19 | S | Mastery stays the movement's quality (in R2.4a: the spin-to-shape skill, efficiency and seams); consistency stays a small term. Measured: consistency predicts whiffs r −0.17 to +0.12 with shape held; rise-for-slot +0.26, VAA +0.45 | Mastery as consistency (the Dec 13 suggestion) | state 388 | |
| Dec 19 | — | Opus medium work goes to Duet (the owner pastes the architect's prompt into a Duet thread); Sonnet packets stay cloud sessions: **owner's choice** | cloud sessions for Opus | state 389 note | owner's choice |
| Dec 19 | S | c1's scope defaults (state 394): the fitted-key bound narrows the solve (closes `attack` by mean LA); two fielding keys; ledgers on every arm; `ifh` 0 for arms without `speed.js`; band rules for runs, ledger groups and `ifh`; `reach`, `sprayAng`, `ofDeep` scales; the 13-lever confirm point | (each in 394) | state 394 | |
| Dec 19 | S | After c1's branch (ii) + (iii): no lever-only c2; c1b measures the three named mechanisms (exit-speed tails, grounders' spray by speed, liners' catch) as sandbox prototypes, then c2 ships mechanisms and levers together | c2 now with the reachable keys (moves opposite-field HR and K % the wrong way) | state 396 | |
| Dec 20 | S | c1b's scope defaults (state 398, listed at its top): `fork.md` amendment 1 (C's category (a) narrowed to 8.3–9.8 ft, before the head's reads); A's base for B and C = the cap at 102.5; held numbers break only past 2 pooled SE; B fitted offline then one arm; C's two rows; the joint rule run as a read; one read-only arm outside the bounds; the prototype forms | the rules as written (C's row A by construction; c1's no-noise "never worse") | state 398 | Claude's default |
| Dec 20 | S | After c1b's three (iii)s: **the contact pass splits into three goals, built one at a time, each with its own two strikes**: c2 = A, the squared-up ceiling (exit speed by bat speed and by pitch speed, the fastball / off-speed split); then B, a narrower grounder spray (c3); then C, the liners' catch with the doubles moved elsewhere (c4, or folded into R2.5 if A and B leave it small). A first: the only part with a measured physics error pointing at one mechanism, and its exit speeds feed B's and C's cells | all three mechanisms in one c2 (three unknowns in one strike); close the pass with the limits logged and go to R2.4 | state 401 | Claude's default, flagged |
| Dec 20 | S | c2's scope defaults (state 403, listed at its top): the reach stop read on the buildable set; H1 (b) on each side's own ceiling; H2's one-term rule; fixed bat speed by direct standardization; M2's transform by bat bin; the after-fork reads; coupling rows as transform points | the whole grid; a regression | state 403 | Claude's default |
| Dec 20 | S | c2m's scope defaults (state 405, at its top): R_A reported with its floor; no new logging (T1 a factor transform); T1's power form; contact incl. foul tips; ≥ 300 tracked swings; the four components' definitions; a side read with c1b's knee; HR and doubles estimated from cell rates | a new runner; a log-shift | state 405 | Claude's default |
| Dec 20 | — | **Goal A (the exit-speed tails) closed** with its limits named: 95–105 (24.0 against 30.5), the pitch-type order (FF − CH −2.3 against +5.3), the 75–95 pile-up; carried: the fast-swing contact slope (to R2.4c and R2.5's review), the 75–95 pile-up (to c3): **owner's choice** | ship the bug fix (T1 with a knee) as strike 1 | state 407 | owner's choice |
| Dec 20 | — | **Goal B (grounders' spray) closed** before dispatch (c3's premise refuted by its reader: fair grounders too centered, not too wide; MLB's center dip; the pull-by-speed rise missing); **goal C (liners' catch) folded into R2.5**: **owner's choice** | a measuring packet for B; c4 as its own packet | state 409 | owner's choice |
| Dec 20 | S | **The playbook** (`docs/overhaul/playbook-r24-r25.md`): with the owner at the weekly usage limit, each Duet thread runs one step end to end (plans it with the routine, an independent reader as a sub-agent, builds, merges into the Phase 2 branch, names the next prompt); T1 (one rule format and judge) stays unbuilt, each packet writes its own judge | the architect session plans and merges each packet; T1 before R2.4a | state 409 | Claude's default, flagged |
| Dec 22 | — | All coding work, Sonnet or Opus, runs as cloud sessions the architect dispatches; the packet system stays (replaces the Dec 19 Duet row): **owner's choice** | Opus in Duet threads | state 410 | owner's choice |
| Dec 22 | S | R2.4m's plan: the seam part read in inches across the spin's push, with efficiency, slot and velocity held; its whiff value decided on 2021–23 only; engine read on seeds 101–103 | the outline's raw-angle repeat alone | phase2-r24 3.3 | Claude's default |
| Dec 22 | — | Third tries go by written rules, not the owner's permission: **owner's choice** | asking each time (R2 as adopted Dec 19) | state 413 | owner's choice |
| Dec 22 | S | The third-try rule's content: doors A (attainable: a third of the gap closed, a measured cause, reach shown), B (a different mechanism that reaches in a sandbox), C (stop); the third is the last without the owner | no cap on tries; a softer progress test | charter 5.11 R2; state 413 | the cap: kept by the owner (Dec 22); the rest Claude's default |
| Dec 22 | — | Mastery carries the pitch quality that doesn't show as movement, beside some inches (amends "Movement = Spin + Mastery", Dec 11): **owner's choice** | a hidden trait per pitch; movement does all the work | state 416 | owner's choice |
| Dec 22 | S | R2.4a's plan: a seam draw per pitcher and type inside the held movement spread; `MOVE.play` for Mastery; `moveSd` cut to MLB's ride; a seam whiff term for FF and SL only; `effLink` kept; the spin / seam split computed but shown nowhere | the full Magnus rebuild; showing the split now | phase2-r24 3.4 | Claude's default |
| Dec 22 | — | Adjusting pitches and swings, as in the toys, is a key part of the game and the engine must support it: **owner's choice** | — | state 419 | owner's choice |
| Dec 22 | S | R2.4e, the adjustable inputs, added to R2.4 after the sweeper: a saved adjustment on top of the natural draws, nothing changed when none is set | after R; inside R2.4a | state 419; phase2-r24 3.2 | Claude's default |
| Dec 22 | S | R2.4a's scope defaults (state 418, at its top): the reach check as the grid, two points, then at most six rounds, each point passing every line itself; `playC` fitted to each type's whiff level; `MOVE.mMid` (Mastery's inches shrink toward the league's mean); the reach check's hanger rows read on 104–106; after the stop, only the unchanged engine read on new seeds | going on until a point passes; c at a mean factor of 1 only; shrinking toward 50; the hanger rows on 58–63 | state 418; `tools/lib/audit/r24a/fork.md` | Claude's default (nothing shipped) |
| Dec 22 | S | R2.4a's re-run: Mastery adds no inches to the four-seamer (unseen quality only there); Spin gets its own small whiff link; gates added for Spin and efficiency | E as it stood (Spin at a third of MLB's worth); fewer Mastery inches | state 420; phase2-r24 3.4b | Claude's default |
| Dec 22 | S | R2.4a's gates 3 (means on the same pitchers) and 6 (hanger rows near their limit at the head) redefined after the reach stop, reader to check for loosening | judging as written; widening every band by 2.75 | state 420; phase2-r24 3.4b | Claude's default |
| Dec 22 | S | R2.4a's re-run (state 422, at its top): gate 3's "same pitchers" written as a unit (250+ pitches, 80+ swings) on both sides and judged so; stopped after two of four fitting rounds, because no allowed lever moves the missed lines; P2 kept as a patch | any pitcher of the type (418's read, no miss at P2 on 104-106); rounds 3 and 4 | state 422; `tools/lib/audit/r24a2/fork.md` | Claude's default (nothing shipped) |
| Dec 22 | — | R2.4a's re-run, details: Spin's link reads the pitch's rpm before the fade; the manager's read on ids HOM-SP-1 to 12; 800 games a paired-worth sample | the faded rpm; other ids | state 422; `r24a2/fork.md` | Claude's default (nothing shipped) |
| Dec 22 | S | R2.4a's mean-break line replaced a second time: the build's own shift from the formulas (0.05 in), the played mean only as a bug check; Mastery's inches centred on the pitches thrown | the same pitchers within 0.10 in (failed on luck); any pitcher of the type | state 423; phase2-r24 3.4d | Claude's default |
| Dec 22 | S | Hidden draws repeat in every league: fixed in R2.4e with a saved salt for new leagues, old saves unchanged | now, inside R2.4a; leave it | state 423 | Claude's default |
| Dec 22 | S | R2.4a on to the judge (state 424, at its top): gate 3b judged with the zeroed head's pitches as weights, as the code had it before the result; point N kept as `candidate2.patch` | the normal head's weights (passes; seen only after the result) | state 424; `tools/lib/audit/r24a2/fork2.md` | Claude's default (nothing shipped) |
| Dec 22 | S | R2.4a's gate 3b ruled on with both numbers known: weighted by the normal head's pitches (as `fork.md` defines head), and a second line added that doesn't depend on the weights | the zeroed head's weights (a miss by 0.034 in on the splitter) | state 425 | Claude's default |
| Dec 22 | S | R2.4a stopped at its noise check as written (factor 1.55 against 1.5); `js/` and tests back to the head, the build kept as `build.patch` | go on to the judge with paired noise (factor 1.1, computed after the stop) | state 426 | Claude's default (nothing shipped) |
| Dec 22 | C | The Swing path test compares 20,000 paired swings instead of 8,000 unpaired, same assertion (it failed on luck); in `build.patch` only | leave it and call the test a miss | state 426 | Claude's default (nothing shipped) |
| Dec 22 | S | R2.4a's noise factor from the measured paired noise (1.1), not from two independent sides (1.55, a stop) | the stop; a wider limit | state 427 | Claude's default |
| Dec 22 | S | R2.4a's judge: 113-118 (and 119-124) also read after the verdict to explain the misses, so 119-124 are spent for the next try | leave 119-124 unread but for CH's hanger | state 428 | Claude's default |
| Dec 22 | C | R2.4a's gate 5 samples and Spin's and efficiency's worths not salted; the noise factor 1.1 never applied to MLB's intervals, 3a-3c, pitch shares or time | salt them; widen every line | state 428; `tools/lib/audit/r24a2/fork2.md` section 8 | Claude's default |
| Dec 22 | S | R2.4a's try 2: fitted on 21 seasons, judged only at an estimated 80 % chance to pass; gates 3a and 3b get a band from their own noise, every other line unchanged | the judge straight away; softer lines for 8b and the changeup's hanger | state 429; phase2-r24 3.4e | Claude's default |
| Dec 22 | S | R2.4a's try 2: the four-seamer's own spin draw moves the ball (`spinRide`), sized on MLB's ride per SD of spin rate; the changeup's levers dropped | fitting the link and f alone (about 70 % at best) | state 430; phase2-r24 3.4f | Claude's default |
| Dec 22 | S | R2.4a try 2 stopped after two of five fitting points: with all lines but one centred the chance is 59 %, so no point reaches 80 % | play the other three | state 431 | Claude's default (nothing shipped) |
| Dec 22 | C | `fork3.md`'s details: the start counts as the first of five points; gate 10 on the plain SD of spin rate, as MLB's 0.59 was read; bands with a standard error fixed from 21 seasons x sqrt(21 / 6); `mMid` from the head's pitches | five rounds after the start; the SD that velocity and arm angle don't explain | state 431; `tools/lib/audit/r24a2/fork3.md` | Claude's default |
| Dec 22 | S | R2.4a's try 2 is judged on 24 seasons, not six, with every band as wide as before | wider bands; fewer lines; 18 seasons | state 432; phase2-r24 3.4g | Claude's default |
| Dec 22 | S | R2.4a try 2 counted as a miss on one line of 104 (the changeup's hanger, 0.054 over), as the rule says; `js/` back to the head, `build2.patch` kept | ship with the miss named; play more seasons | state 434 | Claude's default (nothing shipped) |
| Dec 22 | S | After movement's second miss: a measuring pass on the changeup's hang before any door opens; the third build needs an 85 % chance to pass over 45 seasons | a third build at once; the 2.51 line moved | state 435; phase2-r24 3.4h | Claude's default (under the owner's third-try rule) |
| Dec 22 | S | Movement gets one measuring pass after its second miss; without a cause and a way forward it closes (door C) | measuring until a cause is found | state 435 | Claude's default |
| Dec 22 | — | The Overall's re-pricing moves from R2.4d into R2.5c; R's final review runs at extra high effort: **owner's choice** | priced in R2.4 and again after R2.5's levels; high | phase2-r25 | owner's choice |
| Dec 22 | C | The R2.4 review runs at high effort | medium; extra high | phase2-r25 | Claude's default |
| Dec 23 | S | In the changeup's measuring pass, levers already under 85 % with gate 3b left out were not played with zeroed draws; arm A3 read on 44 seasons (an engine error stops the 45th) | play every lever's zeroed seasons; swap in another season | state 436; `tools/lib/audit/r24a3/fork.md` | Claude's default (nothing shipped) |
| Dec 23 | S | Movement: one reach check with the CPU's mix blind to the seam part, at most two points, the 85 % bar kept; under it door C | close now at 83.3 %; lower the bar; the seam part taken off the changeup | state 437; phase2-r24 3.4i | Claude's default (under the owner's third-try rule) |
