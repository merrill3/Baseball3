# Ratings overhaul, Phase 2: R2.1 (the pitcher's physical layer), plan and packets

*Written by the architect session of Dec 12, 2026 (branch `claude/optimistic-rubin-5osy34`, after R2.0), from `spec.md` section 3, `phase1-plan.md` section 3 and the Phase 1 briefs (P2, P3, P6, X3). Every choice here is Claude's default unless marked otherwise. Nothing here is built yet.*

## 1. Plan check against the code (after R2.0, docs version 241)

| # | Finding | What R2.1 does about it |
|---|---|---|
| 1 | **Movement isn't physics today.** A pitch's movement is its type's base inches × one multiplier, `grade` (Mastery's hook; `pitch.js` `throwPitch`). The multiplier, not the inches, drives seven hooks: the read (`readChance`, `PITCH.gradeHide`), the fool (`fool`, `gradeSurprise`), the bite (`expect`), the pitch's life (`TYPE.gradeSd`), where a CPU hitter thinks it goes (`look`), the chase (`chaseGrade`) and the pitch mix (`manager.js` `usePull`). The type's base movement only sets the unread surprise. | R2.1c's core job: movement in inches comes from Spin, Mastery, Arm Slot and speed, and the seven hooks read **movement against the type's norm** (inches) instead of `grade`. A bridge keeps the average pitch exactly where grade 1 was, so the league's runs hold while the spread changes. `grade` is retired. |
| 2 | **No release point.** `flightMs` uses one release distance for everyone (`PITCH.releaseFt` 54.5 ft) and one speed share; there is no release height or side, no extension, no approach angle. | R2.1b: per-pitcher release distance from Extension (P6: perceived speed +1.68 mph per foot), release height and side from Arm Slot (P3's ladders); R2.1d: approach angles from the release point, the plate location, gravity and the movement. |
| 3 | **Velocity is too strong across pitchers** (G-VELO-engine fails: the engine's whiff slope 1.07 per mph against MLB's 0.86, strikeouts 1.6×). Pitch speed varies pitch to pitch (`speedSd` 0.7) but not day to day (engine 0.17 mph SD against MLB's 0.68, P6). | R2.1b: Velocity's ripples re-sized to MLB's slopes; a per-game speed draw (0.68 mph SD), which is also spec section 7's cosmetic speed state. G-SEP's fastball-speed lift on secondaries (+1.73 whiff points per mph) as a physical term. |
| 4 | **The engine cache has no spin, break, extension or arm angle** (A5), so no Layer 1 ladder can be checked on the engine yet. | R2.1a first: the ladder tool, so every later packet fits against it. |
| 5 | Backlog item 6's option 2 (owner's choice, Dec 7) said rpm and spin efficiency are each pitch's stored traits. Spec 6.6 (owner's choice, Dec 11) superseded it: **Spin is pitcher-level and Mastery per pitch**; rpm, efficiency and the break are derived from them. | Built per 6.6; item 6 marked done by R2.1 at the review. |
| 6 | The platoon split is flat constants today (`PLATOON.recognition`, `contactSd`). The spec puts the split in the break side and the slot (G-PLAT). | **Moved to R2.3** (it acts through the read, which R2.3 rebuilds against Vision); R2.1 only makes the break side real. Claude's default. |
| 7 | Save size: per-pitch movement can be derived at load from the stored ratings. | Derived, never saved (the save keeps only the ratings R2.0 stored). |
| 8 | The Stuff grade on the pitch card (owner's OK, Dec 12) needs the engine's measured run value per pitch, which settles only after R2.3. | Its fit and display go to **R2.4** with the overall re-pricing; R2.1's pitch card shows speed, spin and break in inches. |

## 2. The packets

All run as **Claude Code sessions** from `claude/optimistic-rubin-5osy34`, each on its own branch; the architect reviews and merges each. Order: **a → b → c → (d ∥ e) → f → g** (f and g added Dec 12, owner's choice).

| Packet | Model, effort | Depends on | What |
|---|---|---|---|
| **R2.1a The pitch ladders** | Sonnet, medium | — | the measuring tool |
| **R2.1b Release and velocity** | **Opus, high** | a | Extension, Arm Slot's release point, velocity re-sized, day-to-day speed |
| **R2.1c Movement from spin** | **Opus, high** | b | Spin + Mastery + slot → movement; the seven hooks re-plumbed; `grade` retired |
| **R2.1d Approach angles and ride** | **Opus, high** | c | VAA / HAA, the ride and approach-angle terms, `shape` re-sized |
| **R2.1e The pitch card and the Library** | Sonnet, medium | c | what the player sees |

Every packet ends green on `node tools/test.js`, `node tools/gametest.js 1000 7`, `node tools/e2e/boot-check.js`, `node tools/seasontest.js` (under 90 s, owner's choice, Dec 12), a season's save near 3 MB, and **the league's runs 4.3–4.6 a team-game** over three seeded seasons (R2.0b's measure). It reports `tools/pitchladder.js` before and after.

### R2.1a The pitch ladders (`tools/pitchladder.js`)
- Plays N seeded games and records every pitch's physics: type, release speed, perceived speed, flight time, rpm, spin efficiency, induced vertical and horizontal break (inches), release height, side and extension, VAA and HAA (columns that don't exist yet print "not built"), with the outcome (swing, whiff, contact, exit speed, launch angle).
- Prints each Layer 1 ladder beside its MLB target from `tools/lib/audit/ledger.json` (percentiles by type; the per-mph whiff slope, across pitchers; G-SEP's lift; ride against arm angle; Coors' break ratio), each with its n, and a pass or miss at the ledger's interval. `--json` writes the table for the briefs.
- Reads only; no engine change.

### R2.1b Release and velocity
- **Extension** (stored by R2.0b): the release distance is 60.5 ft minus extension, so `flightMs` and the perceived speed are per pitcher (P6: +1.68 mph perceived per foot). Generation draws it from P6's MLB spread (placeholder joint until R2.4).
- **Arm Slot** (stored, a tendency): the arm angle (P3's distribution, 2025: mean, SD and percentiles) → release height and side (a simple geometry: shoulder height and arm length, Claude's default, checked against MLB's release-height percentiles). Low numbers sidearm (R2.0d's text; confirmed here).
- **Velocity re-sized:** its ripples (decision window, timing window, collision) refit so the engine's across-pitcher whiff slope is about MLB's 0.86 per mph and the strikeout slope in MLB's interval; G-SEP's lift on secondaries (+1.73 whiff points per mph of that game's fastball) as a physical term (the speed gap the hitter is set for), not a pair.
- **Day to day:** each pitcher's speed today drawn once a game (0.68 mph SD, P6); hitters' bat speed stays as is (spec section 7's hitter side waits).
- **Ladders:** velocity, extension, perceived speed, release height, whiff per mph.

### R2.1c Movement from spin
- **The physics:** each pitch's rpm from the pitcher's Spin, the type's norm and the speed (rpm rises with speed); spin efficiency by type; the spin axis from the arm slot (higher slot, more ride; lower, more sweep and run: P3's r 0.72); induced vertical and horizontal break from the active spin over the speed (a Magnus-style formula, Claude's default, fitted to P2's type ladders). **Mastery** adds the pitch's own residual shape and polish (P2: 1.6–3.6 in of break SD by type). Air density by park multiplies the break (G-AIR: Coors 0.80). The fade lowers spin a little.
- **The seven hooks** (section 1, item 1) read movement against the type's norm in inches; the bridge: a pitch at its type's norm plays exactly as grade 1 did (a test, like R2.0a's proof). Then refit only where the ladders miss.
- **Retire `grade`:** `pit.grades`, `RATE.mastery` as a multiplier, `TYPE.gradeStep`, `gradeSd`; the contract (`ratings.test.js`) flips Spin and Mastery to live, Mastery's hooks now the residual break.
- **Ladders:** rpm and break by type (percentiles), ride against slot, the Coors ratio.
- **The same-pitcher velocity slopes** (owner's choice, Dec 12, from R2.1b's review): with the across-pitcher slopes in MLB's intervals after R2.1b, `tools/velo.js`'s within-pitcher slopes fell to about K +1.4 and whiff +1.2 per mph, under MLB's year-to-year +1.69 / +1.65. R2.1c brings them into range without pushing the across-pitcher slopes back out (likely through the movement and speed-gap terms a faster arm adds within a pitcher).

### R2.1d Approach angles and ride
- **From R2.1c's review (first job):** the seven hooks read `q`, the rating's movement against the type's norm, so the break as thrown (the park's thin air, each pitcher's own residual shape from Mastery, the release) changes the inches shown but not outcomes. Point the hooks at the thrown pitch's break against its type's norm (same bridge: a pitch thrown at the norm plays as before), so G-AIR and Mastery's shape act on results. Check the parks: Coors' run factor already holds part of this (`tools/parks.js`); re-measure it and keep each park's runs inside its target, refitting the park's carry, not the break, if Coors runs too high. Also: Spin moves nothing for cutters and splitters (R2.1c's default); say whether the data support that, else note it for R2.4.
- VAA and HAA computed per pitch from the release point, the plate location, gravity and the break.
- The terms (additive only: X3, no VAA × attack-angle interaction): a flatter fastball draws more whiffs up in the zone and more pop-ups; sized to MLB's fastball whiff and pop-up ladders by VAA (X3, B1).
- **Shape** (owner's choice: kept, hidden): re-sized as the ground-ball tilt left after break and VAA (G-SHAPE: true SD about 2.8 GB points), so it doesn't count the sink twice.
- **Ladders:** VAA by type and height, fastball whiff by VAA, pop-up rate.

### R2.1e The pitch card and the Library
- The player page's arsenal: each pitch's speed, rpm and break (Ride / Break / Gyro as the pitch's shape coordinates, derived), Mastery; the pitcher's Spin, Extension and Arm Slot (shown as the slot's name and angle). The Stuff grade waits for R2.4.
- **The movement chart** (owner's choice, Dec 12, after Baseball Savant's movement profile; our own design, not Savant's look): on the pitcher's page, each pitch's induced vertical and horizontal break, a dot per pitch type (or a small cloud from a season's sample) against a shaded mark for that type's league average, **circular** (owner's choice, Dec 12: rings at 6, 12, 18 and 24 in, crosshairs through the center, more rise up and more drop down), from the catcher's view, both hands drawn the same way Savant does (toward 1B / toward 3B labelled); the arm angle beside it. Readable at 390 px wide; in the player-page check at both sizes.
- Library pages: Spin, Extension, Arm Slot and Mastery go from "inert" to what they do; Movement as the rollup.
- The player-page check (R2.0d's) extended to the pitch card.

### R2.1f Pitch-to-pitch break scatter (Opus, high; after d; owner's choice, Dec 12)
- Today every throw of a pitcher's pitch type breaks exactly the same (only speed varies). In MLB the same pitch from the same pitcher varies about 1.5–2 in from throw to throw: the hung slider and the perfect one.
- Each throw draws its own break scatter (vertical and horizontal, per type), sized to MLB's within-pitcher, within-type spread from the Phase 1 Statcast cache (new ladder rows in `tools/pitchladder.js`, with n). Because R2.1d makes outcomes read the thrown break, a hanger plays as one: check that the run value of a pitch's worst-breaking tenth against its best is in MLB's direction and size (a target from the cache, or said so if it can't be measured).
- Mastery may tighten the scatter (a polished pitch repeats); only if the cache shows pitchers differ in it consistently (split halves), else one league scatter per type.
- **Each pitcher's own spin efficiency** (owner's choice, Dec 12; the Burnes and Devin Williams cases): today every pitch of a type has the type's efficiency, so Gyro is the same for every pitcher. Draw a per-pitcher, per-pitch efficiency from MLB's spread for that type in the Statcast cache (generated, derived from the player's id or stored only if it must be, keeping the save small); it changes that pitch's ride and break through the physics (a low-efficiency four-seamer plays flat; a gyro change-up loses lift and drops), and the card's Gyro shows the pitcher's own. Ladder rows: efficiency by type (percentiles) and its link to ride.
- `B3.pitchCard` gets a season's sample of thrown pitches per type for the chart (computed, not saved).
- Gates as every R2.1 packet; runs 4.3–4.6.

### R2.1g The movement chart's look (Sonnet, medium; after f; owner's choice, Dec 12: "make it look as good as Savant's", in Diamond Dash's own style, not a copy)
- **Clouds:** f's sample, one small dot per pitch (about 30–60 a type), translucent, in the type's color, no pitch-code labels on the chart.
- **Bigger:** the chart fills the card's width on a phone and about 480 px on a desktop.
- **Rings:** solid at 12 and 24 in, dashed at 6 and 18, inch labels with ″ along the horizontal axis on both sides and the vertical axis; no label overlapping another (today "24 in" hits "More rise" and a dot hides "12").
- **League areas:** a fine diagonal hatch in the type's color (an SVG pattern) instead of flat shading; no outline, no center point (owner's choice).
- **Direction line** across the top ("◄ Toward 3B · Toward 1B ►", catcher's view), More rise / More drop at the left edge.
- **The arm angle** as a small inset in the chart's lower corner, not a separate figure.
- **A legend under the chart replacing the wide table on a phone:** one column a pitch: its color pill, name, usage %, mph and the league average for its type; rpm, Ride, Break, Gyro and Mastery one tap deeper (the full table stays on a desktop).
- Diamond Dash's palette and type (the paper pages), light and dark. Player-page check at both sizes plus a screenshot each for the owner.

## 3. The architect's review after R2.1
The ladders' before-and-after table; runs 4.3–4.6; the contract matches; backlog item 6 closed; the owner pinged at the milestone before R2.2.
