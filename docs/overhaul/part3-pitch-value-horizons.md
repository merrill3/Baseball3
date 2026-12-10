# Part 3: Pitch-Value Pipeline & Multi-Horizon Dynamics

*Status: **ALL SECTIONS LOCKED** (Sections 1–3 = Category 4; Section 4 = Category 5).*

---

## 1. Single-Pitch Execution Architecture: The 3-Gate Sequential Funnel (Locked — Category 4)

### Diagnostic Lens vs. Engine Physics
* **Do NOT use a single scalar `"quality of pitch thrown"` inside `js/core/pitch.js`:** Collapsing a pitch into one number would erase the pitcher–batter mirroring web.
* **Offline Diagnostic Scorecard:** Compute `"quality of pitch thrown"` (`Stuff+ / Location+ / Pitching+`) strictly offline on simulated pitches to validate that the engine reproduces real MLB diagnostics (e.g., `Stuff+` and `Location+` remaining nearly orthogonal at $r \approx 0.12\text{–}0.14$, with `Stuff+` repeating much more strongly year-to-year than `Location+`).
* **Structured Physical Vector in the Engine:** `B3.pitch` passes a physical pitch vector (effective speed/flight time, break/spin efficiency, landing `(x, z)`, release slot/novelty, and prior-pitch tunnel context) through **3 sequential gates** so Opus/Neon only need to fit a handful of sensitivity slopes per gate (swept cleanly via `tools/lib/value.js` paired replays):
  1. **Gate 1 — Pitch Identification (`read`):** Movement profile (`Ride / Break / Gyro`), `Arm Slot` novelty, and prior-pitch tunnel context vs. batter **`Vision / Recognition`**. *(Target: `off.chase_minus_fb` and whiff gap by pitch type.)*
  2. **Gate 2 — Swing / Take Decision (`look`):** Perceived location `(x, z)` (shifted if Gate 1 misread), flight-time rush (`Velocity + Extension`), and upstream count vs. batter **`Discipline`** (+ continuous `Aggressiveness`). *(Target: zone swing%, chase%, BB% by attack zone and count via `tools/plate.js`.)*
  3. **Gate 3 — Bat-to-Ball Collision (`when` + `where`):**
     * *When axis:* Effective speed (`Velocity + Extension`) + speed differential vs. batter **`Timing`**.
     * *Where axis:* Movement break + actual `(x, z)` + approach angle vs. batter **`Contact`**, **`Launch`**, and continuous **`Swing Path`**.
     * *(Target: whiff%, foul%, exit velocity, launch angle, spray via `tools/batted.js`.)*
* **Count Placement (Confirmed):** Count is **never** a post-hoc modifier on pitch results; it operates upstream on pitch selection, target location, and batter swing decisions.

### De-Overlapping the 5 Variance Layers
To avoid over-inflating variance or making ERA spreads (`tools/eraspread.js`) undiagnosable, each variance source owns one non-overlapping job and timescale:
* **Pitch-to-pitch `random variation`:** Small physical execution noise around a pitcher's baseline—slight velocity jitter, `Command` spatial dispersion, and **shape consistency** (occasional low-spin/flat pitches that organically create hanging breaking balls).
* **Outcome `luck`:** Strictly **emergent** from existing contact, ball-flight, fielding, and umpire-edge mechanics—never add an artificial post-hoc luck roll.
* **Game-to-month `condition` (& `form / mechanism` if proven):** Slow-moving, zero-mean state modifier that shifts a pitcher's *mean* velocity, command spread, or shape consistency rather than adding raw pitch-to-pitch jitter.
* **`Stamina`:** Continuous quadratic fade (`B3.pitch.fade`) eroding mean velocity, command, and pitch quality over an outing.

### Sequencing, Tunneling & Repeating Elite Pitches (3-Layer Rule)
1. **No Fake "Repeat Penalty" on Raw Stuff:** Throwing the same pitch back-to-back does **not** trigger an automatic batter bonus. An elite gyro slider thrown twice keeps 100% of its raw physical bite—it simply earns **zero tunneling bonus**.
2. **Earned Tunneling & Setup Upside (Scaled by `Craftiness`):**
   * **Tunneling** rewards pairing two *different* pitches with tight pre-tunnel trajectory and wide late plate divergence (e.g., high-`Ride` four-seamer up → `Break`/`Gyro` slider diving into chase/waste).
   * **Setup** rewards purposeful contrast in eye level, speed, or zone edges across consecutive pitches.
   * Earned matches apply a `Craftiness`-scaled **Gate 1 read penalty** and **Gate 2 decision pressure** (unlocking the waste-zone chase exception for well-set-up, high-velo, high-ride/break pitches).
3. **Soft Predictability ("Sitting on a Pitch"):** Spamming the exact same pitch type and quadrant—or getting predictable in hitter's counts (`2-0`, `3-1`) or on the 2nd/3rd time through the order (`PITCH.familiar`)—grants a **modest Gate 1 read edge**. Elite stuff still wins on raw physics even when expected; average/weak stuff gets punished.

---

## 2. Non-Craftiness Factors & 4 Missing Real-World Factors (Locked — Category 4)

### Core Physical Factors
* **Release Geometry:** `Extension` (`flightMs`) and `Arm Slot` / release height (VAA/HAA, rarity, platoon polarization, physical ceilings, within-game novelty decay).
* **Pure Arsenal Physics:** Multi-pitch velocity differentials (extending `chGap`), movement-axis separation (contrast across break planes), and platoon/handedness geometry.
* **Location–Shape Synergy & Execution:** Zone-specific pitch value (e.g., high-`Ride` fastballs up vs. `Gyro` sinkers/splitters down), pitch-to-pitch **shape consistency**, and `Mastery` (seam-shifted wake + grip polish).

