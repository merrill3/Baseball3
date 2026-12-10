# Part 4: Opus Brief, Workflow & Parked Backlog

*Status: **ALL SECTIONS LOCKED — FINALIZED FOR OPUS.** See `opus_prompt.md` for the ready-to-paste prompt.*

---

## 1. Opus vs. Neon Workflow & Data Strategy (Locked — Category 7)

### Role Split
* **Opus (Architect & Statistical Lead):** Owns the long-term roadmap, rating/physics architecture, statistical design, and code/calibration review.
* **Neon (Execution & High-Token Compute):** Runs **small, bounded, verifiable task packets** anchored to repo docs—e.g., *Packet A:* extend one data script and verify schema; *Packet B:* run sweeps and emit compact JSON + Markdown summary; *never* touch `js/core/` during Phase 1; verify with `node tools/test.js`.
* **De-Biased Prompting Rule:** Present our rating/mechanic sketches to Opus as open problem spaces and candidate hypotheses so Opus can push back on anything that conflicts with sabermetric evidence, overcomplicates the sim, or clashes with `Baseball3`'s architecture.

### Data Strategy & Pipeline Rules
* **Savant-First:** Default to **Baseball Savant CSVs** (leaderboards, grouped searches, pitch-level days, Bat Tracking [Swing Path Tilt, Attack Angle, Ideal Attack Angle %, Attack Direction, Squared-Up/Contact, Swing Timing + Miss Distance], and Arm Angle [`arm_angle`, running ~$-60^\circ$ to $60^\circ+$]) since `tools/realdata.js` already fetches them cleanly. Use Baseball-Reference (with rate-limit delays) or FanGraphs only where Savant has a real gap.
* **Reuse Existing Tools:** Audit and extend `tools/realdata.js` (`--build`, `--batted`, `--attack`, `--pitching`, `--worth`, `--hbp`) and `tools/realskills.js` before writing new scripts. Keep raw downloads outside the repo and commit only nameless summary numbers in `tools/lib/`.
* **Multi-Year vs. Single-Season Split:**
  * Use **2024–2026** (or **2024–2025**) pooled data for **year-to-year repeatabilities ($r$)** and multi-year skill ladders.
  * Use **2025** as the clean single-season base for pitch-level, attack-zone, and 7-horizon variance/autocorrelation sweeps.

---

## 2. Phase 1: Empirical Data & Diagnostics Audit (The 5 Questions for Opus)

Before changing any `js/core/` code, Opus should design a Phase 1 empirical audit answering:
1. **Relations ($r$) & Metrics:** Which correlations ($r$), regressions, year-to-year repeatabilities (2024–2026), and variance decompositions (2025) should we compute—and what is already covered by `tools/realdata.js` and `tools/realskills.js`?
   * *Mandatory Empirical Checks Locked from Categories 2–5:*
     * 🚨 **PRIORITY — `Squared-Up %` Audit:** Audit 2024–2026 Statcast bat-tracking (`squared_up_per_bat_contact`, `miss_distance`, swing timing) to verify whether Squared-Up % emerges cleanly from spatial (`Contact`/`Launch`) + temporal (`Timing`) accuracy or requires a residual skill.
     * 🚨 **PRIORITY — `Raw Power` Trade-Off Audit:** Calibrate the `Raw Power` (Bat Speed) × `Contact` × `Timing` trade-off against 2024–2026 bat-tracking data while strictly honoring the `Raw Power` anti-prompt restraint in Part 2.
     * **Legacy Hooks Audit:** Audit all 5 existing `B3.tune.RATE.synergy` pairs (`velocity+putAway`, `velocity+command`, `recognition+discipline`, etc.), `RATE.top.cap` with 3 stored `Movement` sub-ratings + `Mastery`, and legacy per-pitch `shape` (`-1` to `1`).
     * **Arm Slot Audit:** Benchmark `Arm Slot` rarity, platoon splits, and velocity/movement ceilings using Baseball Savant's `arm_angle` (~$-60^\circ$ to $60^\circ+$).
     * **Command Scatter Audit:** Verify pitch-category spatial scatter (`brk > off > fb`) against Statcast attack-zone rates (`heart / shadow / chase / waste`).
     * **Adaptive Locating Audit:** Test whether the adaptive locating layer naturally reproduces MLB's pitcher-to-pitcher zone% spread without needing a standalone `Aim` tendency.
     * **Aggressiveness Lean & Continuous Spectra Audit:** Re-check `GEN.aggLean` and continuous distributions for `Aggressiveness` and `Swing Path`.
     * **Mirroring Matrix Validation:** Validate the 6-row Pitcher ↔ Batter Mirroring Matrix in Part 2.
     * **3-Gate & Pitch-Quality Diagnostics Audit:** Benchmark offline `Stuff+ / Location+ / Pitching+` orthogonality ($r \approx 0.12\text{–}0.14$) and year-to-year repeatability, plus evaluate the 4 missing real-world factors (swing-plane matchup, physical platoon geometry, elevation effect on Magnus break, stretch/baserunner pitch-calling).
     * **7-Horizon Autocorrelation & Novelty-Decay Gate:** Measure variance and autocorrelation across all 7 timescales (`pitch → season`) to verify (a) whether `inning` / `2–3 innings` show unexplained clustering, (b) whether `Form` is distinct from `Condition`, and (c) whether in-season `Opposition Adaptation` shows meaningful novelty decay beyond fatigue and regression to the mean.
