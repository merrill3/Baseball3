# Part 2: Ratings & Core Mechanics Spec

*Status: **ALL SECTIONS LOCKED — FINALIZED FOR OPUS** (Section 1 = Category 2; Sections 2–3 = Category 3).*

---

## 1. Pitcher Ratings, Tendencies & Locating Layer (Locked — Category 2)

### Retiring `Deception`
> **Dec 28, 2026 (owner's choice):** a new hidden trait named Deception comes in with a different, measured job (where hitters meet a pitcher's pitches at the same stuff); if ratings are shown again it is among them. DESIGN.md section 10.2. What follows is the retirement of the old rating and stands.

* Remove `Deception` as a major standalone rating (currently driving `pit.deception` unread share and `pit.soft` mishit exit-speed loss).
* Redistribute its whiff and timing responsibilities across **`Velocity`** and **`Movement`** (neither rating owns 100% of whiffs or timing), while moving a much-reduced general deception element into **`Craftiness`**.

### `Velocity` + `Extension` Add-On
* **`Velocity`:** Carry stronger real-world weight—baseline velocity should be a requirement for most good pitchers (excluding craft/command veterans).
* **`Extension`:** Attached to `Velocity` as an **add-on** (not a standalone sub-rating) that **does count toward `OVR`**.
* **Single Physical Hook (`flightMs`) & 4 Natural Ripples:** Under "clean inputs, web outcomes," `Velocity` + `Extension` owns one physical variable—**effective pitch speed / flight time to the plate (`flightMs`)**—which naturally ripples into four outcomes without duplicate hooks:
  1. **Shorter swing/take decision window:** Less reaction time noisily pressures plate discipline and rushes swings (extending `CPU.swing.rush`).
  2. **Tighter barrel-timing window:** Compresses millisecond timing margins (`cpuTiming` / `timingTop`), driving late swings, whiffs, and weak opposite-field contact.
  3. **Automatic speed separation & perceived break:** Raises velocity differentials against breaking/offspeed pitches (generalizing `chGap`) and reduces time to adjust to late movement.
  4. **Built-in risk on mistakes:** Feeds directly into the Statcast collision formula ($1.23 \times \text{batSpeed} + 0.23 \times \text{pitchSpeed}$), so flat high-velo meatballs get hit harder—keeping `Command` and `Movement` essential.

### `Movement` (Park the Name "Bite")
* **Composite parent rating** (derived display rollup) built from **three sub-ratings** tied to spin rate and spin efficiency layers, covering all seven standard engine pitch types (`FF, SI, FC, SL, CU, CH, FS`):
  1. **`Ride`:** Backspin vertical carry (four-seamers).
  2. **`Break`:** Glove-side and topspin Magnus break (curveballs, sweepers, cutters, slurvy sliders).
  3. **`Gyro` (or `Drop / Gyro`):** Spin-killing gyro and Seam-Shifted Wake (SSW) late drop/run (bullet sliders, sinkers, changeups, splitters). Kept unified rather than split into 4 sub-ratings.
* **Multi-movement pitches:** A single pitch can carry multiple movement components via its 3D spin vector (transverse Magnus spin + gyro spin + seam-shifted wake).
* **Knuckleball (`KN`):** Treated as a **rare 8th pitch type / special archetype** in `B3.data` (currently 7 types) with custom chaotic flight physics rather than a Savant percentile ladder or a universal 4th `Movement` sub-rating.

### `Arm Slot` (Value-Loaded Tendency — Role-Aware in `OVR`)
* Modeled as a **tendency** (e.g., over-the-top / three-quarters / low-3/4 / sidearm / submarine), **priced by role (`SP` vs. `RP`) in `B3.overall`** so extreme low slots accurately reflect their higher value for 1-inning relievers than for 3-TTO starters.
* **Explicitly NOT value-neutral:** Rarer arm slots are harder for hitters to recognize and adapt to, and drive release-height/approach-angle effects (VAA/HAA).
* **Three Compensating Trade-Offs (Prevents "Rare = Always Better"):**
  1. **Platoon polarization:** Extreme low/sidearm slots dominate same-handed hitters, *but* pay a steeper opposite-handed platoon penalty.
  2. **Physical ceilings (in `js/core/players.js`):** Extreme low/submarine angles naturally cap peak `Velocity` and vertical `Ride` / 12–6 `Break` (trading them for horizontal sweep and flat approach angles); extreme over-the-top slots unlock vertical `Ride` and steep curves while sacrificing horizontal sweep and running steeper VAA.
  3. **Within-game novelty decay (locked into Phase 2):** Visual rarity helps most on the **first look** while eroding faster on the 2nd/3rd time through the order via `PITCH.familiar`—ensuring `Arm Slot` stays balanced in Phase 2 even if in-season scouting adaptation is trimmed in Phase 3.
