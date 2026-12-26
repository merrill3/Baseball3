# Part 1: Charter, Guardrails & Decision Ledger

*Status: **ALL CATEGORIES LOCKED (1–7) — FINALIZED FOR OPUS***

This document is the anti-drift anchor for the `Baseball3` (Diamond Dash) rating, sabermetric, and game-mechanics overhaul. Every future planning or coding session should read this file first so locked decisions stay locked and parked ideas do not creep back into active scope.

---

## 1. Core Architectural Philosophy (Locked — Category 1)

1. **Clean Inputs, Web Outcomes (No 1:1 Silos):**
   * Diagnostic sabermetrics (K%, BB%, Chase%, xwOBA, ERA, etc.) must emerge from two or more ratings interacting through the pitch, swing, and batted-ball physics—never from one rating directly controlling one stat.
   * At the *physics-input* layer, keep `Baseball3`'s existing contract (`ratings.test.js`): each rating moves only its own clean physical hooks, avoiding overlapping fudge factors.
2. **Six System Foundations to Establish:**
   * Clear goals, variables, and the value of each factor over each time period.
   * What each rating actually does.
   * Complex, multi-related graphs between diagnostics and ratings.
   * Synergies and relationships between ratings.
   * Subcomponents of each rating.
   * Mechanical mirroring between batting and pitching ratings.
3. **Sub-Rating Data Rule:**
   * Stored sub-ratings are the sole physics inputs.
   * Parent ratings (`Movement`, `Bat Control`) are strictly **derived display rollups**—never read directly by the physics and never double-counted in `B3.overall`.
   * *Scope cap for now:* Stop at `Movement` and `Bat Control`; park the possibility of breaking additional ratings into sub-ratings for later.
4. **Tiered Value Floors (Retiring Strict Equal-Value Parity):**
   * Retire `Baseball3`'s strict equal-value rule (~0.45 runs per team-game per +10 points) so core physical drivers like `Velocity` can carry realistic MLB weight.
   * Replace it with **explicit value tiers and a minimum floor** so secondary skills (e.g., `Craftiness`, `Stamina`, defense, baserunning) still matter meaningfully in roster building and never become dump stats.
   * Keep `B3.overall` anchored around 50 for league-average regulars, starters, and relievers.
5. **Layered Calibration Architecture (Not One Monolithic Fit):**
   * Fit the system in layers so coupled parameters remain identifiable:
     * **Layer 1 (Physical / Statcast Ladders):** Anchor physical measurables and individual pitch/swing mechanics.
     * **Layer 2 (Single-Pitch & PA Interactions):** Calibrate isolated plate-appearance interactions using `tools/lib/value.js` paired replays.
     * **Layer 3 (Game, Month & Season Dynamics):** Measure stateful and longitudinal effects (fatigue, condition, adaptation, aging) via full-game and multi-season batch tools (e.g., `tools/starters.js`, `tools/eraspread.js`), since isolated PA replays cannot capture multi-PA or multi-game state.
6. **Performance & Save-Size Guardrails:**
   * Keep a full 162-game season simulation under 60 seconds in Node (`tools/seasontest.js`) and responsive in 100 ms browser slices.
   * Keep full-season JSON saves near their current ~3.6 MB footprint (never persist raw pitch-by-pitch history or rolling 14-day telemetry tables).
7. **Save-Schema & Test-Migration Policy (Clean Pre-M4 Schema Reset):**
   * Treat this overhaul as a clean pre-M4 schema reset rather than writing a legacy `B3.save.STEPS` v1-to-v2 converter for `Deception`. Regenerate `tools/tests/fixtures/save-v1.json.gz` and update legacy `Deception` assertions in `ratings.test.js`, `pitch.test.js`, and `players.test.js`.

---

## 2. Hard `Baseball3` Repo Guardrails (Non-Negotiable)

* **Zero dependencies, no build step:** Plain scripts loaded in fixed order by `index.html`, attached to one global namespace (`B3`).
* **Works from `file://`:** No ES modules, no web workers, no `fetch()` of local files.
* **No DOM in `js/core/`:** All logic files run cleanly in Node.
* **Deterministic randomness:** All randomness goes through `B3.rng` (no `Math.random`).
* **Names & saves:** Real North American cities/states with invented nicknames; invented player/coach names (no real MLB player or team names); save keys prefixed with `baseball3`.

