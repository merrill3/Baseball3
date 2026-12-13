# Ratings overhaul: the roadmap and the Phase 1 audit plan

Based on: docs version 224 (`main` at `8ad872e`), the four Parts in this folder, and the code as it stands. Written in the architect session of Dec 10, 2026 (branch `claude/optimistic-fermi-83vup0`). Docs only: no code changed.

The four Parts are the owner's planning chat's decisions (marked "Locked" there; treated here as **owner's choices**). Everything else in this file is **Claude's default** (the architect's plan) unless it says otherwise. Nothing is built.

**Files in `docs/overhaul/`**
- `part1-charter.md`, `part2-ratings-spec.md`, `part3-pitch-value-horizons.md`, `part4-brief-workflow.md`: the four Parts, verbatim (the anti-drift anchor; read Part 1 first).
- `phase1-plan.md` (this file): the plan check, the pushback, the 3-phase roadmap and the answers to the brief's five questions.
- `phase1-packets.md`: the Neon task packets, in order, each one self-contained.
- Made by Phase 1 (not yet): `briefs/<packet>.md` (one short brief per packet), `ledger.md` (every gate's verdict, built by a tool), `runbook.md` (the fetch), and at the end `spec.md` (the exact rating math the architect signs off).

---

## The short version

1. **The engine is already a 3-gate funnel.** `B3.pitch.throw` draws one read per pitch (Gate 1, `readChance`), `B3.pitch.look` makes the swing/take call (Gate 2), and `cpuTiming` + `expect` + `resolve` are the *when* and *where* of contact (Gate 3). Phase 2 re-points which ratings feed each gate; it is not an engine rewrite. That makes the overhaul smaller and safer than the Parts assume.
2. **The data is better than the brief expected.** Checked today on one day of each season: Savant's pitch-level files for 2024, 2025 and 2026 all carry `miss_distance` (on whiffs), the contact point (`intercept_ball_minus_batter_pos_x/y_inches`, on every swing), `attack_angle`, `attack_direction`, `swing_path_tilt`, `bat_speed`, `swing_length`, `arm_angle`, `release_extension`, `n_thruorder_pitcher`, rest days and `delta_run_exp`. So the two LOUD FLAGS, the arm-slot work and the Timing ladder can be measured directly, swing by swing, in all three seasons.
3. **Pull every pitch of 2024–2026 once** (about 560 one-day requests, about 1.7 GB raw), **reduce it once** to a compact, nameless cache (about 30–40 MB a season), and run every analysis on the cache. 2025 is the discovery season; **2026 (complete) is the confirmation season**: a gate passes only if it replicates.
4. **Make the engine write the same cache.** One exporter turns seeded games' logs into the same columns, so every analysis prints "MLB" and "engine now" side by side with the same code. That is also Phase 2's Layer 3 harness.
5. **Every gate is pre-registered** (its rule and threshold written down before the data is read) and every "is it a skill?" call uses split-half reliability inside 2025 plus year-to-year r, with sample sizes and confidence intervals.
6. **25 small packets in 6 waves** (plumbing, censuses and the two priority flags, structure, interactions and value, horizons, confirmation and the ledger), with an architect checkpoint after waves 0, 1, 3 and 5.
7. **Pushback in brief:** keep Gate 1's spread when Deception goes (the read is the engine's biggest lever); find a home for Deception's *second* job (contact suppression, `pit.soft`); treat Ride/Break/Gyro as pitcher-level ratings only if the data shows a pitcher-level factor; price Arm Slot by measured worth rather than a set role premium; Command scatter by pitch class can only be bounded, not measured; retiring Aim may need a hidden zone-intent number; park the knuckleball.

---

## 1. Plan check against the code (docs version 224)

The Parts carry no "Based on: docs version N", so they were checked against version 224 and the code.

| # | Finding | What it means |
|---|---|---|
| 1 | The 3-gate funnel exists: one `read` per pitch (`pitch.js` `throwPitch` → `readChance`), `look` (swing/take), `cpuTiming` / `expect` / `resolve` (when / where / exit speed). | Phase 2 re-wires inputs into gates that already exist. Lower risk, fewer sessions. |
| 2 | `Deception` has **two** hooks: `pit.deception` multiplies the unread share (Gate 1), and `pit.soft` scales the exit speed lost to a mishit (pitchers' contact skill, owner's choice, Session 19, sized to MLB's exit-speed-against repeating at r 0.51–0.54). | The Parts re-home the first job (Velocity, Movement, Craftiness). The second needs a home or a measured verdict that it emerges (packet P5). |
| 3 | The synergy pairs are five, as the Parts say (`tune.js` `RATE.synergy`): contact+rawPower → contact (k 0.4), recognition+discipline → both (1.8), velocity+putAway → put-away grade (1.0), speed+baserunning → baserunning (0.6), velocity+command → command (2.4). | Audited in X4 against MLB's interaction terms. contact+rawPower does not give Raw Power points, but it does make Raw Power's worth lean on a non-physical bonus: flagged against the Raw Power restraint. |
| 4 | `RATE.top` = `{ from: 85, k: 0.05, others: 0.5, cap: 12 }` in three groups (hitting; pitching with every grade; defense and running). | A design question for the spec, not data: the curve applies to stored sub-ratings only, never again to a derived rollup. |
| 5 | Velocity's per-mph effects follow MLB's **across-pitcher** slopes (Session 30: K% +0.99 a mph across pitchers, +1.69 for the same pitcher year to year; the across number was kept). | "Velocity carries real MLB weight" needs the within-versus-across question settled first (P6). |
| 6 | Squared-up: Session 11's `tools/realskills.js` found the part of squared-up % that zone contact and the other own-stats don't explain repeats at r 0.55 (2024→2025); Session 37 added `SWING.contactLoss` with MLB's 0.226 slope. | Prior: a residual skill exists. LOUD FLAG #1 becomes "do the 2024+ miss-distance and contact-point data absorb it, and which rating owns what's left" (B2). |
| 7 | The only pitch-level real data in the repo is 12 days (52,916 pitches, `real.attack`). One day is about 4,200–4,600 pitches and 3 MB (2024-06-12: 4,389; 2025-06-11: 4,177; 2026-06-10: 4,572). | Enough for league tables, not for player-level or horizon work. One request per day stays well under Savant's per-request row cap. |
| 8 | Savant's bat-tracking leaderboard CSV has squared-up, blasts, swords, swing length and whiffs, but **not** attack angle, tilt or contact point; the arm-angle leaderboard (`/leaderboard/pitcher-arm-angles`) gives `ball_angle`, release and shoulder positions. | Bat-tracking 2.0 measures come from the pitch-level files (aggregated per player by the cache). |
| 9 | **Overlap with Session 68's layers brainstorm** (`docs/look/layers/`, questions on hold, owner's choice): C1 the Guess ≈ Part 3's soft predictability; C2 the Book ≈ Opposition Adaptation; C3 Delivery ≈ Arm Slot + Extension + approach angle. C3 recommended arm angle "neutral across the league"; Part 2 makes it value-loaded. Session 68 also measured the read as the biggest lever: +0.1 of read share ≈ +0.34 runs a team-game. | Needs the owner (section 9): the overhaul supersedes C1 and C3, and C2 becomes Phase 3's gated Opposition Adaptation. Not blocking Phase 1. |
| 10 | Backlog items absorbed: "Fixes, parked" 2 (Contact barely matters), 6 (rpm and spin, option 2: spin drives movement), 10 (pitch location quality by attack zone), 12 (Vision rename; Bat Control, now a derived rollup instead of item 12's merge), part of 7 (Stuff+, Location+, Pitching+). Item 9 (one average, 50 or 60) stays open: Part 1 only fixes Overall at 50. | Phase 1 measures items 2 and 12 on the engine too (packet E2), as item 12 asked ("the measurement first"). |
| 11 | Roadmap: `docs/plan.md` has M4 next (its two questions open). The Parts' "clean pre-M4 schema reset" puts the overhaul before M4. | The roadmap table changes only with the owner's OK (section 9). Phase 1 changes no game code, so it can run now either way. |
| 12 | `tools/realdata.js` exports `sources` (guarded by `require.main`), so its URL builders can be reused; `tools/realskills.js` holds the CSV reader and the least squares the new tools need. | The new pipeline reuses both (packets A1–A2) instead of copying them. |

---

## 2. Where the hypotheses need pushback

Each item says what Phase 1 measures to settle it. None of them stops Phase 1; several change Phase 2's design depending on the answer.

1. **Keep Gate 1's spread when Deception goes.** Deception is the strongest driver of a starter's overall today (r 0.64, DESIGN.md 10.4) because it moves the read, the engine's biggest lever. Its replacements (Movement, Arm Slot novelty, Craftiness tunneling) must reproduce MLB's pitcher-to-pitcher spread in being "unread": off-speed chase minus fastball chase *against*, and whiffs above what the pitch's movement predicts. P1 and X2 measure that spread as a target. If the physical inputs can't reach it, the remainder goes to per-pitch Mastery (a per-pitch residual is honest), not back into a general deception rating.
2. **Deception's second job, contact suppression (`pit.soft`).** Part 2 doesn't re-home it. P5 tests whether exit speed and xwOBA on contact against still repeat after a physics-and-location model of each pitch. If a residual repeats (gate G-SOFT), it belongs in Mastery (per pitch) or Craftiness, decided in the spec; if not, it emerges and `pit.soft` goes.
3. **Ride / Break / Gyro as pitcher-level ratings is an identifiability bet.** Physically, a pitcher's raw spin rate is shared across all of that pitcher's pitches, while each pitch's axis, efficiency and seam effects are its own. If movement left over after velocity, arm angle and extension barely correlates across a pitcher's pitch types, three pitcher-level sub-ratings would be mostly made up and Mastery would carry the real variance. P2 decides between **structure A** (three pitcher-level sub-ratings plus a small per-pitch Mastery, as Part 2 says) and **structure B** (a pitcher-level spin capacity, with Ride / Break / Gyro as each pitch's shape coordinates). Either way the display rollup, "the parent is derived" and "priced once in the overall" survive.
4. **Arm Slot's value.** Public pitch models suggest what pays is movement that is *unexpected for the slot* and the approach angle it makes, not the slot itself. Recommendation: the slot is a physical attribute that sets release height and side and the expected movement; its worth in the overall is measured by replays like everything else, and the SP / RP difference should come out of that measurement (a reliever faces each hitter about once, so the novelty's decay costs a reliever less). P3 tests whether rarity has value beyond movement-for-slot and approach angle, and whether that value fades faster through the order.
5. **Command scatter by pitch class can be bounded, not measured.** Statcast has no intended target, so a breaking ball's wide spread is part scatter, part intent (it is often aimed off the plate). P4 uses the spread of locations inside strike-intent counts (2-0, 3-0, 3-1, 2-1) for each pitcher and pitch type as the best proxy, and reports `brk > off > fb` as ratios with bounds.
6. **Retiring Aim may need a hidden number.** Zone % repeats strongly (r 0.72, Session 11). If, after pitch mix, count, stuff and walks are taken out, a repeatable per-pitcher zone tendency remains (gate G-AIM), the adaptive locating layer can't reproduce MLB's zone % spread from ratings alone, and needs a hidden per-pitcher "zone intent" scalar (not a shown tendency).
7. **The knuckleball.** There are essentially no knuckleballers in 2024–2026 to calibrate against (P1 counts them). An eighth type with its own flight physics is a lot of code and calibration with nothing to fit. Recommendation: park it (a reserved type code, no physics) until after the release. This changes a locked item, so it is the owner's call (section 9).
8. **The mirroring matrix should expect small interactions.** MLB matchups are close to log5 (each side's rate combined, little interaction). The matrix is best read as "which gate each pair meets in", with each cell's interaction measured as a lift over log5 (X1). Expect most cells to be "additive" (the physics already makes them so) and a few to show real lift. Phase 2 must not size physics to large interactions that the data doesn't show.
9. **Velocity's weight comes from the population, its per-mph effects from the same pitcher.** What a mph *does* is a within-pitcher question (season-to-season and game-to-game velocity changes); what velocity is *worth* in the league is a multivariate cross-section question, and the tier comes from the latter (P6, X4).
10. **The synergy pairs: expect most to retire.** Once physics carries speed separation (velocity + put-away), the location of hard pitches (velocity + command) and `layOff` at Discipline × Vision (recognition + discipline), the explicit point bonuses double-count. X4 measures MLB's interaction term for each pair; a pair stays (resized) only if MLB shows an interaction the new physics doesn't make. Retiring a pair changes an earlier owner's choice (note 1, "making players unique"), so the spec lists each verdict for the owner.
11. **Noise discipline.** Every "is it a skill" call uses split-half reliability inside 2025 (alternate games, Spearman–Brown) and year-to-year r; relations between skills are also shown disattenuated; value estimates predict next season from this season, so the same noise is never on both sides; gates are written down before the data is read; discovery on 2025, confirmation on 2026.

---

## 3. The 3-phase roadmap

| Phase | What | Size (estimate) | Gate |
|---|---|---|---|
| **1. Audit and spec lock** | Tools and docs only (no `js/core/`). 25 packets in 6 waves (below). Ends with the ledger and `spec.md` (exact formulas, hooks, ratings list, generation links, overall tiers). | 25 Neon packets (each about one chat), 4 architect checkpoints, 1 architect session to write the spec. The fetch runs outside chat (about 1 hour wall-clock). | The owner signs off `spec.md`. |
| **2. Core ratings, the 3-gate re-wire, layered calibration** | R2.0 schema reset and scaffolding (new rating keys, save fixture regenerated, `ratings.test.js` contract, legacy Deception and Aim tests replaced) · R2.1 the pitcher's physical layer (Velocity + Extension → per-pitcher `flightMs`; Arm Slot → release height and side → approach angles; movement from spin, backlog item 6's option 2, driven by the movement sub-ratings and Mastery; derived Arsenal; `shape` retired if G-SHAPE says so), Layer 1 ladders · R2.2 the batter layer (Contact / Launch / Timing hooks per the spec (Timing became part of Contact; Contact and Barrel split in R2.2s), `sprayNoise` to Timing, squared-up per G-SQ, continuous Aggressiveness and Swing Path, Bat Control rollup, Vision rename), Layer 1 · R2.3 the gates re-pointed (**the launch angle tied to contact quality, from R2.2s** (the architect, Dec 13): **first, a ball-flight refit** (owner's OK, Dec 13): the cache has no `hit_distance_sc` and the raw Statcast days were not kept, so the `sc2024`–`sc2026` fetch sets re-run in GitHub Actions with the column added to `PITCH_REQUIRED` (no chat usage; published as `audit-cache-v2`, v1 kept), then the flight constants refit on every 2024–2026 air ball by exit speed, launch angle and spray (Session 21 fit 4,296 balls, 23 ft rms) before the launch work moves the angle mix; R2.2s's fit reached MLB's shape (ground balls 44.0 %, exit speed by band 87.0 / 94.4 / 92.4 / 81.7 [86.5 / 93.4 / 90.0 / 82.0]) but HR 1.48 with no run lever left; it ships with G-SOFT's rebuild, when `PIT.soft` retires and the runs are re-levelled, `state.md` 180's settings as the start; Gate 1 from movement, slot novelty and tunnel context against Vision; Deception and Aim removed; contact suppression per G-SOFT; adaptive locating, with zone intent if G-AIM; the movement hooks' per-type units (from R2.1f's review: the hung-pitch gap is MLB's size for FF, SI, FC, CU and CH but too strong for SL, 1.95 against MLB's 0.33 runs per 100, and FS, 1.58 against −0.21; FC's Spin sign and FS's Spin effect, R2.1d); Craftiness sequencing and the catcher floor (owner's choices, Dec 12: **Craftiness measured first**: from the Phase 1 Statcast cache, whether H3's pitch-pairing lift (chase ×1.18 after a matched early path) holds for the same pitcher across split halves and seasons; if it does, Craftiness is sized to that pitcher spread, if not it sits at the value floor, 0.05 per +10, labelled unmeasured; **catchers' game calling**: a small effect on their pitchers' sequencing, a few runs a season at most at the extremes, labelled unmeasured (public research finds it small but real once framing, blocking and throwing are out); whether it is its own catcher rating or part of one is decided at R2.3's plan); synergy pairs per G-SYN), Layer 2 paired replays (`tools/lib/value.js`); **the batter ladder's thin rows** (the architect, Dec 12: Vision has 3 rows and Discipline 2 against Raw Power's 27): R2.3's plan adds their own ladders, chase and zone swing by pitch class, count and platoon, take value, and the read against movement and slot · R2.4 **in three packets** (owner's choice, Dec 13: R2.4a spin + seams with the shown spin-efficiency rating, the physics, backlog 19; R2.4b the sweeper as its own type; R2.4c generation, the stars, the Overall re-priced; **after the overhaul's merge**, not in R2.4: the pitch variants (knuckle curve, slurve, forkball, the two-seamer's name) and the Savant views (backlog 17), content and screens built on the settled engine): R2.4 generation (slot ceilings, the joint distributions, the lower tail below 20 now that ratings run 1–99 (owner's choice, Dec 11), **pitch mixes that follow the pitcher's natural shape** (owner's choice, Dec 12: a pitcher whose four-seamer is flat, low spin efficiency, leans toward a cutter or sinker, as Corbin Burnes did; sized from the Statcast cache's mix-by-shape relation), per-rating age curves; **the age-curve basis for M6** (owner's OK, Dec 11): each rating's yearly change by age, the physical ratings (Velocity, Raw Power, Speed, Spin, Extension) in their own units from MLB's measured aging (fastball speed, bat speed, sprint speed, spin by age) and turned into rating points, the skills (Barrel, Vision, Discipline, Command, Craftiness, Mastery, fielding) by group as Session 53 drafted, all in the one table shape `docs/look/develop/growth.js` `CURVES` uses, so M6's growth function reads it as is) and the overall re-priced (tiers, value floor, role); **the sweeper as its own pitch type** (owner's choice, Dec 12; Statcast's ST, 7.8 % of 2024–2026 pitches by 565 pitchers, as common as the cutter): its speed and break measured from the cache, its own ladders, and the hitters' read of it; **niche pitches as variants** (owner's choice, Dec 12: variants of a parent pitch, kept separate within it; the architect's numbers from the cache): the knuckle curve (KC, 1.8 %, 81 pitchers) under the curveball, the slurve (SV, 0.5 %, 43) under the slider and the forkball (FO, 0.06 %, 6) under the splitter. **Separate within the parent:** each is its own pitch in an arsenal (its own name, Mastery, usage and line on the pitch card and in the stats), with its own mean speed and break measured from the cache (the forkball, too rare to fit, starts from the splitter's, labelled); the hitters' read and the movement hooks are the parent's (Claude's default, so each rare pitch needs no rules of its own); **their shapes, 2024–2026 means (speed mph, induced vertical / arm-side horizontal break in, spin rpm):** CU 79.7, −10.1 / −9.5, 2,595; KC 82.3, −9.9 / −7.9, 2,492 (a firmer curve, not a bigger one); SL 86.1, +1.7 / −4.1, 2,431; ST 82.5, +1.0 / −13.8, 2,586; SV 81.8, −5.1 / −12.8, 2,524 (a sweep with depth, between the sweeper and the curve); FS 86.5, +3.1 / +11.1, 1,345; FO 83.3, −0.2 vertical, 993 rpm (slower, more drop, less spin than the splitter); SI 93.7, +7.5 / +15.0; FF 94.5, +15.7 / +7.7; **the two-seamer** (owner's choice, Dec 12: one pitch, named by its shape): Statcast files it as a sinker, so it stays one pitch type and one physics; a pitcher's sinker shows as "two-seamer" when its carry and run put it on that side of a cut taken from the cache's sinker spread, else "sinker" (a name only); knuckleball, screwball and eephus (17, 2 and 105 pitchers) left out · **spin efficiency priced** (the architect's note, Dec 12, from the owner's point on fastballs: efficiency is not value-neutral, e.g. a cutter at 60 % active spin against MLB's median 47 % rides about 12.5 in; Savant 2024 active spin p10 / p50 / p90: four-seamers 77 / 92 / 98, cutters 28 / 47 / 64, sliders 18 / 31 / 47, sweepers 36 / 51 / 65, curves 49 / 74 / 89): **decided (owner's choice, Dec 12): spin efficiency becomes a shown rating**, per pitch like Mastery (a stored arsenal key, Claude's default, so M6's development can move it; 50 = the type's MLB median, the 1–99 ladder from Savant's active-spin percentiles by type; it replaces R2.1f's hidden draw, its spread kept; on the pitch card beside Gyro %, with **each pitch's spin split** (owner's request, Dec 12: the rpm shared out as ride, break and gyro, one small stacked bar per pitch beside the inches the card already shows), in the Library and in `ratings.test.js`'s arsenal keys); and the Overall must count it, so R2.4 prices each pitch by its realized shape (speed, ride, break, release; efficiency included), not by the ratings alone, as with the hidden squared-up trait the owner rejected for being a skill; ⚠️ **R2.4's plan must weigh the proposed SPIN + SEAMS movement model** (owner's request to emphasize it, Dec 13; suggested, not decided; `docs/plan.md` backlog 19): movement as a Magnus spin part plus a measured seam-shifted-wake part, calibrated to the same MLB spreads, so the spin split bar and the movement chart always agree; it changes the owner's "Movement = Spin + Mastery" (Mastery likely to consistency), which the owner decides at that plan; R2.5 Layer 3 (DESIGN.md 10.4–10.11 rewritten for the new ratings, the architect's note of Dec 12; `calibrate.js`, `--part=fit`, `seasontest.js`, `eraspread.js`, the horizon ladder and the Stuff/Location check re-run on the engine; and the **influence map** (Claude's default, from the owner's idea of Dec 11 that every rating moves every stat with its own weight): each rating stepped one at a time in paired replays, every diagnostic stat's response, beside MLB's web of relations from B1 and P1, each cell with its n; the weights emerge from the physics, none set by hand), then one independent review agent (owner's choice, Dec 12: **a mid-point check after R2.3**, when Deception's job is rebuilt and the `PIT.soft` pin retired: a few seasons read as a whole league, the placeholders gone, the season's time; one session. **The full independent review at the end of R2.5, before the merge into `main`**: a fresh Opus-high session, not one that built anything, reads `main`..the overhaul branch: the code against `spec.md` and every owner's choice, DESIGN.md section 10 and ARCHITECTURE.md against what was built, no test loosened or switched off to pass, the full calibration, every rating's worth against MLB's, save size and speed, the words rule; its findings fixed, then the owner's OK to merge). | 6–9 coding sessions (low–medium confidence; M1–M3 ran long). | Each step: `test.js`, `gametest.js 1000 7`, `boot-check.js`, a season under 90 s in Node (owner's choice, Dec 12; was 60 s, the charter's), a season's save near 3.6 MB. The owner's OK to merge at the end. |
| **3. Light stateful layers (evidence-gated)** | The merged hidden zero-mean Condition (if G-COND), a separate Form only if G-FORM, a bounded League Exposure scalar only if G-ADAPT. | 1–2 sessions. | The toggle off must leave the league's runs (4.3–4.6) unchanged. |
| **M6 (later)** | Multi-season aging progression, `Launch`-driven Swing Path drift, the potential rewrite (Part 3, stage 2). | In M6's own plan. | — |

**Where it goes in the repo's roadmap** (the owner's OK needed before the table in `docs/plan.md` changes): a new milestone **R (ratings overhaul)** after M3 and before M4, holding Phases 1 and 2; Phase 3 either right after Phase 2 or at the re-plan checkpoint after M4 (it is toggleable and zero-mean, so it doesn't block M4's game view). M4's two open questions stay open.

### Phase 1's waves

| Wave | Packets | Checkpoint after it |
|---|---|---|
| 0 · Plumbing | A1 statistics library · A2 audit CLI, source registry, smoke test · A3 reducer and cache · A4 full fetch (runbook; run outside chat) · A5 the engine's own cache | Architect: the cache is complete, parity checks pass. |
| 1 · Censuses and the priority flags | B1 batter census · P1 pitcher census · **B2 squared-up** · **B3 Raw Power trade-off** · E2 the engine's Contact and Launch (backlog items 2 and 12) | Architect: the flags' verdicts may reshape wave 2. |
| 2 · Structure | P2 movement structure · P3 arm slot · P4 command, location and Aim · X2 the pitch model (offline Stuff / Location / Pitching) · B4 decisions and tendencies | — |
| 3 · Interactions and value | P5 contact suppression and `shape` · P6 velocity and speed separation · X1 the mirroring matrix · X3 the four missing factors · X4 the value ladder and the synergy pairs | Architect: the rating math takes shape. |
| 4 · Horizons | H1 the variance ladder (7 horizons, MLB and engine) · H2 Condition and Form · H3 the order, fatigue and adaptation | — |
| 5 · Confirmation and ledger | H4 every passed gate re-run on 2026 · L1 the ledger | Architect writes `spec.md`; the owner signs off. |

---

## 4. Question 1: what to measure

### 4.1 Rules for every analysis (Claude's defaults)
- **Units and filters.** Batter-season: 300+ competitive swings (Savant's bat-tracking minimum) or 250+ PA, as `real.js`. Pitcher-season: 250+ batters faced; per-pitch-type work: 100+ pitches of the type. Every number says its unit and *n*.
- **Is it a skill?** Split-half reliability within 2025 (each player's games alternated by date; Spearman–Brown corrected) **and** year-to-year r (2024→2025, 2025→2026), each with a 95% bootstrap interval (seeded `B3.rng`, 1,000 resamples).
- **Residual skill** (the `realskills.js` method, extended): the part of a measure that the other measures don't explain (least squares within season), then its reliability.
- **Relations** between skills: Pearson r with *n* and interval, and the disattenuated r (r ÷ √(rel₁ × rel₂)) beside it.
- **Value** (runs per SD of a skill): predict season t+1's run value per PA (or per batter faced) from season t's skills, standardized, so sampling noise isn't on both sides. 1 SD = 12.2 rating points (the generation spread), so runs per SD convert to the repo's unit, runs a team-game per +10 for a whole lineup or staff.
- **Matchups:** log5 expectations (odds-ratio form) from out-of-sample rates (estimated on the other half of the games); lift = observed ÷ expected.
- **Pitch-level models** stay transparent and dependency-free: binned tables with shrinkage, or ridge least squares and ridge logistic (IRLS), fitted on odd days and checked on even days.
- **Pre-registration.** Each gate's rule is in section 4.4 and in its packet. Thresholds may be edited only before wave 1 runs; after that they are frozen, and a packet that wants a different one reports it instead.
- **Names.** The cache keeps numeric IDs only; nothing per player is committed, only distributions, coefficients and tables.

### 4.2 Already covered (reuse, don't rebuild)
| Covered by | What |
|---|---|
| `tools/lib/real.js` (built by `realdata.js`) | Ladders (percentiles, 2024–2026 pooled) for every current own-stat; per-unit slopes, including same-pitcher year-to-year velocity slopes (`dvelo`); league batted-ball tables; contact by attack zone (12 days); first-pitch strikes; usage by grade; change-up speed gaps; pop-ups by height; hit batters. These stay the calibration targets for the ratings that don't change. |
| `tools/realskills.js` | Residual year-to-year r (2024→2025) for six hitter and six pitcher own-stats (Session 11's table). B1 and P1 re-run it on the new pipeline as a **parity check**: same filters, numbers within ±0.03. |
| `tools/lib/value.js`, `calibrate.js`, `overall.js`, `ratingstats.js`, `eraspread.js`, `starters.js`, `plate.js`, `batted.js`, `velo.js` | The engine side: paired replays, the equal-value check, the overall's worth tables, ladders, the starters' ERA spread. Phase 2 uses them; Phase 1 only reads the current engine through A5 and E2. |
| Not covered at all | Bat tracking 2.0 (miss distance, contact point, attack angle, tilt), arm angle, extension and approach angles, movement structure across a pitcher's pitches, per-player attack-zone mixes, pitch-level outcome models, anything across time (game, month, the order, rest), interactions, value per SD. |

### 4.3 The audits
| Packet | Question | Key statistics | Data | Feeds |
|---|---|---|---|---|
| **B1** batter census | Which batter measures are stable skills, and how do they relate? | For about 30 measures: distribution (p5–p95), split-half, year-to-year, residual reliability, the correlation matrix (raw and disattenuated). Measures: zone contact, whiff per swing, mean miss distance on whiffs, contact depth (mean, and the spread of its residual after pitch location, speed and type: **timing consistency**), lateral contact spread, bat speed (mean, 90th), swing length (described only), attack angle (mean, spread), ideal-attack-angle %, tilt, attack direction, squared-up per contact and per swing, blasts, exit speed, launch angle (mean, spread), the spread of launch angle minus attack angle on contact (**vertical where-error**), sweet-spot %, pull %, chase %, zone swing %, off-speed chase minus fastball chase, swing/take run value, whiff against 95+, breaking-ball whiff. | Cache 2024–26, leaderboards | Layer 1 ladders for Contact, Launch, Timing, Raw Power, Vision, Discipline; parity with Session 11 |
| **P1** pitcher census | Same for pitchers. | Velocity (FF), extension, arm angle, release height and side, spin by type, induced vertical and horizontal break by type, approach angles (VAA, HAA), zone %, attack-zone mix (heart, shadow, chase, waste), BB %, K %, whiff %, CSW %, chase against, off-speed chase minus fastball chase against (**Gate 1 spread target**), exit speed and xwOBA on contact against, GB %; knuckleball count. | Cache, leaderboards | Layer 1 ladders; G-READ target; the KN decision |
| **B2** 🚨 squared-up | Does squared-up % emerge from the two errors, or is a residual skill left, and whose? | Recompute squared-up per contact from the cache (EV ≥ 0.8 × (1.23 × bat speed + 0.23 × pitch speed)) and check it against the leaderboard (r ≥ 0.98). Nested models: bat speed → + spatial block (zone contact, miss distance, vertical where-error) → + temporal block (timing consistency, mean depth) → + plane block (attack-angle spread, ideal-AA %). R², each block's partial R², the residual's reliability, and its partial r with the spatial and temporal measures. Swing level: P(squared up \| contact) on a 2-D grid of the temporal error (\|depth residual\|) and the vertical where-error (\|LA − AA\|): the shape of the engine's two loss terms. | Cache 2024–26 | G-SQ (keep `bat.square`? whose?); Layer 1 shape of `lossOff` and `timeLoss` |
| **B3** 🚨 Raw Power | What does bat speed cost, across hitters and swing to swing? | Across batters: bat speed against whiff, zone contact, miss distance, squared-up, launch spread (attack angle held fixed). Within a batter: each swing's bat speed as a z-score against the batter's own, and P(whiff), miss distance, squared-up and exit speed given contact along it (the **effort slope**). Two strikes: the batter's bat-speed drop and accuracy gain, K % and ISO with two strikes (Session 68's two-strike flag). Bat speed's own ladder. Nothing feeds launch angle, pull or HR/FB directly (the restraint). | Cache | `SWING.effort`, `speedCost`, `barrelCost`, `twoStrike`; G-RP |
| **E2** the engine's Contact and Launch | Why does Contact barely move AVG or value in the owner's leagues (backlog items 2 and 12)? | In a generated league: Contact's and Launch's r with zone contact, whiff, K %, AVG, BABIP, wRC+, sweet-spot %, popup %, LA spread, with and without Raw Power held fixed (partial r); the same relations for MLB's own-stats from B1. | A5 engine cache | Whether it's physics or generation; the spec's Contact and Launch |
| **P2** movement structure | Is there a pitcher-level Ride / Break / Gyro factor? | Per pitch type, a league model of break and spin from velocity, arm angle and extension; each pitcher's residual per type; the cross-type correlation matrix of residuals (FF ride, SI run and sink, FC, SL sweep, CU drop, CH and FS drop and run) and of spin rate; its eigenvalues; year-to-year r of each per-pitch residual (Mastery's reliability); active spin by type (efficiency). | Cache, leaderboards | G-MOV (structure A or B); Mastery's size |
| **P3** arm slot | What is the slot worth beyond the movement it makes, and what does it cost? | The slot's distribution by hand, rarity (−log density); velocity and break quantiles given slot (generation's ceilings); platoon split (xwOBA, K−BB) same against opposite hand by slot bin; pitch-level whiff and run value against velocity, break, approach angle, movement-for-slot residual and rarity (rarity's coefficient); rarity × time through the order; SP against RP. | Cache, arm-angle leaderboard | G-SLOT; generation's joint distributions; the slot's place in the overall |
| **P4** command, location, Aim | How do pitchers locate, by class, count and situation, and does a zone tendency remain? | Attack-zone shares and outcomes (swing, whiff, xwOBA on contact) by class over full seasons (extends `real.attack`); location spread inside strike-intent counts by pitcher and class (the scatter proxy); zone % adjusted for mix and count per pitcher, regressed on walks, location spread and stuff (from X2) → residual reliability; adaptive-locating checks: zone % by count, by the batter's chase tercile, with runners on, after walks earlier in the game, and fastball height against its ride. | Cache | G-SCAT, G-AIM; Phase 2's `CPU.pitch` rules |
| **X2** the pitch model | Offline Stuff, Location and Pitching: does MLB show the orthogonality and repeatability the Parts expect? | Stuff: each pitch's expected run value (`delta_run_exp`) from its physics only (speed, break, extension, release height, arm angle, spin, speed and break gap from the pitcher's fastball), by type and handedness. Location: expected run value from location × count × type only. Pitching: both. Fitted on odd days, checked on even days; per pitcher: r(Stuff, Location), split-half, year-to-year; FanGraphs' Stuff+ / Location+ / Pitching+ as an outside benchmark if it can be fetched cleanly. | Cache, FanGraphs (benchmark only) | G-STUFF targets; the model P5, P6 and X1 reuse; the engine check in R2.5 |
| **B4** decisions and tendencies | `layOff` at Discipline × Vision; `GEN.aggLean`; the continuous spectra. | Chase on off-speed pitches off the plate in a 3 × 3 table of fastball chase (Discipline) by off-speed-minus-fastball chase (Vision), with log5 lift; corr(zone swing %, chase %) and corr(zone swing %, swing/take run value); percentile maps for Aggressiveness (zone swing %, first-pitch swing %) and Swing Path (attack angle; mean launch angle) and their reliability; attack angle's link to launch angle and pull. | Cache, leaderboards | G-LAY, G-AGG; the spectra's mapping |
| **P5** contact suppression and `shape` | Does a pitcher's contact quality against repeat after physics and location? Does ground-ball tilt? | xwOBA on contact and exit speed against, minus X2's expected, per pitcher: reliability. GB % against its physics-and-location expectation: reliability. | Cache, X2 | G-SOFT, G-SHAPE |
| **P6** velocity and separation | What does a mph do, and what is velocity worth? Does fastball speed make the other pitches better? | Same pitcher, season to season and **game to game**: change in velocity against change in whiff, K %, BB %, chase, exit speed, run value. Secondary pitches' whiff and run value against their own physics plus the pitcher's fastball speed that day and the speed gap. Perceived speed per foot of extension (`effective_speed` − `release_speed`). Velocity's run value in the multivariate cross-section. | Cache | G-VELO, G-SEP; `flightMs`'s size; velocity + put-away pair |
| **X1** mirroring matrix | Does each row of Part 2's matrix show up, in which gate, and how big? | Skills estimated on odd games; on even games, 3 × 3 tables for each matrix cell (pitcher attribute tercile × batter skill tercile) of the gate's outcome (Gate 1: chase and whiff on off-speed off the plate; Gate 2: zone swing, chase, BB; Gate 3: whiff, squared-up, exit speed, launch angle) with lift over log5 and bootstrap intervals. Verdict per cell: strong, moderate, additive only, or contradicted. Craftiness has no clean real proxy, so its two rows are marked "not testable in Phase 1" (H3's pitch-pair check is a first look). | Cache, B1, P1, X2 | G-MIRROR per cell; which gate each rating enters |
| **X3** the four missing factors | Swing plane, physical platoon, air density, the stretch. | (1) Four-seamers up and sinkers down: whiff and launch angle against VAA × the batter's attack angle. (2) Platoon split by pitch type and by break direction relative to the batter (moving in or away). (3) The same pitcher's break at Coors Field against that pitcher's other parks, against Magnus ∝ air density. (4) The same pitcher with runners on against bases empty: velocity, extension, release height, mix; fastball share with a fast runner on first (sprint speed joined by runner ID). | Cache, sprint leaderboard | G-VAA, G-PLAT, G-AIR, G-STRETCH |
| **X4** value ladder and synergy pairs | What is each skill worth, and does MLB show the five pairs' interactions? | Next season's run value per PA (batters) and per batter faced (pitchers) on this season's standardized skills: runs per SD → runs a team-game per +10 points; the same regressions with each pair's interaction term (velocity × command, velocity × best secondary's whiff, recognition × discipline proxies, contact × bat speed; speed × baserunning from the baserunning leaderboard), its share of the two main effects at +1 SD both, against the engine's 25 % at 80/80. | Leaderboards, cache, B1, P1 | Tiers and the value floor; G-SYN per pair |
| **H1** variance ladder | At which horizons does MLB show more spread than chance, and more than the engine? | For each horizon (pitch, PA, half-inning, 2–3 innings, game, month, season) and unit (pitcher: CSW %, whiff %, xwOBA against, runs; batter: xwOBA, K %): observed variance against the variance expected from each player's season rates (parametric resampling of the unit's own pitches or PAs); the excess as a share (ICC); runs per half-inning distribution (P(0), P(3+), variance). Same code on MLB 2025 and the engine. | Cache, A5 | G-HZN; Layer 3 targets |
| **H2** Condition and Form | Is there a game-day state, a slower form wave, or both? | Pitchers: each game's fastball speed, zone %, whiff residual against the pitcher's season, rest days and pitch count; the autocorrelation at lags 1–20 starts against a shuffle null (games shuffled within the player-season); one exponential decay against two (fitted to the autocorrelation function, ΔBIC); whether the day's velocity residual predicts that day's results. Hitters: bat speed and xwOBA residuals at lags 1–30 games and by month. Adjacent innings in the same game against non-adjacent innings in the same game against different games (inning momentum, or just the day's state?). Per-game independent noise doesn't enter autocovariances at lag ≥ 1, so those estimate the state directly. | Cache | G-COND, G-FORM; Condition's size and decay |
| **H3** the order, fatigue, adaptation | How much is times-through-the-order and how much is pitch count? Do hitters adapt across games? | PA outcomes against log5 expectation + time-through-the-order dummies + a pitch-count spline + "this batter has faced this pitcher today" (the same model on the engine: `PITCH.familiar` against `fade`); rarity × order (with P3). Across games: a batter's PAs against a pitcher already faced earlier this season (0, 1–2, 3+), a starter's second and third start against the same team, and first-season pitchers' first half against second half relative to full-season rates, against veterans' (survivors only; reported as an upper bound). Debut dates from MLB's Stats API. Pitch pairs (descriptive, no gate): a pitch's whiff and chase after a different pitch with a matching early path (the tunnel proxy, from release point and the first 20 ft) against after a same-type pitch. | Cache, MLB Stats API | G-TTO, G-ADAPT; Craftiness's first evidence |
| **H4** confirmation | Do the gates that passed in 2025 replicate? | The same code on 2026; a verdict stands only with the same sign and class. | Cache 2026 | Every gate's final verdict |

### 4.4 The gates (pre-registered; Claude's defaults, editable until wave 1 runs)
- **A repeatable skill:** split-half (Spearman–Brown) ≥ 0.40 **and** year-to-year r ≥ 0.30, n ≥ 150, interval's lower end > 0.15.
- **A residual that needs its own hook:** residual reliability ≥ 0.25 (lower end > 0.10) **and** material: ±1 SD of the residual worth ≥ 2 runs per 600 PA (batters) or ≥ 0.10 runs per 9 innings (pitchers).
- **A real interaction:** lift's interval excludes 1 in 2025, |lift − 1| ≥ 0.05, the same sign in 2026.
- **A horizon needs a mechanism:** MLB's excess share exceeds the engine's by ≥ 0.02 (absolute), and the autocorrelation beats the shuffle null at p < 0.01 in 2025 and again in 2026.
- **Form is distinct from Condition:** two decay rates beat one by ΔBIC ≥ 10 in both seasons, and the slow part's SD is ≥ 25 % of the fast part's.
- **Opposition adaptation is worth building:** ≥ 0.010 xwOBA per meeting tier (or the rookies-minus-veterans gap ≥ 0.010) after the controls, replicated.

| Gate | Question | Packet |
|---|---|---|
| G-SQ | Squared-up: emerges, or a residual skill (owned by Timing or Contact)? | B2 |
| G-RP | Raw Power's costs: are the effort, accuracy and barrel costs MLB's size? | B3 |
| G-READ | The pitcher-to-pitcher spread Gate 1 must reproduce without Deception | P1, X2 |
| G-MOV | Movement structure A or B | P2 |
| G-SLOT | Rarity's value beyond the physics; faster decay through the order; SP against RP | P3, H3 |
| G-SCAT | Scatter ratios by class (`brk > off > fb`) | P4 |
| G-AIM | A hidden zone-intent scalar needed? | P4 |
| G-STUFF | Stuff / Location orthogonality and repeatability (targets for the engine) | X2 |
| G-SOFT | Contact suppression residual: keep (where) or emerge | P5 |
| G-SHAPE | Retire `shape` (ground-ball tilt emerges from break and approach angle)? | P5 |
| G-VELO | Velocity's per-mph effects (within) and worth (across): the tier | P6, X4 |
| G-SEP | Speed separation: does fastball speed help the other pitches beyond their own physics? | P6 |
| G-SYN | Each synergy pair: keep (resize) or retire | X4 |
| G-LAY | `layOff` at the Discipline × Vision interaction | B4 |
| G-AGG | `GEN.aggLean`'s sign and size | B4 |
| G-MIRROR | Each cell of the mirroring matrix | X1 |
| G-VAA, G-PLAT, G-AIR, G-STRETCH | The four missing factors: build, light hook, or skip | X3 |
| G-HZN | Inning and 2–3-inning clustering beyond the engine | H1, H2 |
| G-TTO | The order effect against fatigue (refit `PITCH.familiar` and `fade`) | H3 |
| G-COND, G-FORM | A game-day state; a distinct form wave | H2 |
| G-ADAPT | In-season opposition adaptation | H3 |
| G-KN | Any knuckleball sample to calibrate on | P1 |

---

## 5. Question 2: data sources (Savant first)

| Source | What | Why | Status |
|---|---|---|---|
| **Savant Statcast search, pitch level, one request per day, 2024–2026 regular season** | Every column, including bat tracking 2.0, arm angle, contact point, miss distance, the order, rest days, run value per pitch | Nearly every audit | Columns verified on one day of each season (Dec 10). About 205 dates a season (empty days are fine), 3 s apart: about 30 minutes of requests, about 1.7 GB raw. |
| **Savant leaderboards already in `realdata.js`** | Custom batter and pitcher, bat tracking, sprint, arm strength, OAA, framing, pop time, pitch arsenal, movement, exit speed, outfield jump, swing/take, baserunning | Year-to-year and ladders | Wired; reused through `sources`. |
| **Savant leaderboards to add** | Pitcher arm angles (`/leaderboard/pitcher-arm-angles`, verified: `ball_angle`, release and shoulder positions); active spin by type (URL confirmed in A2); bat tracking per season (verified columns) | P2, P3 | A2's smoke test confirms each. |
| **FanGraphs** (a real gap) | Stuff+, Location+, Pitching+ by pitcher-season | Outside benchmark for X2 only | Access method confirmed in A2; if it can't be fetched cleanly, X2 runs on its own model (the primary check anyway). |
| **MLB Stats API** (`statsapi.mlb.com`, MLB's own public API; a real gap) | Each player's MLB debut date | H3's first-season pitchers | Confirmed in A2. |
| **Baseball-Reference** | Nothing new needed (existing hit-batter and standard pitching pages stay) | — | — |
| **Constants** | Park elevations (Coors Field for X3; the repo's parks for the engine) | X3 | — |

Rules: raw downloads and the cache stay **outside the repo** (a scratch folder, or a GitHub Actions artifact); only nameless summaries (JSON numbers) and briefs are committed; Savant 3 s apart as today; no player names or per-player rows in anything committed.

---

## 6. Question 3: the seven horizons

| Horizon | Verdict | Why | Where it calibrates |
|---|---|---|---|
| **Pitch** | Distinct, primary | Count transitions, location and outcome per pitch: the three gates live here. | Layers 1–2 |
| **PA** | Distinct, primary | Outcome rates by count and matchup; log5 and the mirroring lifts. | Layer 2 (`value.js`) |
| **Half-inning** | Validation only | Run clustering in an inning is what a PA-by-PA model already produces from base-out states; compare MLB's and the engine's runs per half-inning. Build nothing unless H1 shows a gap the engine can't explain. | Layer 3 check |
| **2–3 innings** | Validation only; folded into the game | The live question is whether adjacent innings share more than the same game's other innings. If not (H2's adjacency test), "short streaks" are the day's state plus fatigue and the order, which other layers own. | Layer 3 check |
| **Game** | Distinct | The pitcher's day: fastball speed and command move from game to game with little noise, so a game-day state (Condition) can be measured directly; also the order and fatigue. | Layer 3; Phase 3's Condition |
| **Month** | Gate only | Form exists as its own thing only if a second, slower decay beats one (G-FORM), in both seasons. Otherwise the month is Condition plus luck. | Phase 3 (maybe) |
| **Season** | Distinct, primary | True ratings, the spread of results (`eraspread.js`), year-to-year r, value per SD. | Layer 3 |

So: four horizons give their own constraints (pitch, PA, game, season), two are checks (half-inning, 2–3 innings) and one is a gate (month). This matches Part 3's evidence gate; the change is that the checks compare MLB **with the engine**, not with an idealized "no streaks" model, since the engine already has fatigue, the order and base-out play.

---

## 7. Question 4: the pipeline

**One CLI, one cache, the same code on MLB and the engine.**

```
node tools/audit.js urls  --set=sc2025 --dir=$RAW      # file<TAB>url lines; a shell loop fetches (Node needs no network, as realdata.js)
node tools/audit.js smoke $RAW                          # checks each source's columns and rows → docs/overhaul/briefs/A2-smoke.md
node tools/audit.js reduce $RAW $CACHE                  # raw day files → monthly .tsv.gz + manifest.json (nameless, typed, derived columns)
node tools/audit.js engine-cache --seasons=4 --seed=7 --out=$ECACHE   # seeded seasons' logs → the same columns
node tools/audit.js run B2 --cache=$CACHE [--engine=$ECACHE]          # one analysis → tools/lib/audit/out/B2.json + docs/overhaul/briefs/B2.md
node tools/audit.js check                               # every JSON against the schema; no names; numbers finite
node tools/audit.js ledger                              # every gate → docs/overhaul/ledger.md + tools/lib/audit/ledger.json
```

- **Reduce once.** Raw pitch files are about 690 bytes a pitch. The reducer streams each day, keeps about 45 columns, drops every text and name field (`player_name`, `des`, `umpire`, `sv_id` and the like), sorts by game, at-bat and pitch number, and adds derived columns: induced vertical and arm-side horizontal break in inches, VAA and HAA (from `vy0`, `vz0`, `vx0`, `ay`, `az`, `ax` at the front of the plate), the attack zone (as `realbuild.js` reads it), the pitcher's pitch count in the game, times through the order, swing / whiff / contact flags, the count code. Output: `pitches-YYYY-MM.tsv.gz` per month plus `manifest.json` (rows per day, columns, SHA-256 per file, the code's commit).
- **A player-season table, built once.** `run tables` aggregates the cache into per-player-season and per-player-half (alternate games) tables that most analyses read, so no packet re-scans 2 million pitches for the basics.
- **The engine writes the same cache** from its game logs (the `pitch` and `pa` events already carry pitcher, batter, type, speed, location, count, result, timing, bat speed, exit speed, launch angle and spray). MLB-only columns stay empty. So "engine now" is free in every brief, and Phase 2's Layer 3 re-runs the same packets on the new engine.
- **Shared code instead of copies.** `tools/lib/stats.js` and `tools/lib/csv.js` (moved out of `realskills.js`, which then requires them); `tools/lib/audit/` for sources (re-using `realdata.js`'s URL builders), the cache reader, zones, the report writer and the schema check; one file per analysis (`tools/lib/audit/<id>.js`). `realdata.js` keeps building `real.js` (the targets the calibration tools read).
- **Deterministic and checkable.** Every resample uses `B3.rng` with the seed written in the output; the output records the cache manifest's hash and the commit; the same inputs give byte-identical JSON.
- **Cheap to repeat.** Each `run` streams one season in a few minutes on one process (the budget is 10 minutes); the heavy part (the fetch) happens once, outside chat: GitHub Actions (a manual workflow that uploads the cache as an artifact) or the owner's computer; this cloud container also reached Savant on Dec 10, so a cloud session could run it in the background.
- **Parity checks guard the pipeline:** B1 and P1 reproduce Session 11's residual year-to-year table within ±0.03; A4's cache reproduces `real.attack`'s zone shares on its 12 days within 0.1 point; A5's engine cache reproduces `seasontest.js`'s league line for the same seed.

---

## 8. Question 5: the output format

### 8.1 JSON (one file per packet: `tools/lib/audit/out/<packet>.json`, schema `b3-audit/1`)
```json
{
  "schema": "b3-audit/1",
  "packet": "B2",
  "title": "Squared-up decomposition",
  "built": "2026-12-11",
  "code": { "commit": "abc1234", "command": "node tools/audit.js run B2 --cache=..." },
  "inputs": { "sets": ["sc2024", "sc2025", "sc2026"], "manifest": "sha256:…", "seed": 20261210 },
  "populations": [
    { "id": "bat25", "unit": "batter-season", "filter": "2025, 300+ competitive swings", "n": 0 }
  ],
  "metrics": {
    "sq_contact": {
      "def": "squared-up % per bat contact: EV >= 0.8 x (1.23 x bat speed + 0.23 x pitch speed)",
      "unit": "%", "pop": "bat25",
      "dist": { "mean": 0, "sd": 0, "p": { "5": 0, "25": 0, "50": 0, "75": 0, "95": 0 } },
      "rel": {
        "half": { "r": 0, "sb": 0, "n": 0, "ci": [0, 0] },
        "y2y": [ { "from": 2024, "to": 2025, "r": 0, "n": 0, "ci": [0, 0] } ]
      },
      "engine": null
    }
  },
  "relations": [
    { "id": "m3", "y": "sq_contact", "x": ["bat_speed", "zone_contact", "timing_sd"], "method": "ols, standardized",
      "coef": [ { "x": "bat_speed", "b": 0, "se": 0 } ], "r2": 0, "partial_r2": { "spatial": 0, "temporal": 0 }, "n": 0,
      "resid": { "half": { "sb": 0, "ci": [0, 0] }, "y2y": [] } }
  ],
  "tables": [
    { "id": "sq_by_errors", "cell": "P(squared up | contact)",
      "rows": { "label": "|depth residual|, in", "edges": [0, 1, 2, 4, 8] },
      "cols": { "label": "|LA - attack angle|, deg", "edges": [0, 5, 10, 20, 40] },
      "values": [[0]], "n": [[0]] }
  ],
  "targets": [
    { "id": "L1.timing.depth_sd", "layer": 1, "rating": "timing", "kind": "ladder",
      "stat": "contact-depth residual SD, in", "p": { "5": 0, "50": 0, "95": 0 } }
  ],
  "gates": [
    { "id": "G-SQ", "question": "Does a squared-up residual skill remain, and whose is it?",
      "rule": "residual SB >= 0.25, lower CI > 0.10, and >= 2 runs per 600 PA at 1 SD",
      "value": 0, "ci": [0, 0], "season": 2025, "verdict": "pass | fail | inconclusive",
      "replicated": null, "consequence": "pass: bat.square stays, on Timing or Contact per partial r; fail: it emerges" }
  ],
  "notes": []
}
```
- `targets` is what Phase 2 reads: ladders (percentiles), slopes (`{ "per": "mph", "value", "ci" }`) and tables, each tagged with its layer and the rating or hook it calibrates.
- `engine` (inside a metric) holds the same shape measured on the engine cache, when the packet ran with `--engine`.
- `check` refuses: missing keys, non-finite numbers, a key named like `name` or `player`, any array of per-player rows, a gate without a rule, an estimate without `n`.

### 8.2 The brief (one page, `docs/overhaul/briefs/<packet>.md`)
```
# B2 · Squared-up decomposition
Packet B2 · built 2026-12-11 · commit abc1234 · manifest sha256:3f2a… · seed 20261210 · runtime 3 min

**Answer.** One to three lines: each gate's verdict in words.

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|

| Key number | MLB | Engine now | Note |
|---|---|---|---|

**What it changes in Phase 2.** Bullets naming the rating, hook or target (e.g. "`bat.square` stays on Timing, table refit to …").
**Caveats.** Bullets (samples, proxies, survivorship).
**Reproduce.** The exact commands.
```

### 8.3 The ledger
`node tools/audit.js ledger` reads every JSON and writes `docs/overhaul/ledger.md` (and `tools/lib/audit/ledger.json`): one row per gate with its rule, 2025 value, 2026 value, verdict and its consumer in Phase 2 (step and hook). The architect writes `spec.md` from the ledger; nothing in the spec may rest on a gate marked "inconclusive" without saying so.

---

## 9. For the owner

**Needs the owner (not blocking Phase 1; listed, not asked, per the working rules):** *All four decided: items 1–3 the owner said yes as recommended (Dec 10); item 4 at the spec sign-off (Dec 11, synergy pairs retired, zone intent hidden). Milestone R is in `docs/plan.md`'s roadmap (Docs version 270).*
1. **The roadmap:** add milestone R (Phases 1–2) before M4, as the Parts' "pre-M4 schema reset" implies? Phase 3 right after it or at M4's re-plan checkpoint? *Recommendation: yes; Phase 3 at M4's checkpoint.*
2. **Session 68's layers:** the overhaul supersedes C1 (the Guess → Part 3's soft predictability, built in Gate 1) and C3 (Delivery → Arm Slot, Extension, approach angles), and C2 (the Book) becomes Phase 3's gated Opposition Adaptation; C4–C8 stay on hold. *Recommendation: yes.*
3. **The knuckleball:** park it (a reserved type code, no flight physics) instead of building it in Phase 2? *Recommendation: park, unless P1 finds a real sample.*
4. **Retiring synergy pairs** (an earlier owner's choice, note 1) and **a hidden zone-intent number** replacing Aim, if the gates say so: decided at the spec sign-off.

**Decided after Wave 1 (Dec 11):**
- **Squaring up moves from Timing to Contact** (owner's choice, Dec 11, replacing Session 11's "Timing owns squaring up"). B2: G-SQ passes (the residual is a skill, so `bat.square` stays), and its owner by the packet's rule is Contact (unique partial R², spatial 0.16 / 0.24 / 0.20 against temporal 0.01 / 0.03 / 0.00 over 2024 / 25 / 26). Phase 2's R2.2 builds it; `DESIGN.md` 10 changes then.
- **The knuckleball** (item 3 above): P1 finds no sample to calibrate on (5 pitcher-seasons at 10 %+, 1,506 pitches in three seasons), so the recommendation stands: park it.

**Decided after Wave 2 (Dec 11):**
- **Swing Path: Lift is slightly better** (owner's choice, Dec 11, replacing Session 11's "value-neutral alone"). B4: a higher launch angle is worth about +3.8 runs per 600 PA per SD within bat-speed and sprint terciles, with no payoff pattern by power or speed (n 1,107 batter-seasons). Sized to MLB, no more (about 0.4 wins per SD); Lift keeps its real costs (whiffs, popups) so M6's Launch-driven drift can't make every hitter Lift; Swing Path then counts in the overall. X4 adds a within-hitter check (hitters who changed their attack angle between seasons); if it shows a smaller edge, the size shrinks to it (Claude's default).
- **Pitch shape stays as a hidden leftover tilt that carries value** (owner's choice, Dec 11, replacing Session 5's "a shape is value-neutral"). P5: break and approach angle explain about 74 % of a pitcher's ground-ball %; the rest is a stable style (split-half 0.48, true SD about 2.8 GB points) whose value is small and uncertain (about −0.04 to −0.14 runs per 9 per SD). Shape covers only that leftover, sized to MLB. It mirrors Lift (lift is good for hitters, so grounders are good for pitchers).
- **The pitch-type guardrail** (Claude's default, from the owner's Baseball1 worry that four-seamers became the worst pitch): R2.5's Layer 3 must match MLB's run value per 100 pitches by pitch type (X2's tables) and the run values of ground balls, line drives, fly balls and popups, each within a band set before the run. A pitch type outside its band fails calibration (a stop, not a note). X3's VAA × attack-angle test (four-seamers up) feeds it.

**Decided at the spec sign-off (Dec 11; owner's choices, all as the architect recommended; details in `docs/overhaul/spec.md` section 6):**
- **Timing merges into Contact, renamed Barrel** (Barrel + Launch roll up into Bat Control); a small hidden early/late spread per hitter stays for texture, not counted in the overall.
- **The five synergy pairs are retired** (G-SYN 0 of 5).
- **Command's weight about 0.08 per +10** (tier C), checked by R2.5, not set.
- **The value floor: 0.05 per +10** for every stored, counted rating.
- **The generation's rating links (`GEN.hitLinks`) cut to MLB's size** (replacing Session 31's choice).
- **Movement = Spin (pitcher-level) + per-pitch Mastery**, Ride / Break / Gyro as each pitch's derived shape; **Arm Slot has no rarity or role premium** (its worth comes through its physics). Both replace locked Part 2 items.
- **Phase 3 shrinks** to an optional cosmetic speed state (no Form, no inning momentum, no opposition adaptation).

**Claude's defaults made in this session:**
- All three seasons pulled pitch by pitch (not 2025 alone): the columns exist in all three, and year-to-year r of pitch-level measures needs two seasons.
- 2026 used as the confirmation season (it is complete), so no gate rests on one season's luck.
- Split-half reliability inside 2025 as the main skill test, year-to-year r beside it.
- Pre-registered gate thresholds (section 4.4).
- One CLI (`tools/audit.js`) with a reduced cache, instead of more modes in `realdata.js`.
- The engine writes the same cache, so every brief shows MLB and the engine side by side.
- E2 (the engine's Contact and Launch, backlog items 2 and 12) added to Phase 1.
- The offline pitch model is our own transparent one; FanGraphs' numbers only as a benchmark.
- MLB's Stats API for debut dates.
- 25 packets in 6 waves, with architect checkpoints after waves 0, 1, 3 and 5.
- Files under `docs/overhaul/` and `tools/lib/audit/`; the Parts copied in verbatim.