* **Data Anchor:** Baseball Savant's **Pitcher Arm Angle** (`arm_angle`, available on both the Arm Angle and Custom Leaderboards; runs negative for submariners down to ~$-60^\circ$, $\sim 0^\circ$ for sidearm, and up to $\sim 55^\circ\text{–}60^\circ+$ for over-the-top).

### Derived `Arsenal` (Fastball / Breaking / Offspeed) & `Mastery`
* Reduce artificial independence across pitch types (replacing `GEN.veloGrades = -0.15`).
* **Strict Formula Chain (No Double-Counting):**
  1. `Effective Velo` (`Velocity` + `Extension`) + `Movement` sub-ratings (`Ride / Break / Gyro`) + per-pitch **`Mastery`** (independent residual representing seam-shifted wake and learned grip polish) → **physical pitch traits** (perceived mph, flight ms, vertical/horizontal break, spin efficiency).
  2. Weighting shifts by pitch class: `Velocity` drives fastballs more heavily; `Movement` matters more for breaking and offspeed pitches.
  3. Those physical traits generate **derived `Arsenal` grades** for display only.
  4. `B3.overall` prices the physical inputs (including `Extension` and `Mastery`) **once**, never adding derived `Arsenal` on top.
  5. **Legacy Hooks Audit:** Audit all 5 existing pairs in `B3.tune.RATE.synergy` (`velocity+putAway`, `velocity+command`, `recognition+discipline`, etc.), `RATE.top.cap` with the 3 stored `Movement` sub-ratings + `Mastery`, and whether legacy per-pitch `shape` (`-1` to `1`) is retired or repurposed as each pitch's movement-mix weight.

### `Command` & Attack-Zone Mechanics
* Track pitches across Savant's four attack zones (**heart / shadow / chase / waste**) and benchmark opposing batting stats per zone via Statcast / FanGraphs / Baseball-Reference:
  * **Heart:** Fastball meatballs and hanging breaking balls carry high risk of hard contact and home runs, *except* for unexpected high velocity.
  * **Shadow / Chase:** Positive command value where pitchers generally aim; chase pitches generate higher whiff rates than shadow pitches while drawing slightly fewer swings.
  * **Waste:** Normally ignored and reserved for low-command misses, with three exceptions:
    1. Batters with very poor `Vision / Discipline`.
    2. Pitchers with high `Command` / `Craftiness` setting up pitch tunneling in the waste zone.
    3. Well-set-up pitches combining elite `Ride` / `Break` and high `Velocity`.
* **Continuous Spatial Dispersion (Anti-`실투`):**
  * Pitch landing area is dense at the aim point and sparse further away, with dense-area size proportional to $1/\text{Command}$.
  * Scatter hierarchy by pitch category (**`brk > off > fb`**) to be verified empirically against Statcast attack-zone rates in Phase 1.
  * Avoid binary mistake-pitch (`실투`) triggers by letting the sparse tail naturally extend into the heart zone, paired with **shape consistency** (organic flat spin) for hanging breaking balls.
  * **Manual Play Rule:** The command scatter area must **not** be shown in manual mode.

### Adaptive Pitch-Calling & Locating Layer (Retiring `Aim`)
* **Retire `Aim`** (`Nibbler / Balanced / Attacker`) as a rigid standalone tendency.
* Replace it with an **adaptive pitch-calling & locating layer** where pitchers generally target shadow/chase and dynamically adjust across three inputs:
  1. **Situational Adjustment:** Count leverage, batter profile (chaser vs. patient), runners on base, and live command feel (aiming safer into the zone if walks are piling up).
  2. **Arsenal & Command Geometry:** Optimal target zones follow pitch physics (e.g., high-`Ride` fastballs upper shadow, `Gyro` pitches lower shadow/chase), while lower `Command` pulls targets slightly safer toward the heart to prevent nonstop walks (expanding `CPU.pitch.commandAim`).
  3. **`Craftiness` Sequencing:** Multi-pitch intent—eye-level changes, velocity differentials, tunneling chains, and purposeful waste-zone setup pitches—while low-`Craftiness` pitchers fall into predictable patterns.