### 4 Missing Real-World Factors Flagged for Opus
Opus should design and evaluate these four additions (keeping lightweight implementations where Statcast effect sizes are small):
1. **Batter Matchup / Swing-Plane Interaction:** Pitch vertical/horizontal approach angles intersecting the hitter's continuous `Swing Path` (e.g., high-`Ride` fastballs beating steep uppercuts; low sinkers beating flat paths).
2. **Physical Platoon Geometry:** Replace static platoon constants (`PLATOON.recognition`) with emergent splits driven by physical break plane (glove-side sweepers vs. arm-side changeups) and `Arm Slot` visibility.
3. **Air Density on Pitch Movement (Optional Check):** Evaluate whether park elevation (`BALL.air`, e.g., New Mexico's 5,310 ft park) should also slightly dampen Magnus `Ride`/`Break` (the Coors Field breaking-ball effect) or stay batted-ball-only.
4. **Stretch Mechanics / Baserunner Presence (Lightweight Hook):** Even with `Mentality`/clutch parked, pitching from the stretch with runners on base slightly alters delivery mechanics/extension and shifts pitch-calling toward faster times to the plate (more fastballs) when a high-`Speed` threat is on first.

---

## 3. The 7 Time Horizons & Signal-to-Noise Gradient (Locked — Category 4)

### 7-Horizon Evidence Gate
Neon will measure real variance and autocorrelation across **all 7 timescales** from 2025 MLB data (**Pitch → PA → Inning → 2–3 Innings → Game → Month → Season**), governed by a strict evidence gate:
* **Pitch & PA:** Governed by core 3-gate physics, upstream count leverage, attack-zone command, and tunneling/setup.
* **Inning & 2–3 Innings:** Treated as **emergent validation checks** first. Do **not** build bespoke short-horizon streak mechanics unless 2025 MLB data proves real unexplained autocorrelation after controlling for fatigue (`B3.pitch.fade`), familiarity (`PITCH.familiar`), and opponent lineup strength.
* **Game & Month:** Governed by `Condition` (and `Form` / `Opposition Adaptation` only if Phase 1 proves clean effect sizes).
* **Season:** Governed by true ratings, durable count-generation skill, and workload/durability.

### Signal-to-Noise Gradient (`Luck` vs. `Condition`)
* **Pitch / PA / Game:** Outcome luck dominates observed results.
* **Month:** Outcome luck remains large, *compounded* by game-to-month `Condition` waves to produce authentic hot/cold stretches.
* **Season:** Underlying ratings and count-winning skill dominate, short-term `Condition` mostly averages out, and surviving outcome luck naturally generates MLB's true season-to-season ERA/AVG volatility (`tools/eraspread.js`).

---

## 4. Longitudinal, Stateful & Gameplay Depth Layers (Locked — Category 5)

### Hidden, Toggleable `Condition` (Merged with `Form` by Default)
* **Single unified state:** Merge `Condition` and `Form / Mechanism` into **one hidden, mean-reverting, zero-mean state** per player driven solely by `B3.rng` and controlled by the `Condition` toggle. Only split `Form` into a second wave if Phase 1's 2025 autocorrelation audit proves distinct multi-week mechanical drift independent of short-term noise.
* **Zero-mean guarantee:** Toggling `Condition` off removes streakiness without shifting league run scoring (`4.3–4.6` R/G) or breaking deterministic saves.
* **No new telemetry tables:** Keep the raw `Condition` value strictly hidden and do **not** add rolling 14-day telemetry snapshots to the save file (preserving the ~3.6 MB JSON footprint and M3's finished Library). Existing recent box scores serve as the only natural clues.

### In-Season `Opposition Adaptation` (Evidence-Gated for Phase 3)
* **Audit first, build only if proven:** Phase 1 will measure real MLB in-season novelty decay (`analysis by opposition`) after controlling for fatigue and regression to the mean.
* **Lightweight design if approved for Phase 3:** Track a **single bounded "League Exposure" scalar per pitcher** inside `S` (never pitcher-vs-team matrices), where narrow arsenals, rare `Arm Slot` profiles, and low `Craftiness` expose faster, while high `Craftiness` (and veteran catchers) counter-adapt.

### Differentiated Per-Rating Aging Curves (Two-Stage Rollout)
* Design one shared config of **per-rating aging curves** with meaningful **player-to-player aging variance** (e.g., deterministic per-player aging seed mirroring `B3.injury.prone(seed, id)`).
* `Craftiness` generally rises with age past physical peak—softening decline without completely negating deteriorating velocity, command, or movement (while keeping a small exception pool of young `Craftiness` outliers).
* **Stage 1 (Phase 2 — Player Generation Now):** Apply the shared curves inside `js/core/players.js` so generated veterans naturally exhibit realistic age profiles (e.g., lower `Velocity`, higher `Craftiness` / `Command`).
* **Stage 2 (M6 — Offseason Progression):** Plug the same curves into multi-season development, gradual `Launch`-driven `Swing Path` shifts, and any `B3.overall.potential` rewrite.

### M4 Manual vs. CPU Symmetry ("One Engine for Every Game")
* Separate **user intent** from **player execution** so simulated and playable M4 games run through identical physics:
  * **Manual pitching:** User selects pitch type, target location, and sequence; `Craftiness` governs how sharply the pitcher hides/tunnels that sequence, and `Command` governs the hidden scatter around the target.
  * **Manual batting:** `Arm Slot` rarity, `Movement` (`Ride / Break / Gyro`), and `Craftiness` tunneling translate directly into visual release/break cues in M4's behind-the-batter view rather than invisible stat taxes.