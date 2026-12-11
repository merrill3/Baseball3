# Ratings overhaul, Phase 1: the Neon task packets

Written by the architect session of Dec 10, 2026, from `phase1-plan.md` (read its sections 4.1, 4.4, 7 and 8 with any packet). Run the packets **in order, one per chat**; a packet may start only when the packets it depends on are committed. Every choice here is Claude's default unless marked otherwise.

**Who runs them** (owner's choice, Dec 11): the packets planned for Neon run as Claude Code sessions on Sonnet (medium effort), started by the architect session, each on its own branch; the architect reviews each brief and merges it into the overhaul branch. A session downloads the cache from the Release `audit-cache-v1` (`runbook.md`, "Getting the cache").

## How to run any packet (read once per chat)

1. **Read first:** `CLAUDE.md` (the hard rules), `docs/overhaul/part1-charter.md`, `docs/overhaul/phase1-plan.md` sections 4.1, 4.4, 7 and 8, then the packet.
2. **One job.** Do only what the packet says. If something else looks wrong, write it under "Caveats" in the brief; don't fix it.
3. **Code rules:** plain Node, no npm packages, `'use strict'`, no network inside Node (the shell fetches with `curl`, as `tools/realdata.js` does), every random draw from `B3.rng` (load the core with `require('./lib/load').loadCore()`; pass the generator into `tools/lib/stats.js` functions), no `Math.random`.
4. **Data rules:** raw downloads and caches live outside the repo (paths come in as arguments, e.g. `$RAW`, `$CACHE`, `$ECACHE`). Commit only nameless summaries: no player names, no player IDs, no per-player rows.
5. **Outputs:** the packet's JSON in `tools/lib/audit/out/<packet>.json` (schema `b3-audit/1`, plan section 8.1) and its brief in `docs/overhaul/briefs/<packet>.md` (template, plan section 8.2). Run `node tools/audit.js check` once it exists (from A3).
6. **Gates are frozen.** Use the rules in plan section 4.4 and the packet. Never change a threshold; if one looks wrong, say so in the brief.
7. **Stop rule.** If a required column is missing, a parity check fails, or a number is absurd, stop: write what you found in the brief, commit, push, and end the chat.
8. **Budget.** About 300 lines of new code at most, and a `run` under 10 minutes on one season. If it won't fit, stop and report how you would split it.
9. **Git:** work on your session's branch; commit and push at the end (and midway if long). Never merge to `main`. Label each small decision "Claude's default" in the brief.
10. **Every packet ends with:** `node tools/test.js` printing `all tests passed`.

---

## Wave 0 · Plumbing

### A1 · The shared statistics library
- **Depends on:** nothing.
- **Job:** move the CSV reader and the statistics out of `tools/realskills.js` into shared files, add what later packets need, and test it.
- **Change only:** `tools/lib/csv.js` (new), `tools/lib/stats.js` (new), `tools/realskills.js` (requires them; its output unchanged), `tools/tests/stats.test.js` (new).
- **Functions:** `csv.rows(file)` and a streaming line reader; `stats`: mean, sd, weighted mean, quantiles, Pearson and Spearman r, partial r, OLS with standard errors and R², ridge, ridge logistic (IRLS), split-half with Spearman–Brown, the year-to-year join, bootstrap interval (takes a `B3.rng`), permutation p-value (takes a `B3.rng`), autocorrelation by lag with a shuffle null, disattenuated r, log5 (odds-ratio form), a binned 2-D table with counts and intervals.
- **Accept when:** tests check known answers (r of fixed vectors, OLS on an exact line, Spearman–Brown of 0.5 = 0.667, a logistic fit on `B3.rng`-made data recovering its slope within 10%, a bootstrap repeated with the same seed giving the same interval); `node tools/realskills.js` with no argument prints its usage line as before.
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### A2 · The audit CLI, the source registry, and the smoke test
- **Depends on:** A1.
- **Job:** `tools/audit.js` with two subcommands, `urls` and `smoke`, and the source registry.
- **Change only:** `tools/audit.js` (new), `tools/lib/audit/sources.js` (new), `docs/overhaul/briefs/A2-smoke.md` (new).
- **Sets:** `sc2024`, `sc2025`, `sc2026` (Statcast search, pitch level, one URL per date from Mar 15 to Oct 5, as `realdata.js` `attackSources` builds them; empty days are fine); `lb` (reuse `require('./realdata').sources`, plus the pitcher arm-angle leaderboard `/leaderboard/pitcher-arm-angles?…&season=Y&…&csv=true`, the active-spin leaderboard by year, and the bat-tracking leaderboard by season); `fg` (FanGraphs Stuff+ / Location+ / Pitching+ by pitcher-season); `mlbapi` (MLB Stats API players by season, with debut dates); `smoke` (one file of every kind).
- **`urls --set=S --dir=D`** prints `file<TAB>url` lines (fetch with the shell loop in `realdata.js`'s header, 3 s apart).
- **`smoke D`** reads the smoke files and writes the brief: per source, rows, columns found, and the required columns present or missing. Required at pitch level (checked present on Dec 10 for one day of each season): `game_pk game_date at_bat_number pitch_number inning inning_topbot batter pitcher stand p_throws balls strikes outs_when_up on_1b on_2b on_3b pitch_type release_speed effective_speed release_extension release_pos_x release_pos_z arm_angle release_spin_rate spin_axis pfx_x pfx_z plate_x plate_z sz_top sz_bot vx0 vy0 vz0 ax ay az description type bb_type events launch_speed launch_angle hc_x hc_y estimated_woba_using_speedangle woba_value woba_denom delta_run_exp bat_speed swing_length miss_distance attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches n_thruorder_pitcher n_priorpa_thisgame_player_at_bat pitcher_days_since_prev_game batter_days_since_prev_game home_team age_pit age_bat`.
- **Accept when:** the brief lists every source; any missing required column is named (that is a stop); the FanGraphs and MLB API lines say "usable" or "not usable, why".
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### A3 · The reducer, the cache, and the report writer
- **Depends on:** A2.
- **Job:** `audit reduce RAW CACHE`, the cache reader, the JSON and brief writer, and `audit check`.
- **Change only:** `tools/audit.js`, `tools/lib/audit/reduce.js`, `tools/lib/audit/cache.js`, `tools/lib/audit/zones.js`, `tools/lib/audit/report.js` (all new except `audit.js`), `tools/tests/audit.test.js`, `tools/tests/fixtures/audit/` (a made-up CSV of 3 short games, invented IDs), `docs/overhaul/briefs/A3-reduce.md`.
- **Reduce:** stream each day's CSV; keep the required columns minus every text and name field; sort by `game_pk`, `at_bat_number`, `pitch_number`; add derived columns: induced vertical break and arm-side horizontal break in inches (`pfx_z × 12`, `pfx_x × 12` mirrored for left-handers), VAA and HAA at the front of the plate from `vy0 vz0 vx0 ay az ax`, the attack zone (heart, shadowIn, shadowOut, chase, waste, as `tools/lib/realbuild.js` `attackOnly` reads them), the pitcher's pitch count in the game before this pitch, swing / whiff / contact / foul / in-play flags, the count code; write `pitches-YYYY-MM.tsv.gz` (Node's `zlib`) and `manifest.json` (rows per day, columns, SHA-256 per file, git commit).
- **Report:** `report.write(packet, obj, briefText)` writes both outputs; `audit check` validates every JSON in `tools/lib/audit/out/` (required keys, finite numbers, no `name` / `player` keys, no per-player arrays, every gate has a rule, every estimate has `n`).
- **Accept when:** the fixture reduces to the expected rows and derived values (VAA checked against a hand calculation, zones, pitch counts); the reader round-trips; the smoke day reduces with bytes per pitch raw against cache in the brief.
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### A4 · The full fetch and reduce (the runbook; run outside chat)
- **Depends on:** A3.
- **Job:** write the runbook and the optional Actions workflow; the owner (or a background session) runs it; the chat only commits the manifests and the brief.
- **Change only:** `docs/overhaul/runbook.md` (new), `.github/workflows/audit-fetch.yml` (new; manual dispatch only: checkout, Node, `urls` for one set, the curl loop 3 s apart with up to 4 retries, `reduce`, upload the cache as an artifact; it never commits), `tools/lib/audit/manifest-sc2024.json`, `-sc2025.json`, `-sc2026.json` and `-lb.json` (copied from the runs), `docs/overhaul/briefs/A4-fetch.md`.
- **Accept when:** each season's manifest has about 185–195 non-empty days and about 700,000–730,000 pitches; the 12 attack days in the cache give `real.attack`'s zone shares within 0.1 point (`tools/lib/real.js`); the brief records where the cache lives.
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### A5 · The engine's own cache
- **Depends on:** A3.
- **Job:** `audit engine-cache --seasons=N --seed=S --out=ECACHE`: play seeded seasons of a generated league and write each game's pitches in the cache's columns.
- **Change only:** `tools/audit.js`, `tools/lib/audit/engine.js` (new), `docs/overhaul/briefs/A5-engine.md`.
- **How:** load the core with `loadCore()`; in that sandbox only, wrap the game function the season calls so each finished game's `g.log` is captured before it is dropped (no core file changes); map `pitch` events (`p b t v x z c r tm bat ev la sp`, with inning and half) to the cache's columns (results `S F X B C H` → Statcast descriptions; hands from the players; pitch count and times through the order counted in order); the PA outcome from the `pa` events. MLB-only columns stay empty.
- **Accept when:** for the same seed, the cache's league runs, K % and BB % equal `node tools/seasontest.js --seed=S`'s league line; one season exports in under 2 minutes; the brief states the columns the engine fills.
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

---

## Wave 1 · Censuses and the priority flags

Every wave-1-and-later packet adds `tools/lib/audit/<id>.js` (the analysis, run by `node tools/audit.js run <ID> --cache=$CACHE [--engine=$ECACHE]`), its JSON and its brief, and may add one small test of its own math on made-up data. Nothing else.

### B1 · The batter census (with the parity check)
- **Depends on:** A4, A5.
- **Job:** first `run tables` (the per-player-season and per-player-half tables every later packet reads, kept in the cache folder, not committed); then every batter measure in plan section 4.3's B1 row: distribution, split-half, year-to-year (2024→25, 2025→26), residual reliability, the correlation matrix raw and disattenuated; engine values where the engine has the measure.
- **Parity:** with Session 11's filters (2024→2025, 250+ PA and 300+ tracked swings) the residual year-to-year r reproduce `DESIGN.md` 10.3's table within ±0.03 (zone contact 0.71, off-speed whiff 0.65, off-speed chase minus fastball chase 0.64, chase 0.84, bat speed 0.80, squared-up 0.55, launch angle 0.78, pull 0.53, sweet spot 0.40). A miss is a stop.
- **Targets:** Layer 1 ladders (p5–p95) for each measure that is a candidate own-stat.
- **Also (Claude's default, the owner's question of Dec 11, from the `lb` leaderboards):** for outfielders, how much of outs above average sprint speed explains against the jump's parts (reaction, burst, route): r and partial r with n, for each season. It sets the Speed / Range split in the fielding chase (`ball.js`, `fieldSpeed` and `route`).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### P1 · The pitcher census
- **Depends on:** B1 (its tables).
- **Job:** every pitcher measure in plan section 4.3's P1 row, the same statistics; the pitcher half of the Session 11 parity check (fastball speed 0.88, off-speed whiff 0.54, chase against 0.50, walk % 0.50, zone % 0.72, meatball % 0.29, exit speed against 0.51; ±0.03); the count of knuckleballs and pitchers who throw 10 %+ of them, per season (G-KN); the pitcher-to-pitcher spread of off-speed chase minus fastball chase *against* (G-READ's first target). Also, for starters (Claude's default, from the owner's note of Dec 11, backlog item 14): the arsenal size (types thrown 5 %+ of the time) as a distribution, the top pitch's share and the fastballs' share (FF + SI + FC) as ladders, and the share of starters whose top pitch is not a fastball; engine values from A5's cache beside them; and why a starter throws the fastball more or less (Claude's default, the owner's note of Dec 11): the fastball share by count (0-0, the three-ball counts, the two-strike counts), and each starter's fastball share against that pitcher's fastball velocity and ride (induced vertical break) as a slope with an interval; also, for a later talk with the owner (nothing decided), the fastball share by the game's pitch count (bins of 15) and against the same game's fastball velocity drop from the pitcher's first 15 pitches (paired inside each pitcher: does a tiring hard thrower lean on breaking and off-speed pitches?). Every cell carries its n.
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### B2 · 🚨 Squared-up decomposition (LOUD FLAG #1)
- **Depends on:** B1.
- **Job:** plan section 4.3's B2 row. Recompute squared-up per contact from the pitches (check r ≥ 0.98 against the leaderboard's per batter); the nested models (bat speed → + spatial → + temporal → + plane) with each block's partial R²; the residual's split-half and year-to-year; the residual's partial r with the spatial and the temporal measures; the swing-level grid of P(squared up | contact) by |contact-depth residual| and |launch angle − attack angle|.
- **Gate G-SQ** (plan 4.4, "a residual that needs its own hook"). Consequence written in the brief: pass → `bat.square` stays, owned by Timing if the residual's partial r with the temporal block is larger, by Contact if the spatial; fail → squared-up emerges from the two errors and `bat.square` goes.
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### B3 · 🚨 The Raw Power trade-off (LOUD FLAG #2)
- **Depends on:** B1.
- **Job:** plan section 4.3's B3 row: across batters (bat speed against whiff, zone contact, miss distance, squared-up, launch spread, with attack angle held fixed); within a batter (the swing's bat-speed z-score against the batter's own mean and SD; competitive swings only, as Savant defines them) the slopes of P(whiff), miss distance, squared-up and exit speed on contact; two strikes (the batter's bat-speed drop, the accuracy gain, K % and ISO with two strikes).
- **The restraint (Part 2, LOUD FLAG #2):** report nothing that would feed launch angle, pull, HR per fly ball or squared-up from bat speed outside the collision formula; swing length is described, never proposed as a rating.
- **Gate G-RP:** the engine's `SWING.effort`, `speedCost`, `barrelCost` and `twoStrike` against MLB's slopes, each "inside the interval" or not (engine values from A5's cache or `tools/lib/value.js` sweeps already in `DESIGN.md`; say which).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### E2 · The engine's Contact and Launch (backlog items 2 and 12)
- **Depends on:** A5, B1.
- **Job:** on the engine cache of a generated league (each player's ratings joined from the league the exporter made), Contact's and Launch's r with zone contact, whiff, K %, AVG, BABIP, wRC+, sweet-spot %, popup % and LA spread, raw and with Raw Power held fixed (partial r); beside them, MLB's own-stat relations from B1 (zone contact with wOBA, and so on). Say plainly whether the weak link comes from the physics (the ratings barely move their own stats), from the value chain (own stats barely move runs) or from generation (the −0.3 Raw Power link).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

**Checkpoint:** the architect reads the wave 0–1 briefs and may adjust wave 2 before it starts.

---

## Wave 2 · Structure

### P2 · Movement structure (Ride / Break / Gyro)
- **Depends on:** P1.
- **Job:** plan section 4.3's P2 row: per type, a league model of break and spin from velocity, arm angle and extension; each pitcher's residuals per type (100+ pitches of the type); the cross-type correlation matrix of residuals and of spin rate, with its eigenvalues; each per-pitch residual's year-to-year r (Mastery's reliability); active spin by type from the leaderboard.
- **Gate G-MOV:** structure A if, inside Part 2's groups (Ride: FF; Break: SL, CU, FC glove-side and CU drop; Gyro: SI, CH, FS drop and run), the median cross-type residual |r| ≥ 0.30 and the pitcher-level factors explain ≥ 30 % of the per-pitch residual variance; otherwise structure B (plan section 2, item 3).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### P3 · Arm slot
- **Depends on:** P1, P2.
- **Job:** plan section 4.3's P3 row: the slot's distribution by hand and the rarity measure; velocity, ride and sweep quantiles given the slot (generation's ceilings); the platoon split by slot bin (xwOBA, K − BB); pitch-level whiff and run value on velocity, break, approach angle, movement-for-slot residual and rarity (rarity's coefficient and interval); rarity × time through the order; starters against relievers.
- **Gate G-SLOT:** rarity's coefficient passes "a real interaction" (plan 4.4) style test: its interval excludes 0 in 2025 and keeps its sign in 2026, and it is worth ≥ 0.10 runs per 9 innings at +1 SD; the brief states the SP and RP sizes separately.
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### P4 · Command, location and Aim
- **Depends on:** P1.
- **Job:** plan section 4.3's P4 row: attack-zone shares and outcomes by pitch class over full seasons; the location spread in strike-intent counts (2-0, 3-0, 3-1, 2-1) per pitcher and class (paired inside each pitcher), as ratios FF : breaking : off-speed with intervals; zone % adjusted for mix and count per pitcher, regressed on walk %, location spread and (once X2 exists, else velocity and whiff) stuff, and the residual's reliability; the adaptive-locating checks (zone % by count, by the batter's chase tercile, with runners on, after walks earlier in the game; four-seam height against its ride).
- **Gates:** G-SCAT (report the ratios; "brk > off > fb" holds if both ratios' intervals are above 1); G-AIM (the residual passes "a repeatable skill" and explains ≥ 25 % of adjusted zone % variance → a hidden zone-intent scalar is needed).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### X2 · The offline pitch model (Stuff, Location, Pitching)
- **Depends on:** P1.
- **Job:** plan section 4.3's X2 row. Stuff: each pitch's expected `delta_run_exp` from physics only (speed, break, extension, release height, arm angle, spin, the speed and break gaps from the pitcher's primary fastball that game), by type and handedness matchup, as shrunk binned tables or ridge; Location: expected run value from location cell × count × type; Pitching: both. Fit on odd dates, score on even dates (report the out-of-sample R² or log-loss). Per pitcher: r(Stuff, Location), split-half, year-to-year; FanGraphs' numbers as a benchmark if A2 said usable. Save the fitted model as a small nameless JSON (`tools/lib/audit/out/X2-model.json`) so P4, P5, P6 and Phase 2 can score any pitch, the engine's included.
- **Gate G-STUFF:** records MLB's r(Stuff, Location) and each one's reliability as targets (no pass/fail).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### B4 · Decisions and tendencies
- **Depends on:** B1.
- **Job:** plan section 4.3's B4 row: the 3 × 3 table for `layOff` with lift over log5; `GEN.aggLean`'s correlations; percentile maps for Aggressiveness and Swing Path with reliability (the five UI tiers at the 10th / 30th / 70th / 90th percentiles, Claude's default, reported as numbers); attack angle's links with launch angle and pull; and Swing Path's value (Claude's default, the owner's question of Dec 11): wOBA on contact and runs a PA by Swing Path tier (mean launch angle quintiles) within bat-speed terciles (Raw Power's proxy) and sprint-speed terciles (Speed's), a 5 × 3 table each with n per cell, to check that the path is about value-neutral at average power and speed and pays off with power (Lift) and speed (Ground-ball), as `DESIGN.md` 10's Swing path says.
- **Gates:** G-LAY (the interaction passes "a real interaction"); G-AGG (the sign and size of the lean, with interval).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

---

## Wave 3 · Interactions and value

### P5 · Contact suppression and `shape`
- **Depends on:** X2.
- **Job:** per pitcher, xwOBA on contact and exit speed against minus X2's expected (physics plus location), and GB % minus its expectation; each residual's split-half and year-to-year; the engine's values from A5.
- **Gates:** G-SOFT (plan 4.4, "a residual that needs its own hook"); G-SHAPE (if the GB % residual fails it, `shape` retires: ground-ball tilt comes from break and approach angle).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### P6 · Velocity and speed separation
- **Depends on:** X2.
- **Job:** plan section 4.3's P6 row: the same pitcher season to season and game to game (velocity change against whiff, K %, BB %, chase, exit speed and run value changes); secondary pitches' whiff and run value on their own physics plus that game's fastball speed and the speed gap; perceived speed per foot of extension; velocity's coefficient in the multivariate cross-section (with X2's movement and location terms).
- **Gates:** G-VELO (within-pitcher and across-pitcher per-mph slopes, with intervals, side by side with the engine's); G-SEP (the fastball-speed term for secondaries passes "a real interaction").
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### X1 · The mirroring matrix
- **Depends on:** B1, P1, X2.
- **Job:** plan section 4.3's X1 row, one 3 × 3 lift table for each cell of Part 2's matrix (section 3), skills from odd dates, outcomes on even dates, bootstrap intervals; a verdict per cell (strong, moderate, additive only, contradicted). The proxies: Timing = timing consistency; Contact = zone contact; Launch = vertical where-error; Vision = off-speed chase minus fastball chase; Discipline = chase % and swing/take run value; Velocity = fastball speed plus extension; Movement = X2's stuff on break; Arm Slot = rarity; Command = location spread and X2's location; Craftiness has no clean proxy: report "not testable in Phase 1" for its two rows (its sequencing is tested through the pitch-pair checks in H3).
- **Gate G-MIRROR:** each cell by "a real interaction".
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### X3 · The four missing factors
- **Depends on:** B1, P1.
- **Job:** plan section 4.3's X3 row, one small table each: VAA × attack angle on four-seamers up and sinkers down; the platoon split by pitch type and break direction; Coors Field's break against the same pitchers' other parks, beside Magnus ∝ air density (Coors about 0.82 of sea level); runners on against bases empty within pitcher, and the fastball share with a fast runner on first.
- **Gates:** G-VAA, G-PLAT (each "a real interaction"); G-AIR (the measured change within the physics' interval → "use air density on pitch movement", else "batted balls only"); G-STRETCH (a velocity or extension change ≥ 0.3 mph or 0.1 ft, or a fastball-share change ≥ 2 points → a light hook, else skip).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### X4 · The value ladder and the synergy pairs
- **Depends on:** B1, P1, X2.
- **Job:** plan section 4.3's X4 row: next season's run value per PA and per batter faced on this season's standardized skills (2024→2025 and 2025→2026), runs per SD and runs a team-game per +10 points (1 SD = 12.2 points), with intervals; then each synergy pair's interaction term and its share of the two main effects at +1 SD both, beside the engine's 25 % at 80 and 80 (`DESIGN.md` 10.4).
- **Gate G-SYN** per pair: keep (resize to MLB's share) if "a real interaction" passes and the share is ≥ 10 %; otherwise retire. The brief lists MLB's runs-per-SD tiers as a proposal for the value floor (the floor itself is the owner's call at sign-off). Also (Claude's default, the owner's Swing Path choice of Dec 11): within hitters, the change in mean attack angle (and mean launch angle) from one season to the next against the change in run value per PA, with bat speed's change held (2024→25 and 2025→26, n per pair), beside B4's cross-section (+3.8 runs per 600 PA per SD).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

**Checkpoint:** the architect drafts the rating math from waves 1–3 before the horizons run.

---

## Wave 4 · Horizons

### H1 · The variance ladder
- **Depends on:** B1, P1, A5.
- **Job:** plan section 4.3's H1 row for MLB 2025 and the engine cache with the same code: per horizon and unit, observed variance, the variance expected from each player's season rates (parametric resampling, 200 draws, seeded), the excess share; runs per half-inning (P(0), P(1), P(2), P(3+), variance). Also (Claude's defaults, from X4's flags and the owner's questions of Dec 11): (1) **Command's walk test:** within pitchers, the change in BB % (and in zone % adjusted as P4 does) from one season to the next against the change in run value per batter faced, with the change in X2's Stuff held (2024→25 and 2025→26, n per pair). (2) **Timing at short horizons:** within a batter, per pitch, whiff and squared-up (B2's rule) against that swing's contact-depth error, by pitch speed band (fastballs 95+ against the rest), beside the batter's season timing consistency; does timing consistency matter against velocity even though its season value is about 0 (X4)? (3) **Selection check:** repeat X4's runs-per-SD for Command and Timing on all pitchers and hitters with 100+ batters faced or PA (not only 250+), to see how much survivorship flattens them.
- **Gate G-HZN** (half-inning and 2–3 innings): plan 4.4 "a horizon needs a mechanism" (its replication comes in H4).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### H2 · Condition and Form
- **Depends on:** B1, P1.
- **Job:** plan section 4.3's H2 row: game-level residuals (pitchers: fastball speed, zone %, whiff; hitters: bat speed, xwOBA) against season, rest days and pitch count; autocorrelation at lags 1–20 starts and 1–30 games against a 200-shuffle null; one decay rate against two (ΔBIC); the day's velocity residual predicting the day's results; the adjacent-inning test (adjacent innings against non-adjacent innings of the same game against different games). Fit and report the AR parameters (decay per game, innovation SD) Phase 3 would use.
- **Gates:** G-COND (the game-level autocorrelation beats the null at lag 1 and the day's state predicts the day's results); G-FORM (plan 4.4).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### H3 · The order, fatigue and adaptation
- **Depends on:** B1, P1, P3.
- **Job:** plan section 4.3's H3 row: PA outcomes against log5 plus time-through-the-order dummies, a pitch-count spline and "faced today" (MLB and the engine, the same model); rarity × order; across games, repeated meetings (0, 1–2, 3+ earlier this season), repeated starts against a team, and first-season pitchers' halves against veterans' (debut dates from the MLB API set; survivors only, reported as an upper bound). Pitch pairs: the second pitch's whiff and chase after a different pitch with a matching early path (tunnel proxy: release point and the first 20 ft from `vx0 vy0 vz0 ax ay az`) against after a same-type pitch, as a first look at Craftiness's tunneling (descriptive; no gate).
- **Gates:** G-TTO (the order's and the pitch count's coefficients with intervals, beside `PITCH.familiar` and `fade`'s); G-ADAPT (plan 4.4).
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

---

## Wave 5 · Confirmation and ledger

### H4 · The 2026 confirmation
- **Depends on:** every packet with a gate.
- **Job:** re-run each analysis whose gate passed (or was inconclusive) in 2025 on 2026 with unchanged code (`--season=2026`), fill each gate's `replicated` field, and add a 2026 column to its brief.
- **Accept when:** every gate has a 2026 value or a stated reason it has none.
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

### L1 · The ledger
- **Depends on:** H4.
- **Job:** `audit ledger`: read every JSON, write `docs/overhaul/ledger.md` and `tools/lib/audit/ledger.json` (one row per gate: rule, 2025, 2026, verdict, consumer in Phase 2) and a list of every Layer 1–3 target with its source packet.
- **Accept when:** `audit check` passes on everything; every gate in plan section 4.4's table appears once.
- **Do NOT modify js/core/, DESIGN.md, or ARCHITECTURE.md. End by running node tools/test.js.**

**Then:** the architect writes `docs/overhaul/spec.md` from the ledger (Phase 1's spec lock) and the owner signs it off before Phase 2's first session.
