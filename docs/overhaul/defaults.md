# Claude's defaults: the running list

The rules: `part1-charter.md` section 5 (owner's choice, Dec 18, 2026). Tiers: **C** calibration and tooling, **S** scope-shaping. Questions for what a player sees go to the owner, so they aren't listed here. Mark: keep / changed / revisit (the owner's, once reviewed; blank until then). Earlier defaults stay where they were recorded (`state.md`, the phase plans); this list starts with R2.3's second half.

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
| Dec 18 | S | s2 stopped, nothing shipped: the reach read stays in `pitch.js`, inert (absent = 1); the candidate kept as a tweak file | revert `pitch.js` too | state 257 | |
| Dec 18 | C | s2's drift "before" is `base-r23.json`'s bands with values from a run on the starting head (`r23s2/rebase.js`) | compare against `base-r23.json` (predates s3 and m) | state 257 | |
| Dec 18 | S | s2 ran the full after gates on the candidate after the tag-up stop showed, so the rest of the rule is read | end at the failing test | state 257 | |
| Dec 18 | C | s2's reach fit stopped at two points (p1 within 0.38 of MLB on every type, seeds 1–3) | a third point | state 257 | |
| Dec 18 | S | s2 re-run stopped on HR seed 3 (1.223); ship nothing puts `tune.js` back at `8a4bfa0`, the re-run point kept as `r23s2/tweaks/rerun.js` | keep the fielding settings alone | state 257 Re-run | |
| Dec 18 | C | s2 re-run reads `group.PU`, `group.softGB`, `group.hardGB` as their rolls' own, like the classes | count them as unnamed (a second stop) | state 257 Re-run | |
| Dec 18 | C | s2's pop-ups-by-type "before" is a fresh engine cache with `r23s2/tweaks/base.js` (3 seasons, seed 1) | none on file | state 257 Re-run | |