---

## 3. Existing Engine Systems to Audit & Extend (Do Not Reinvent)

Before designing from scratch, audit and extend what already exists in the repo:
* Continuous command scatter (`commandSd`) + heavy-tail wildness (`PITCH.wild`).
* Savant attack-zone extraction (`tools/realdata.js --attack`: heart, shadowIn, shadowOut, chase, waste).
* Count-based aiming and two-strike buried pitches (`CPU.pitch.bury`, `buryCommand`).
* Pitch-count fatigue fade (`B3.pitch.fade`) and times-through-the-order familiarity (`PITCH.familiar`).
* Changeup speed-gap tracking (`chGap`).
* **Three legacy rating hooks to audit alongside `Deception`:**
  1. **All 5 existing synergy pairs (`B3.tune.RATE.synergy`)**—especially `velocity+putAway`, `velocity+command`, and `recognition+discipline`—so explicit point bonuses do not double-count mechanics that now emerge from derived `Arsenal`, 3-Gate physics, and `layOff`.
  2. **Top-end curve & combination cap (`RATE.top.cap`)**—define how the `>85` steep curve and pitching group cap apply once `Movement` splits into 3 stored sub-ratings and `Mastery` sits underneath derived `Arsenal`.
  3. **Legacy per-pitch `shape` (`-1` to `1`)**—decide whether `shape` is retired (replaced by `Ride / Break / Gyro` + `Arm Slot`) or repurposed as each pitch's movement-mix weight.
* Skill repeatability/independence script (`tools/realskills.js`).
* Calibration and diagnostics suite (`tools/calibrate.js`, `tools/ratingstats.js`, `tools/overall.js`, `tools/velo.js`, `tools/eraspread.js`).

---

## 4. Final Decision Ledger

| Status | Items |
| :--- | :--- |
| **Locked (Category 1)** | All 7 architectural & calibration guardrails above; clean pre-M4 schema reset; sub-ratings capped at `Movement` & `Bat Control` for now; 3 legacy `js/core/` hooks flagged for audit. |
| **Locked (Category 2)** | Retire `Deception`; `Velocity` + `Extension` add-on (in `OVR`, owns `flightMs` with 4 natural ripples); `Movement` parent rollup with 3 sub-ratings (`Ride`, `Break`, `Gyro` [unified with SSW drop/run]) covering all 7 pitch types; `Knuckleball` (`KN`) as rare 8th pitch archetype in `B3.data` with custom flight physics; `Arm Slot` as value-loaded tendency **priced by role (`SP` vs. `RP`) in `B3.overall`** with 3 compensating trade-offs (platoon polarization, physical ceilings in `players.js`, within-game novelty decay via `PITCH.familiar` in Phase 2); `Arsenal` purely derived from `Velocity` (+ `Extension`), `Movement` sub-ratings, and `Mastery` (no double-counting); continuous `Command` scatter (`brk > off > fb` verified in Phase 1) + shape consistency; retire rigid `Aim` in favor of an **adaptive pitch-calling & locating layer**; `Craftiness` strictly pitchability & reduced general deception (all clutch/RISP deleted), with Catcher `Craftiness` as an asymmetric floor/stabilizer carrying a small positional run value in `B3.overall`; `Stamina` keeps smooth continuous quadratic fade (`B3.pitch.fade`) with no binary tired system and no visible percentage gauge. |
| **Locked (Category 3)** | `Bat Control` as derived spatial barrel-control rollup (`Contact` + `Launch`); move `sprayNoise` from `Launch` to `Timing`; `Launch` owns vertical plane, order precision, and gradual multi-season `Swing Path` adaptability; `Timing` owns adaptive temporal control (`timingSd`, `timingTop`, horizontal spray, intentional early/late shifts with BABIP guardrail); `Vision / Recognition` and `Discipline` kept strictly separate (`layOff` moved to their interaction); **LOUD FLAG #1:** `Squared-Up %` (`bat.square`) to emerge from two-error swing geometry + mandatory Phase 1 Statcast audit; **LOUD FLAG #2:** `Raw Power` anti-prompt restraint (strictly physical Bat Speed); retain `Aggressiveness` and `Swing Path` as **continuous internal spectra** (`-1.0` to `+1.0`) with **5 readable UI tier labels**; full 6-row Pitcher ↔ Batter Mirroring Matrix locked. |
| **Locked (Category 4)** | Keep `"quality of pitch thrown"` strictly as an offline diagnostic lens (`Stuff+ / Location+ / Pitching+`), while `js/core/pitch.js` passes a structured physical vector through a **3-Gate Sequential Funnel**; de-overlap the 5 variance layers; 3-layer sequencing rules (no fake repeat penalty on elite stuff, earned `Craftiness` tunneling/setup upside, soft predictability read edge on predictable/weak stuff); all **4 missing real-world factors** locked for Opus; **7-horizon evidence gate**; signal-to-noise gradient framing for `Luck` vs. `Condition`. |
| **Locked (Category 5)** | Merge `Condition` and `Form` into one hidden, zero-mean, toggleable `B3.rng` state (only split `Form` if Phase 1 proves distinct multi-week drift; no new rolling 14-day telemetry tables); evidence-gate in-season `Opposition Adaptation` in Phase 1 (only build in Phase 3 if effect size is meaningful, bounded as a lightweight per-pitcher scalar countered by `Craftiness`); shared per-rating aging curves applied to **player generation now** (`js/core/players.js`), deferring full multi-season progression and `B3.overall.potential` rewrite to M6; enforce M4 Manual vs. CPU symmetry. |
| **Locked (Category 6)** | Parked backlog preserved verbatim with `B3.game` decision-loop extensibility note and M4/M5 vs. M6/M7+ timeline split. |
| **Locked (Category 7)** | Savant-first data strategy (reuse `tools/realdata.js` & `tools/realskills.js`); multi-year (2024–2026) pool for year-to-year repeatabilities ($r$) + 2025 single-season base for pitch-level/attack-zone/7-horizon sweeps; small verifiable Neon task packets; clean 3-Phase Roadmap. |
---