* *(Phase 1 check for Opus: verify whether this adaptive layer naturally reproduces MLB's pitcher-to-pitcher zone% spread without needing `Aim` back.)*

### `Craftiness` (Strictly Pitchability & Reduced General Deception)
* **Scope:** All clutch / RISP / runners-on / postseason / mentality items are **deleted** from `Craftiness` (parked under `Mentality`).
* Covers a pitcher's much-reduced general deception (independent of raw velocity/stuff) plus mind games to gain count leverage:
  * **Pitch order:** Velocity differentials and count battles.
  * **Pitch tunneling:** Movement, velocity differentials, and setup pitches.
* **Gating / Floor Rules:**
  * High `Craftiness` still struggles if paired with bad `Command` and bad stuff.
  * Good stuff with low `Craftiness` and poor catcher guidance also struggles.
* **Catcher Synergy (Asymmetric Floor / Stabilizer) & Exceptions:**
  * Catchers receive a counterpart `Craftiness` rating modeled as an **asymmetric floor/stabilizer**: a high-`Craftiness` catcher lifts a raw, low-`Craftiness` pitcher partway toward league average rather than stacking unbounded bonuses on top of `Framing` or already-crafty veterans.
  * Give catcher `Craftiness` a small positional run-value estimate in `B3.overall` (just like `Framing` counts only for `'C'`) so CPU teams properly value veteran game-calling catchers.
  * A small exception pool of young/inexperienced pitchers and catchers can still excel at mind games.

### `Stamina`
* Keep `Baseball3`'s existing **smooth, continuous quadratic fade** (`B3.pitch.fade`, gradually eroding velocity, command, and pitch quality from pitch one onward—no binary "fresh vs. tired" switch).
* Stamina gauge stays hidden (no visible percentage gauge). *(Additional UX/dialogue ideas parked in Part 4.)*

---

## 2. Batter Ratings & Tendencies (Locked — Category 3)

*(Data note: Baseball Savant's Bat Tracking leaderboard directly publishes **Swing Path Tilt**, **Attack Angle**, **Ideal Attack Angle %**, **Attack Direction**, **Squared-Up / Contact**, and **Swing Timing + Miss Distance**, mapping cleanly onto the split below.)*

### `Bat Control` (Derived Spatial Barrel-Control Rollup)
* Strictly a **derived display rollup** (never read directly by physics or double-counted in `OVR`), composed of two stored sub-ratings:
  * **`Contact`:** Spatial barrel accuracy (`contactSd` / miss distance) to put bat on ball and prevent whiffs.
  * **`Launch`:** Controls the **vertical impact plane**—ideal attack-angle consistency (`launchK`, `launchSd`), **execution precision** when following user-issued launch-angle orders (e.g., fly ball / grounder), and **gradual multi-season adaptability** (high-`Launch` players can shift their baseline `Swing Path` tendency over time in M6+).
    * *Horizontal spray moved out:* `sprayNoise` moves out of `Launch` and into `Timing` so `Launch` owns the vertical plane and `Timing` owns the horizontal axis.

### `Timing` (Adaptive Temporal Control)
* Owns the **temporal ("when") axis**: millisecond precision (`timingSd`), velocity ceiling (`timingTop`), horizontal spray timing (`sprayNoise`), and **adaptive intentional timing shifts** (e.g., sitting intentionally early to pull/lift or letting the ball travel deep to spray opposite-field / hit behind a runner / protect with two strikes).
* **Guardrail against BABIP magic:** Do not let `Timing` become automatic "hit it where they ain't" BABIP cheese that undercuts fielding `Range`. High `Timing` simply executes a chosen early/late target with tighter variance and less exit-velocity loss.

### `Vision / Recognition` vs. `Discipline` (Strictly Separate — Information vs. Decision)
* **Do NOT merge these ratings**—they represent distinct MLB skills (preserving free-swinging contact hitters vs. Three-True-Outcomes walkers):
  * **`Vision / Recognition` (Information):** Identifying pitch type, release look, and trajectory. Directly counters `Movement` (`Ride / Break / Gyro`), `Arm Slot` rarity, and `Craftiness` (tunneling + residual delivery deception).
  * **`Discipline` (Decision):** Judging the strike zone and choosing whether to swing given the count. Directly counters `Command` (shadow/chase/waste placement), `Craftiness` (pitch order & count battles), and `Velocity` (decision-window rush).
  * **`layOff` adjustment:** Move `layOff` (laying off recognized off-speed pitches off the plate) into the **`Discipline` × `Recognition` interaction** rather than keeping it as a free solo bonus on `Recognition`.

> ### 🚨 LOUD FLAG FOR OPUS #1: `Squared-Up %` (`bat.square`) Audit
> * **Current state in `Baseball3`:** `bat.square` sits on `Timing` and scales exit-velocity loss on mishits (previously mirrored by `Deception`'s `pit.soft`, which is now being retired).
> * **Target design:** Rather than keeping a separate magic `square` multiplier strapped to `Timing`, **`Squared-Up %` should emerge directly from the two-error swing geometry**—spatial barrel accuracy (`Contact` + `Launch` plane alignment) combined with temporal precision (`Timing`), opposed by pitcher `Movement` and `Craftiness`.
> * **Mandatory Phase 1 Action:** Opus **must** audit 2024–2026 Statcast bat-tracking data (`squared_up_per_bat_contact` vs. `miss_distance` and swing timing) to determine whether Squared-Up % is fully explained by spatial + temporal contact accuracy, or if a repeatable residual skill remains—and if so, whether that residual belongs to `Contact` or `Timing`.

> ### 🚨 LOUD FLAG FOR OPUS #2: `Raw Power` Anti-Prompt / Restraint (What NOT to Do)
> * Keep `Raw Power` strictly as physical **Bat Speed** (and its built-in accuracy/whiff trade-off when swinging harder).
> * **DO NOT** add a `Swing Length` sub-rating under `Raw Power`.
> * **DO NOT** let `Raw Power` directly modify launch angle, pull rate, HR/FB%, or squared-up conversion outside the Statcast collision formula ($1.23 \times \text{batSpeed} + 0.23 \times \text{pitchSpeed}$).
> * **DO NOT** allow `Raw Power` to receive synergy bonus points.
> * A high-`Raw Power` ground-ball hitter must produce scorching grounders rather than automatic home runs unless their `Swing Path` and `Launch` elevate the ball.

### Batter Tendencies (`Aggressiveness` & `Swing Path`) — Continuous Spectra & Evolution
* **Retain both tendencies** (unlike pitcher `Aim`, both represent persistent, distinct MLB hitter identities).
* **Upgrade from 3 buckets to continuous internal spectra:** Store both `Aggressiveness` and `Swing Path` as continuous internal values (e.g., `-1.0` to `+1.0` in `0.1` increments, or calibrated directly to early-count swing rates and Statcast Attack Angle degrees).
* **UI Display (5 Readable Tier Labels):** Keep mobile screens scannable by displaying 5 readable tiers (e.g., *Very Patient / Patient / Balanced / Aggressive / Free Swinger* and *Extreme Grounder / Ground-ball / Level / Fly-ball / Uppercut*) or a compact spectrum bar, while the engine reads the continuous value.
* **Gradual `Swing Path` Evolution (via `Launch` — deployed in M6+):** High-`Launch` players can gradually adjust their baseline `Swing Path` over time (e.g., `+0.15` per offseason) with two guardrails:
  1. **Real trade-offs:** Shifting steeper (`Lift`) carries a real whiff/pop-up tax; flattening (`Ground-ball / Level`) trades HR ceiling for contact/BABIP.
  2. **Pacing:** Baseline `Swing Path` shifts are slow offseason/multi-month development, distinct from temporary in-game launch-angle orders.
* **Phase 1 Check:** Re-verify `GEN.aggLean` (low `Discipline` leaning `Aggressive`) against 2025 MLB data.

---

## 3. Complete Pitcher ↔ Batter Mirroring Matrix (Locked — Category 3)

Hand this complete hypothesis matrix to Opus for Phase 1 validation against 2025 MLB data:

| Pitcher Pillar | Strong (Primary) Batter Counter | Moderate (Secondary) Batter Counter |
| :--- | :--- | :--- |
| **`Velocity` + `Extension`** | **`Timing`** (reaction & barrel window) | **`Discipline`** (decision rush), **`Contact`** (whiff pressure) |
| **`Movement` (`Ride / Break / Gyro`)** | **`Contact`** (tracking ball to barrel) & **`Vision / Recognition`** (spin/break read) | **`Launch`** (matching attack angle to pitch plane) |
| **`Arm Slot`** (rarity & approach angle) | **`Vision / Recognition`** (release-point pickup) | **`Timing`** (perceived angle/flight adjustment) |
| **`Command`** (attack-zone placement) | **`Discipline`** (zone-edge judgment) | **`Contact`** & **`Launch`** (punishing heart mistakes vs. shadow contact) |
| **`Craftiness` — Pitch Order** | **`Discipline`** | **`Timing`** |
| **`Craftiness` — Pitch Tunneling** | **`Vision / Recognition`**, **`Bat Control`** (`Contact` + `Launch`) | **`Discipline`**, **`Timing`** |