2. **Data Sources:** Cleanest Savant-first combination (plus B-Ref / FanGraphs only where needed).
3. **Time Horizons:** Which lengths yield distinct, actionable calibration constraints vs. redundant noise.
4. **Pipeline Efficiency:** Removing redundancies in favor of **mass-applicable CLI commands** for cheap, repeatable Neon sweeps.
5. **Output Format:** Compact JSON + concise Markdown summary format optimized for rating definition and layered calibration.

---

## 3. Clean 3-Phase Roadmap (Locked — Category 7)

1. **Phase 1 — Empirical Data Audit & Spec Lock (No `js/core/` edits):** Neon runs bounded Savant audit packets (2024–2026 repeatabilities + 2025 pitch-level/7-horizon sweeps) and emits compact JSON + Markdown briefs. Opus finalizes the exact rating math and signs off.
2. **Phase 2 — Core Ratings, 3-Gate Pitch Engine & Layered Calibration:** Clean pre-M4 schema reset; build `Velocity`+`Extension`, `Movement` (`Ride / Break / Gyro` + rare `KN` 8th pitch type), `Arm Slot` (role-aware in `OVR`, within-game novelty decay via `PITCH.familiar`), derived `Arsenal`+`Mastery`, adaptive locating + `Craftiness` (with asymmetric catcher floor + small catcher `OVR` value), updated batter ratings (`Bat Control`, adaptive `Timing`, continuous tendencies), age-shaped player generation (`js/core/players.js`), and layered calibration (Layer 1 → Layer 2 → Layer 3).
3. **Phase 3 — Lightweight Stateful Layers (Evidence-Gated):** Hidden zero-mean `Condition` toggle (plus separate `Form` and bounded `Opposition Adaptation` *only* if Phase 1 proves clean effect sizes). Full multi-season aging progression and `Launch`-driven `Swing Path` evolution deploy in **M6**.

---

## 4. Parked Backlog (Locked — Category 6: Explicitly Deferred)

* **Extensibility Note:** Keep `B3.game`'s decision loop (`change`, `steal`, `pitch`, `swing`, `tagup`) extensible so optional mound-visit or between-inning check-in hooks can be added cleanly in M4+.
* **M4 / M5 Horizon:**
  * **`Mentality` / Clutch:** Explicitly parked and completely separated from `Craftiness`. When implemented later, overrides any anti-clutch note and covers composure with runners on base, RISP, and postseason / high-stakes spots—enabling meaningful bullpen role choices (closer vs. fireman) beyond sorting by `OVR`.
  * **Hidden Stamina / `멘탈` (Mental) Gauge UX:** Stamina gauge remains hidden in both manual and auto modes, optionally combined with a `멘탈` (mental) gauge, plus pitchers telling the manager how tired they feel between innings.
  * **Basic Mound Visits:** Catcher and manager mound visits with MLB-style visit limits.
* **M6 / M7+ Horizon:**
  * **Personality-Driven Shake-Offs:** Veteran or star pitchers shaking off mound visits based on personality and relationship with management (belongs once clubhouse/front-office systems exist).
  * **Additional Sub-Ratings:** Expanding the parent/sub-rating pattern beyond `Movement` and `Bat Control`.