## 5. How Claude makes its own decisions (owner's choice, Dec 18, 2026)

Part of the anti-drift anchor: the *way* Claude decides is fixed here, so its defaults stay predictable and reviewable.

1. **Four tiers** (owner's choice; the fourth added Dec 18):
   - **Calibration and tooling** (fit forms, seeds, sample sizes, key names, test structure): Claude decides and lists them in the report.
   - **Scope-shaping** (log a gap or make it a packet; a lever or a new mechanism; merging reviews; which model runs a packet; the order of packets): Claude decides, but each goes at the top of the report under **"Defaults that shape scope"**, with the option not taken in one line.
   - **What a player sees** (names, shown ratings, screens, rules of play, save behaviour): ask the owner, one short question.
   - **Decided while you were away** (owner's choice, Dec 18, 2026; `state.md` 294): a major but reversible decision may be made while the owner is away, only (a) on a rule written before the measurement, or a fork written out before it (both options and what picks between them); (b) on the Phase 2 branch, never `main`; (c) never changing or dropping an owner's choice, and never a question of what a player sees. Each goes in `defaults.md` with tier **A** and at the very top of the next report under **"Decided while you were away"**, with the option not taken and how to reverse it, for the owner to keep or reverse.
2. **One running list** (owner's choice): every default goes into `docs/overhaul/defaults.md` with its date, its tier, where it's recorded, and a mark (keep / changed / revisit), so the owner can review them in one sitting.
3. **Tie-breakers** (Claude's default, written down): prefer what MLB's data or the run ledger favours over what's easier to build; fewer new keys; the reversible option; never a level fix (such as `offLoss`) that hides one type's error.
4. **Rules before data** (Claude's default): any choice between options that waits on a measurement gets its pre-set rule written before the measurement comes in.
5. **The charter check** (Claude's default, Dec 18): every plan check, and every packet that writes a mechanism, reads this file's Decision Ledger against the plan first, so a locked decision isn't missed (the catcher's Craftiness form was nearly missed in R2.3's plan). **Flagged owner's directions** (marked 🚩 in DESIGN.md and the backlog, such as the heavy-reliever-workload cost, `state.md` 343) are read in the same check by any plan or packet in their area.

6. **The noise check before a rule is used** (owner's choice, Dec 18, 2026; `state.md` 299): every shipping packet's pre-set rule is first run, whole, on the unchanged engine over seed sets it never fitted (at least six; `tools/driftcheck.js reshuffle` and the packet's own gate script). If the unchanged engine fails the whole rule more than **1 time in 10**, the bands are widened (each by the same factor, MLB's intervals never narrowed) until it fails at most 1 in 10, and the widened rule is written down before the packet runs. Bands still come from MLB or the drift guard; the check only stops a rule from being tighter than the engine's own noise. **Level, not noise** (Claude's default, Dec 18; `state.md` 308): a gated part the mechanism isn't expected to move (named in the rule) that already sits outside its band on the unchanged engine is a level the engine has, not noise. It is judged as drift against the packet's own before on the same seeds (the drift guard's band), is left out of the common factor, and the level is logged for the packet that owns it. **Spread, not the start's level** (Claude's default, Dec 19; `state.md` 323): the check measures spread only. Every part is re-centred on the unchanged engine's own six-set mean before it is judged against the band's half-width, so a starting point that already sits near a band's edge (a packet starting from a closest point) never widens the bands; the level is the packet's job, judged on seeds 1–3 as written.
7. **A lever for each moved target** (owner's choice, Dec 18, 2026; `state.md` 299): when a mechanism is expected to move more than one gated target (zone % and walks; errors and runs), the rule names **one fitted lever per such target**, each a named key fitted to an MLB number, all listed before the data. Tie-breaker 3 still holds: never a level fix (such as `offLoss`) that hides one type's error, and a hold still has to be on the packet's list.
8. **No loosening after the data** (5.4, restated): a rule that has seen a packet's numbers isn't changed for that packet. A packet that failed an older, unchecked rule is re-run on fresh seeds under the checked rule, not re-judged on the numbers it already showed.

9. **The reach check** (owner's choice, Dec 19, 2026; `state.md` 331): before a shipping packet goes out, every fitted lever is put at its bounds (one seed is enough), or, when the mechanism isn't built yet, its reach is worked out from measured numbers, and every target must lie inside what the levers can reach. A target out of reach turns the packet into a measuring packet first. The check also lists every gated number the mechanism will move, so each gets a lever or a named reason it won't move (5.7).
10. **The plan review before every packet or wave** (owner's choice, Dec 19, 2026; `state.md` 331): before a packet or a wave is dispatched, the architect walks this list and records the answers in the `state.md` section that writes the packet:
    1. **Earlier reports:** does any earlier report already show a target out of reach, a cause refuted, or a limit hit? (k4e repeated k4d's cap.)
    2. **Definitions:** does every target use the definition the engine was fitted on? (k4d's zone box against the engine's attack zone.)
    3. **The rule against itself:** can a point pass every gate at once? (j3b's K % gate against its ledger list.) Is each gated number either moved with a lever or named as unmoved?
    4. **The reach check** (5.9).
    5. **Levels:** does any gated part already sit outside its band on the starting engine (5.6's level rules)?
    6. **State and saves:** does the mechanism need memory across games, a save change or a shown change? (Each is named, or designed out.)
    7. **A prediction:** the architect's expected outcome and the main risk, one line each, written before dispatch (the owner may add one: the practice plan), so the review can be checked against the result.

11. **The packet routine** (owner's choice, Dec 19, 2026; `state.md` 333; the reasons and the full routine in `docs/overhaul/routine.md`):
    - **R1, a second reader:** after the plan review, a cheap independent reader (a Sonnet cloud session or sub-agent, given the packet, the reports it names and this charter) tries to find why the packet will fail: gates that can't all pass, targets out of reach or limits already hit, numbers that move ungated. The architect answers each finding in the packet's `state.md` section before dispatch.
    - **R2, two strikes, then the third-try rule** (owner's choice, Dec 22, 2026: rules in place of asking for each third build; the rules' wording and numbers are Claude's default; `state.md` 413). After a goal's second failed shipping attempt, no build starts until a measuring pass has written down, for both failures, what missed, by how much and why (*measured*). Then exactly one door opens:
        - **Door A, keep going (it's attainable).** All three: (1) try 2 closed at least a third of try 1's remaining gap on the main missed number, by more than its noise, or only one named part still misses; (2) the remaining miss has a measured cause and a named fix; (3) a reach check on real logged data shows a point that meets every gate at once.
        - **Door B, a different approach.** The tries hit the same wall or stopped getting closer. The third try must use a different mechanism (not the same levers retuned, or more of them), and that mechanism must reach every gate at once in a sandbox first. The second reader is asked outright: "is this the same wall?"
        - **Door C, stop.** Neither door's conditions hold: no third build. The goal closes with its limit named, the engine keeps its last good version, and the log says what new fact would reopen it.
        - **Always:** the gates and targets are the first try's, never loosened; the third try is judged on fresh seeds; a goal can't be renamed or split to get new tries; a try that failed because its rule was written wrong still counts. The owner is told which door and why before the build starts, and doesn't have to answer. **The third try is the last:** a fourth needs the owner's OK, and so does anything that changes an owner's choice.
        - 🚩 **Stop and ask outside** (owner's choice, Dec 26, 2026: "I want us to stop when we have a problem with no cause or smth that has failed 3 times and ask gemini", usage or not). When a problem has no known cause, or something has failed three times, work on it stops, and the architect gives the owner one ready question with the whole curves and the engine's own numbers (`docs/overhaul/r24/gemini/`). Each claim in the answer is tested on data before it is used. A coding session that meets either case stops and writes to the architect. A fourth try still needs the owner's OK. *Claude's default: "no known cause" means still none after one measuring pass of our own; other steps go on meanwhile.* **Checks and reviews** run whenever the architect judges them needed (owner's choice, same day).
    - **R3, claims labelled:** every causal statement is *measured* (with its report) or *hypothesis*; a hypothesis is never a packet's input, only a fork's branch or a measuring packet's question.
    - **R4, a dry run for new process rules:** a rule about rules is replayed on one or two finished packets' data before adoption.
    - **R5, a pass must repeat** (reworded, owner's choice, Dec 19; `state.md` 347): a packet's verdict needs six fresh, unfitted seeds. **Level parts** (a league mean: runs, HR, K %, the earned share) are judged once, on the mean of all six, against their band, never asked to pass on each triple separately (two triples of one engine can differ by 0.25 runs by design). **Per-seed parts** (each seed in its band) are read seed by seed on all six, with the noise check's band.
    - **R6, side effects listed:** the plan review lists every gated number the levers have moved in past sweeps (the coupling map, once built); each is gated, given a lever, or named as expected to stay put.
12. **Failure is allowed; bending is not** (owner's choice, Dec 19, 2026; `state.md` 333). The routine exists to stop *wasted* failures (a rule written wrong, a known limit hit again), not failure itself. So: (a) no rule is loosened, and no gate dropped, to avoid a failure; (b) no measuring packet is skipped, and no mechanism withheld, because it might fail; (c) a real miss (the engine can't do what MLB does) is a good outcome and is recorded as one, with what it taught; (d) closing a goal under R2 always writes what was learned and what would reopen it; (e) the outcomes log is read for over-correction too: a run of packets that all pass easily, or a goal closed after one miss, is a warning sign, reviewed at the hand-off.

13. **Fit seeds and judge seeds kept apart** (owner's choice, Dec 19, 2026; `state.md` 346, 347; amends 5.6 and R5): a lever is never judged on seeds it (or any earlier lever in the engine) was fitted on, and any level part is judged on six or more fresh, unfitted seeds. Each packet names its fit seeds and its judge seeds, and checks that the judge seeds appear in no earlier fit. The noise check runs on seeds that are neither.

*Amendment (owner's choice, Dec 18, 2026; `state.md` 274): **Craftiness is scratched** as a rating (MLB shows a sequencing style but no payoff). The league-wide tunnel physics stays. The catcher's part lives on as its own rating, Game Calling, at its measured worth. Tunneling as a learned skill goes to player development (M6).*
