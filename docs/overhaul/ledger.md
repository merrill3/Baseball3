# The ledger (Phase 1 → the spec)

Written by `node tools/audit.js ledger` from `tools/lib/audit/out/*.json`; do not edit by hand. The **frozen verdict** is the gate's rule applied as pre-registered; the **ledger verdict** is the frozen one unless an architect's ruling reads it otherwise (the small table in `tools/lib/audit/ledger.js`). Every number carries its n.

**Counts by ledger verdict (60 gates):** fail 35, inconclusive 4, pass 21. Ledger differs from frozen on 5: G-HZN.short (pass → fail), G-COND (inconclusive → fail), G-FORM (inconclusive → fail), P1-parity (fail → pass), G-KN (fail → inconclusive).

**Inconclusive (the spec must say so wherever it leans on one):** G-E2-LAUNCH, G-TTO, G-KN, X4-SWPATH.

**Against plan section 4.4's table:** gates with no JSON row: none. JSON gates not in 4.4 (plumbing checks and packet-owned gates): A5-parity, B1-parity, B2-def, B4-SWPATH, G-E2-CONTACT, G-E2-LAUNCH, P1-parity, X1-placebo, X2-sane, X4-SWPATH.

## Gates

| Packet | Gate | Rule | 2025 | 2026 | Frozen | Ledger | Why it differs, or the ruling | Phase 2 consumer |
|---|---|---|---|---|---|---|---|---|
| A5 | A5-parity | games, runs, PA, K and BB totals equal; the printed runs a team-game equal | 1 (n 183943) | none: an engine check with no MLB season; its own replicate is the second engine season (2028, … | pass | pass |  | R2.5: the engine cache is the engine (tooling only) |
| B1 | B1-parity | each of the nine residual r (2024 -> 2025; 250+ PA, 300+ competitive swings, 30+ swings at 95+ mph) within +-0.03 of 0.71, 0.65, 0.64, 0.84… | 0.019 (n 225) | none: a pipeline check against Session 11's fixed 2024 -> 2025 table; there is no 2025 -> 2026 … | pass | pass |  | tooling only (cache and tables trusted) |
| B2 | B2-def | r >= 0.98 per batter, every season (batters with 30+ competitive contacts) | 0.999 (n 366) | true | pass | pass |  | R2.2: count Sq-up Savant's way |
| B2 | G-SQ | residual split-half SB >= 0.25 with its interval's lower end > 0.10, and +-1 SD of the residual worth >= 2 runs per 600 PA (next season's r… | 0.509 [0.397, 0.603] (n 362) | worth_2026 {"from":2025,"to":2026,"unit":"runs per 600 PA per 1 SD of the residual","est"… | pass | pass |  | R2.2: bat.square stays, owned by Contact (owner's choice) |
| B3 | G-RP | all four of G-RP-effort, -speedCost, -barrelCost, -twoStrike pass | 0 (n 4) | true | fail | fail |  | R2.2: refit SWING.effort, speedCost, barrelCost, twoStrike (Layer 1) |
| B3 | G-RP-effort | the engine's within-batter slope of P(whiff / swing) per SD of the swing's own bat speed (adjusted: same batter, attack zone, pitch class, … | 11.598 (n 362) | verdict2026 "fail" | fail | fail |  | R2.2: refit SWING.effort, speedCost, barrelCost, twoStrike (Layer 1) |
| B3 | G-RP-speedCost | the engine's across-batter slope of whiffs per swing on mean bat speed (points of % per mph) inside MLB 2025's 95% interval (batter-seasons… | 1.684 (n 362) | verdict2026 "fail" | fail | fail |  | R2.2: refit SWING.effort, speedCost, barrelCost, twoStrike (Layer 1) |
| B3 | G-RP-barrelCost | the engine's across-batter slope of mean exit speed (balls in play) on mean bat speed (mph per mph) inside MLB 2025's 95% interval | 0.744 (n 362) | verdict2026 "pass" | fail | fail |  | R2.2: barrelCost, with speedCost |
| B3 | G-RP-twoStrike | both the engine's adjusted two-strike bat-speed change (mph, every swing) and whiff change (points of %) inside MLB 2025's 95% intervals (s… | [-2.011,-5.613] (n 362) | verdict2026 "fail" | fail | fail |  | R2.2: refit SWING.effort, speedCost, barrelCost, twoStrike (Layer 1) |
| B4 | G-LAY | on a corner cell of the 3 x 3: the 2025 lift's 95% interval excludes 1, /lift - 1/ >= 0.05, and 2026's lift is on the same side of 1; 1,000… | 0.054 (n 69458) | true | pass | pass |  | R2.3: layOff stays a function of Recognition, log5 with Discipline |
| B4 | G-AGG | MLB corr(zone swing %, chase %) in 2025 has its 95% interval's lower end above 0.30 and above the engine's upper end, and the same in 2026;… | 0.532 [0.451, 0.606] (n 362) | true | pass | pass |  | R2.2: GEN.aggLean > 0 |
| B4 | B4-SWPATH | runs per 600 PA per SD of launch angle, pooled 2024-26, player-clustered bootstrap: C1 middle terciles /slope/ < 2; C2 high minus low bat s… | -1.69 [-4.73, 1.21] (n 1107) | not in the JSON | fail | fail |  | R2.2: Swing path payoffs (the owner's call) |
| E2 | G-E2-CONTACT | A stage is flagged when: physics weak if the rating's partial r (other five held) with its main own-stat is below 0.5 in absolute value; va… | 0.317 [0.317, 0.317] (n 1881) | none: engine-only gate (pooled engine leagues): physics and generation have no MLB season; MLB … | pass | pass |  | R2.4: generation links GEN.hitLinks (not Contact's physics) |
| E2 | G-E2-LAUNCH | A stage is flagged when: physics weak if the rating's partial r (other five held) with its main own-stat is below 0.5 in absolute value; va… | 0.013 [0.013, 0.013] (n 1881) | none: engine-only gate; its one MLB input (la_sd with wOBA, bat speed held) comes from the 2025… | inconclusive | inconclusive |  | R2.2: Launch (no stage flagged; la_sd value is a target) |
| H1 | G-HZN.inning | primary unit CSW % (pitchers, 250+ batters faced); excess share = 1 - expected / observed within-game variance of the half-inning chunks (e… | -0.002545 [-0.034616, 0.029068] (n 289) | 0.016 [-0.012, 0.044] (n 277) → fail | fail | fail | a consistent fail in both seasons (its 2026 "no" comes only from a failing estimate's sign flipping) (briefs/H4.md) | R2.5: horizon ladder target; no new mechanism |
| H1 | G-HZN.short | primary unit CSW % (pitchers, 250+ batters faced); excess share = 1 - expected / observed within-game variance of the 2-3 innings chunks (e… | 0.033803 [-0.029744, 0.10009] (n 289) | 0.029 [-0.028, 0.092] (n 277) → fail | pass | **fail** | provisional pass by the rule (H1); H4 did not replicate it in 2026 (autocorrelation p 0.030, n 4,192 pitcher-games); no 2-3-innings layer (briefs/H1.md and H4.md, architect's rulings) | R2.5: horizon ladder target; no new mechanism |
| H2 | G-COND | G-COND passes if (a) the lag-1 excess autocorrelation (observed minus the shuffle-null mean) of the starters' primary-fastball speed residu… | 0.33171 [0.29429, 0.37856] (n 3164) | not in the JSON | inconclusive | **fail** | fails on part (b): a speed state exists (lag-1 excess 0.33 / 0.31) but early speed does not predict later run value (-0.05 [-0.21, 0.11], n 102 pitcher-seasons); Condition only as an optional cosmetic speed state (briefs/H2.md) | Phase 3: optional cosmetic speed state |
| H2 | G-FORM | G-FORM passes if, for one primary measure (starters' fastball speed or hitters' bat speed), in both 2025 and 2026 two exponentials beat one… | -6.2429 [-6.2429, -6.2429] (n 138) | not in the JSON | inconclusive | **fail** | H2 applied the n >= 150 floor to its horizon gates; bat speed meets it (n 282 / 277) and delta-BIC is negative in both seasons (starters too): no Form layer (briefs/H2.md) | none (no Form layer) |
| H2 | G-HZN-adj | G-HZN-adj (H2's piece of G-HZN) passes if, for one measure of the set (fastball speed, zone %, whiff per swing, exit speed), adjacent innin… | 0.12504 [0.10142, 0.14659] (n 9635) | true | pass | pass | passes on fastball speed only (the same speed state); no inning-momentum hook (briefs/H2.md) | Phase 3: optional speed state only; no inning-momentum hook |
| H3 | G-TTO | for BOTH quantities the engine's first season lies inside MLB 2025's 95% interval and the engine's second season and MLB 2026's point estim… | 0.016139 [-0.0015112, 0.034761] (n 181724) | 0.023 [0.006, 0.042] (n 182539) → inconclusive | inconclusive | inconclusive | stays inconclusive: order and pitch count are nearly collinear, so wOBA cannot size them; no refit of PITCH.familiar or fade; the K mix and xwOBA by order become R2.5 targets (briefs/H3.md) | R2.5: K-mix and xwOBA by order targets; no refit |
| H3 | G-ADAPT | a meeting-tier slope (xwOBA per tier, tiers 0 / 1-2 / 3+ earlier PAs this season, after the order, pitch-count and log5 controls) or the ro… | -0.00037798 [-0.0035612, 0.002338] (n 181724) | 0 [-0.002, 0.003] (n 182539) → fail | fail | fail | a consistent fail in both seasons; no opposition-adaptation layer (briefs/H3.md, H4.md) | none (no League Exposure scalar) |
| P1 | P1-parity | each of the seven residual r (2024 -> 2025, Session 11's sample: pit_ 250+ PA and arsenal non-fastball pitches > 200 in both seasons) withi… | 0.092 (n 144) | none: a pipeline check against Session 11's fixed 2024 -> 2025 table; there is no 2025 -> 2026 … | fail | **pass** | accepted: the meatball 0.29 is stale (Savant's data moved) (state.md section 139) | tooling only |
| P1 | G-KN | Claude's default (set after seeing the counts; the plan gives no number): pass if 2024-26 together hold at least 3 pitcher-seasons with 10%… | 1506 (n 1506) | none: the rule pools 2024-26, so 2026 is already inside the verdict | fail | **inconclusive** | too thin to calibrate on (2026: 313 pitches, 2 pitchers at 10 %); the knuckleball is parked. The label "inconclusive" is Claude's reading of "too thin" (state.md section 139) | R2.4: knuckleball left out of generation (parked) |
| P1 | G-READ | Claude's default: pass if its split-half SB >= 0.25 with the interval's lower end > 0.10 (more than chance); the target is its ladder | 0.756 [0.689, 0.815] (n 288) | 0.711 [0.619, 0.784] (n 276) → pass | pass | pass |  | R2.3: Gate 1 reproduces the pitcher spread (target) |
| P2 | G-MOV | structure A if, in 2025 (pitcher-seasons with 100+ pitches of each type), BOTH (1) the median /r/ over every cross-type pair of variables i… | 0.242 [0.174, 0.351] (n 873) | {"y2024":"B","y2026":"B","robust_all_variants":false} | fail | fail |  | R2.1: spin capacity plus per-pitch Mastery (structure B) |
| P3 | G-SLOT | rarity (pitcher-season -log density of the arm angle within hand, standardized) in a pitch-level run-value model (pitcher view, per pitch, … | 0.076 [-0.073, 0.22] (n 485452) | {"y2026":{"value":0.129,"ci":[-0.023,0.253],"n":486792,"same_sign":true}} | fail | fail |  | R2.4: no rarity term in the overall; slot joint distributions |
| P4 | G-SCAT | location spread = pooled within-cell SD per axis (cells: pitch type x batter side; plate_x, and plate_z from the zone middle; feet) in the … | 0.993 [0.955, 1.029] (n 77) | value_2026 {"brk/fb":{"value":1.09,"ci":[1.071,1.109],"median":1.094,"n":257},"off/fb":{"… | fail | fail |  | R2.3: one Command scatter, not three steps |
| P4 | G-AIM | zone % adjusted for mix and count (observed minus the league's rate by pitch type x count, points) per pitcher-season (250+ batters faced),… | 0.769 [0.715, 0.818] (n 289) | 0.74 [0.666, 0.798] (n 277) → pass | pass | pass |  | R2.3: hidden zone-intent scalar |
| P5 | G-SOFT | the full model's (D) residual per pitcher-season (250+ batters faced, 30+ balls in play in each half): split-half SB >= 0.25 and its interv… | 0.269 [0.044, 0.432] (n 289) | true | fail | fail | same verdict; Deception itself is retired by Part 1, so no part of pit.soft stays (state.md section 139; briefs/P5.md) | R2.3: pit.soft removed; exit speed emerges |
| P5 | G-SOFT-xw | the full model's (D) residual per pitcher-season (250+ batters faced, 30+ balls in play in each half): split-half SB >= 0.25 and its interv… | -0.046 [-0.295, 0.164] (n 289) | true | fail | fail |  | R2.3: pit.soft removed; exit speed emerges |
| P5 | G-SHAPE | the full model's (D) residual per pitcher-season (250+ batters faced, 30+ balls in play in each half): split-half SB >= 0.25 and its interv… | 0.477 [0.331, 0.59] (n 289) | true | fail | fail |  | R2.1: shape (the owner kept it as a hidden tilt) |
| P6 | G-VELO | G-VELO (measurement and sign): in 2025 the primary fastball's speed has a positive slope on whiff per swing whose 95% interval lies above 0… | 1.6434 [1.0325, 2.2182] (n 162) | {"across_2026":0.9736,"y2y_2025_2026":1.6752,"game_2026":1.6734,"same_sign":true} | pass | pass |  | R2.1: size Velocity to targets P6.* |
| P6 | G-VELO-engine | G-VELO-engine (is the engine's mph the size of MLB's?): the engine's across-pitcher whiff-per-swing slope per mph, in each of its seasons, … | 1.071 [0.6747, 1.0549] (n 249) | [{"y":2027,"b":1.071,"n":249,"inside":false},{"y":2028,"b":1.0926,"n":265,"inside":false}] | fail | fail |  | R2.1: re-size Velocity's whiff effect |
| P6 | G-SEP | G-SEP (a real interaction, plan 4.4): secondary pitches (SL, ST, CU, CH, FS) swung at; whiff per swing on own speed, break (induced vertica… | 1.1293 [1.0972, 1.1632] (n 288) | {"lift_2026":1.1245,"ci_2026":[1.0923,1.1532],"n_2026":276,"excl_1":true,"big":true,"same… | pass | pass |  | R2.3: fastball-speed term for secondaries |
| X1 | G-MIRROR.velocity-timing | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 0.985 [0.89, 1.096] (n 6988) | value_2026 0.988; ci_2026 [0.881,1.112]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.velocity-discipline | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 1.026 [0.923, 1.129] (n 10206) | value_2026 0.964; ci_2026 [0.877,1.07]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.velocity-contact | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 1 [0.883, 1.118] (n 10568) | value_2026 0.992; ci_2026 [0.877,1.118]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.movement-contact | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 0.951 [0.83, 1.077] (n 9879) | value_2026 1.025; ci_2026 [0.91,1.151]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.movement-vision | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 1.004 [0.887, 1.147] (n 5423) | value_2026 1.012; ci_2026 [0.892,1.14]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.movement-launch | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 0.976 [0.88, 1.099] (n 6262) | value_2026 1.052; ci_2026 [0.938,1.171]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.slot-vision | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 0.954 [0.825, 1.074] (n 5629) | value_2026 0.993; ci_2026 [0.884,1.12]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.slot-timing | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 1.01 [0.901, 1.126] (n 7286) | value_2026 0.98; ci_2026 [0.887,1.088]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.command-discipline | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 0.989 [0.894, 1.1] (n 9913) | value_2026 1.002; ci_2026 [0.911,1.097]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.command-contact | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 1.042 [0.921, 1.173] (n 10028) | value_2026 0.968; ci_2026 [0.845,1.093]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | G-MIRROR.command-launch | per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pit… | 0.966 [0.862, 1.077] (n 6250) | value_2026 1.007; ci_2026 [0.897,1.129]; class "additive only" | fail | fail |  | R2.5: no interaction hook; targets L2.mirror.* |
| X1 | X1-placebo | the placebo cell (velocity x batter terciles drawn at random, whiff) must have a 95% interval of L* that contains 1 in 2025 and in 2026; ot… | 0.965 [0.854, 1.086] (n 10837) | 0.958 [0.856, 1.074] (n 11997) → pass | pass | pass |  | method check (X1) |
| X2 | X2-sane | stop rule: each model's out-of-sample R2 on 2025's even dates > 0 (its own target) | 0.0023 (n 343526) | true | pass | pass |  | method check (X2) |
| X2 | G-STUFF | records MLB's r(Stuff, Location) and each one's split-half and year-to-year r as Phase 2 targets; pass = every one measured on n >= 150 pit… | -0.089 [-0.194, 0.011] (n 289) | -0.131 [-0.243, -0.018] (n 277) → pass | pass | pass | same verdict; the target becomes a small negative Stuff-Location r (2026 -0.13 [-0.24, -0.02], n 277) (briefs/H4.md) | R2.5: Stuff/Location engine check |
| X2 | G-STUFF-ortho | Part 3's "nearly orthogonal" (r about 0.12-0.14): pass if the 2025 95% interval of r(Stuff, Location) lies inside [-0.30, 0.30]; fail if it… | -0.089 [-0.194, 0.011] (n 289) | true | pass | pass |  | R2.5: Stuff/Location engine check |
| X2 | G-STUFF-rep | Part 3's "Stuff repeats much more strongly than Location": y2y r(Stuff) - y2y r(Location) on the same pitchers, 2024 -> 2025, paired bootst… | 0.201 [0.103, 0.289] (n 163) | true | pass | pass |  | R2.5: Stuff/Location engine check |
| X3 | G-VAA | either named cell meets lift_rule (2025, replicated in 2026) (real interaction (plan 4.4): the 95% interval of lift (cluster bootstrap over… | 1.0281 [0.9904, 1.066] (n 1753) | 1.016 [0.986, 1.049] (n 2271) → fail | fail | fail |  | R2.3: additive effects, no interaction |
| X3 | G-PLAT | any one type meets lift_rule (2025, replicated in 2026); the number of types passing is reported against the 8 x 5% chance rate (real inter… | 0.8837 [0.85658, 0.91153] (n 8208) | true | pass | pass |  | R2.3: platoon from break side |
| X3 | G-AIR | pooled break-magnitude ratio (Coors / the same pitchers elsewhere) has its point estimate inside the interval and its 95% interval (cluster… | 0.80408 [0.79661, 0.81297] (n 14120) | true | pass | pass |  | R2.1: air density on pitch movement |
| X3 | G-STRETCH | any one change (runners on or fast runner on first, against bases empty; FF speed after the pitch-count adjustment, FF extension, or fastba… | -2.27 [-2.8204, -1.7215] (n 289) | true | pass | pass |  | R2.3: runners-in-scoring-position fastball share rule |
| X4 | G-SYN.contact_power | the ladder model plus the product z_a x z_b; share = b_ab / (b_a + b_b) at +1 SD both (lift = 1 + share). Pass (keep, resize to MLB's share… | -0.06167 [-0.191, 0.05005] (n 273) | {"b_ab":-1.077,"ci":[-2.424,0.3649],"share":-0.06596,"n":273,"same_sign":true} | fail | fail |  | R2.3: synergy pairs retired |
| X4 | G-SYN.recognition_discipline | the ladder model plus the product z_a x z_b; share = b_ab / (b_a + b_b) at +1 SD both (lift = 1 + share). Pass (keep, resize to MLB's share… | -0.06875 [-0.5929, 0.2551] (n 273) | {"b_ab":0.4514,"ci":[-1.521,2.42],"share":0.66,"n":273,"same_sign":false} | fail | fail |  | R2.3: synergy pairs retired |
| X4 | G-SYN.velocity_putaway | the ladder model plus the product z_a x z_b; share = b_ab / (b_a + b_b) at +1 SD both (lift = 1 + share). Pass (keep, resize to MLB's share… | 0.3573 [-0.1694, 1.141] (n 163) | {"b_ab":-0.01164,"ci":[-0.1959,0.1651],"share":-0.0352,"n":172,"same_sign":false} | fail | fail |  | R2.3: synergy pairs retired |
| X4 | G-SYN.velocity_command | the ladder model plus the product z_a x z_b; share = b_ab / (b_a + b_b) at +1 SD both (lift = 1 + share). Pass (keep, resize to MLB's share… | 0.2892 [-0.8909, 4.925] (n 165) | {"b_ab":0.1249,"ci":[-0.04187,0.3073],"share":0.7706,"n":172,"same_sign":true} | fail | fail |  | R2.3: synergy pairs retired |
| X4 | G-SYN.speed_baserunning | the ladder model plus the product z_a x z_b; share = b_ab / (b_a + b_b) at +1 SD both (lift = 1 + share). Pass (keep, resize to MLB's share… | 0.1909 [-0.02464, 0.4008] (n 273) | {"b_ab":0.1639,"ci":[-0.08672,0.4169],"share":0.1269,"n":273,"same_sign":true} | fail | fail |  | R2.3: synergy pairs retired |
| X4 | X4-SWPATH | not a ledger gate: ratio = within-hitter slope / cross-section slope per degree of attack angle (bat speed held, noise removed), pooled pai… | 1.152 [-0.4573, 4.307] (n 546) | 0.136 [-1.776, 1.82] (n 273) → inconclusive | inconclusive | inconclusive |  | R2.4: Swing path (Lift) sizing |

## Targets (Layers 1–3; 331)

| Target | Layer | Stat | Value | n | Packet |
|---|---|---|---|---|---|
| L1.contact.zone_contact | 1 | contact per swing at in-zone pitches (heart + shadowIn), bunts out, % | {"5":74.33,"25":79.8,"50":83.41,"75":86.86,"95":91.28} | 1107 | B1 |
| L1.contact.whiff | 1 | whiffs per swing, % | {"5":14.67,"25":20.8,"50":25,"75":29.47,"95":34.65} | 1107 | B1 |
| L1.contact.fb_whiff | 1 | whiffs per swing at everything but off-speed, % | {"5":9.57,"25":15.29,"50":19.55,"75":23.43,"95":29.83} | 1107 | B1 |
| L1.vision.off_whiff | 1 | whiffs per swing at off-speed (SL ST SV CU KC CS CH FS FO SC), % | {"5":19.31,"25":26.61,"50":32.07,"75":37.37,"95":43.82} | 1107 | B1 |
| L1.vision.brk_whiff | 1 | whiffs per swing at breaking balls (SL ST SV CU KC CS), % | {"5":19.01,"25":26.83,"50":32.16,"75":37.25,"95":43.91} | 1107 | B1 |
| L1.contact.miss_dist | 1 | mean miss distance on whiffs, in | {"5":1.92,"25":2.61,"50":3.05,"75":3.52,"95":4.28} | 1107 | B1 |
| L1.timing.depth_mean | 1 | mean contact depth (intercept y, ball minus batter), in | {"5":23.83,"25":27.03,"50":29.2,"75":31.31,"95":34.76} | 1107 | B1 |
| L1.timing.timing_sd | 1 | SD of contact depth after location, speed and type (timing consistency), in | {"5":6.33,"25":6.79,"50":7.11,"75":7.5,"95":8.14} | 1107 | B1 |
| L1.contact.lateral_sd | 1 | SD of lateral contact point (intercept x) on contact, in | {"5":5.68,"25":6.05,"50":6.35,"75":6.64,"95":7.06} | 1107 | B1 |
| L1.raw_power.bat_speed | 1 | mean bat speed, competitive swings, mph | {"5":67.3,"25":69.98,"50":71.73,"75":73.46,"95":76.07} | 1107 | B1 |
| L1.raw_power.bat_speed_p90 | 1 | 90th-percentile bat speed, competitive swings, mph | {"5":72,"25":74.5,"50":76.5,"75":78,"95":81} | 1107 | B1 |
| L1.swing_path.attack_angle | 1 | mean attack angle, competitive swings, deg | {"5":4.26,"25":7.77,"50":9.84,"75":12.22,"95":15.76} | 1107 | B1 |
| L1.launch.aa_sd | 1 | SD of attack angle, deg | {"5":7.67,"25":8.8,"50":9.67,"75":10.62,"95":11.89} | 1107 | B1 |
| L1.launch.ideal_aa | 1 | share of swings with attack angle 5-20 deg, % | {"5":38.16,"25":45.82,"50":50.84,"75":56.26,"95":63.79} | 1107 | B1 |
| L1.swing_path.tilt | 1 | mean swing-path tilt, deg | {"5":25.85,"25":29.43,"50":32.27,"75":34.6,"95":38.51} | 1107 | B1 |
| L1.swing_path.attack_dir | 1 | mean attack direction, pull side positive, deg | {"5":-5.29,"25":-0.85,"50":1.85,"75":4.98,"95":8.32} | 1107 | B1 |
| L1.timing.sq_contact | 1 | squared-up per contact: EV >= 0.8 x (1.23 bat speed + 0.23 pitch speed), % | {"5":33.82,"25":38.85,"50":42.62,"75":46.32,"95":52.25} | 1107 | B1 |
| L1.timing.sq_swing | 1 | squared-up contacts per competitive swing, % | {"5":21.9,"25":26.25,"50":30.08,"75":34.12,"95":41.34} | 1107 | B1 |
| L1.raw_power.blast | 1 | blasts per contact (squared-up x 100 + bat speed >= 164), % | {"5":5.86,"25":10.2,"50":13.13,"75":16.57,"95":21.41} | 1107 | B1 |
| L1.raw_power.ev | 1 | mean exit speed, balls in play, mph | {"5":83.62,"25":86.75,"50":88.59,"75":90.28,"95":92.63} | 1107 | B1 |
| L1.raw_power.ev_p90 | 1 | 90th-percentile exit speed, balls in play, mph | {"5":100,"25":103,"50":104,"75":106,"95":109} | 1107 | B1 |
| L1.raw_power.maxev | 1 | adjusted exit speed: mean of max(EV, 88), mph | {"5":91.88,"25":93.11,"50":94.07,"75":95.06,"95":96.64} | 1107 | B1 |
| L1.swing_path.la | 1 | mean launch angle, balls in play, deg | {"5":5.56,"25":10.44,"50":13.38,"75":16.49,"95":20.99} | 1107 | B1 |
| L1.launch.la_sd | 1 | SD of launch angle, balls in play, deg | {"5":24.91,"25":27.04,"50":28.45,"75":29.86,"95":32.09} | 1107 | B1 |
| L1.launch.vwe_sd | 1 | SD of launch angle minus attack angle, balls in play (vertical where-error), deg | {"5":23.79,"25":26.11,"50":27.63,"75":29.02,"95":31.52} | 1107 | B1 |
| L1.launch.popup | 1 | popup share, balls in play, % | {"5":2.98,"25":5.07,"50":6.94,"75":9.08,"95":12.5} | 1107 | B1 |
| L1.swing_path.pull | 1 | pull share (spray > 15 deg to the pull side), balls in play, % | {"5":29.93,"25":35.82,"50":39.74,"75":44.11,"95":50} | 1107 | B1 |
| L1.discipline.chase | 1 | swings per pitch outside the zone (shadowOut, chase, waste), % | {"5":19.98,"25":24.98,"50":29,"75":33.03,"95":39.56} | 1107 | B1 |
| L1.aggressiveness.zone_swing | 1 | swings per in-zone pitch, % | {"5":57.86,"25":63.79,"50":67.38,"75":71.08,"95":76.52} | 1107 | B1 |
| L1.vision.gap | 1 | off-speed chase minus fastball (FF SI FC) chase, out of zone, pts | {"5":-3.19,"25":2.58,"50":6.94,"75":11.13,"95":16.82} | 1107 | B1 |
| L1.discipline.swing_take | 1 | swing/take run value: delta_run_exp per 100 pitches, runs | {"5":-1.41,"25":-0.58,"50":-0.06,"75":0.48,"95":1.14} | 1107 | B1 |
| L1.contact.sq_contact | 1 | squared-up per contact (Savant's rule), % | {"5":25.989,"25":29.896,"50":32.631,"75":35.417,"95":39.742} | 1107 | B2 |
| L1.sq.per_bat_speed | 1 | squared-up % per mph of mean bat speed, zone contact held | -0.523 [-0.678, -0.368] | 362 | B2 |
| L1.sq.per_zone_contact | 1 | squared-up % per point of zone contact, bat speed held | 0.285 [0.203, 0.367] | 362 | B2 |
| L1.sq.errors_grid | 1 | P(squared up / ball in play) on /depth error/ x /LA - AA/ (tables: sq_by_errors… | (table) | 113328 | B2 |
| L1.raw_power.batSd | 1 | within-batter SD of competitive-swing bat speed, mph | {"5":3.15,"25":3.55,"50":3.83,"75":4.13,"95":4.59} | 362 | B3 |
| L1.raw_power.batCap | 1 | competitive swing bat-speed z (own SD): its upper tail | {"1":-2.12,"5":-1.7,"50":0.04,"95":1.56,"99":2.45} | 261715 | B3 |
| L1.raw_power.effort.whiff | 1 | within-batter P(whiff / swing), adjusted | {"per":"SD of the swing's bat speed","value":0.48,"ci":[0.197,0.762],… | none in the JSON | B3 |
| L1.raw_power.effort.sq_timed | 1 | within-batter P(squared up / contact), adjusted and contact depth held fixed (p… | {"per":"SD","value":-0.784,"ci":[-1.108,-0.458],"n":362} | none in the JSON | B3 |
| L1.raw_power.effort.ev | 1 | within-batter exit speed on balls in play, adjusted (collision: how much of a h… | {"per":"mph of the swing's bat speed","value":0.616,"ci":[0.588,0.645… | none in the JSON | B3 |
| L1.raw_power.speedCost.whiff | 1 | across batters, whiffs per swing (%) | {"per":"mph of mean bat speed","value":1.369,"ci":[1.183,1.566],"n":3… | none in the JSON | B3 |
| L1.raw_power.speedCost.zone_contact | 1 | across batters, zone contact (%) | {"per":"mph","value":-0.997,"ci":[-1.151,-0.834],"n":362} | none in the JSON | B3 |
| L1.raw_power.speedCost.miss_dist | 1 | across batters, miss distance on whiffs (in) | {"per":"mph","value":0.072,"ci":[0.049,0.096],"n":362} | none in the JSON | B3 |
| L1.raw_power.speedCost.sq_contact | 1 | across batters, squared-up per contact (%; provisional) | {"per":"mph","value":-1.561,"ci":[-1.715,-1.376],"n":362} | none in the JSON | B3 |
| L1.raw_power.speedCost.la_sd | 1 | across batters, launch-angle SD (deg), attack angle held fixed | {"per":"mph","value":0.089,"ci":[0.007,0.165],"n":362} | none in the JSON | B3 |
| L1.raw_power.barrelCost.ev | 1 | across batters, mean exit speed in play (mph) | {"per":"mph","value":0.645,"ci":[0.581,0.719],"n":362} | none in the JSON | B3 |
| L1.raw_power.barrelCost.ev_p90 | 1 | across batters, 90th-percentile exit speed (mph) | {"per":"mph","value":0.854,"ci":[0.804,0.899],"n":362} | none in the JSON | B3 |
| L1.raw_power.twoStrike.bat | 1 | two-strike bat-speed change, adjusted, every swing | {"per":"two strikes","value":-1.026,"ci":[-1.13,-0.923],"n":362} | none in the JSON | B3 |
| L1.raw_power.twoStrike.whiff | 1 | two-strike whiff change (points of %), adjusted | {"per":"two strikes","value":-5.921,"ci":[-6.346,-5.524],"n":362} | none in the JSON | B3 |
| L1.raw_power.twoStrike.ev | 1 | two-strike exit-speed change in play, adjusted | {"per":"two strikes","value":0.604,"ci":[0.372,0.821],"n":362} | none in the JSON | B3 |
| L1.two_strike.league | 1 | K % of PAs reaching two strikes, ISO before / after reaching two strikes | 42.11 | 96513 | B3 |
| L1.aggressiveness.zone_swing.tiers | 1 | swings per in-zone pitch (heart + shadowIn), bunts out, %: the 10th / 30th / 70… | {"10":59.85,"30":64.71,"70":70.16,"90":74.53} | 1107 | B4 |
| L1.aggressiveness.fp_swing.tiers | 1 | swings per first pitch (0-0 count), bunts out, %: the 10th / 30th / 70th / 90th… | {"10":20.82,"30":27.2,"70":36.47,"90":42.25} | 1107 | B4 |
| L1.aggressiveness.agg_index.tiers | 1 | mean of z(zone swing %) and z(first-pitch swing %) within season, z: the 10th /… | {"10":-1.31,"30":-0.5,"70":0.56,"90":1.2} | 1107 | B4 |
| L1.swing_path.attack_angle.tiers | 1 | mean attack angle, competitive swings, deg: the 10th / 30th / 70th / 90th perce… | {"10":5.76,"30":8.21,"70":11.66,"90":14.53} | 1107 | B4 |
| L1.swing_path.la.tiers | 1 | mean launch angle, balls in play, deg: the 10th / 30th / 70th / 90th percentiles | {"10":7.46,"30":11.2,"70":15.76,"90":19.2} | 1107 | B4 |
| L1.swing_path.pull.tiers | 1 | pull share (spray 15+ deg to the pull side), balls in play, %: the 10th / 30th … | {"10":32.46,"30":36.72,"70":43.12,"90":47.86} | 1107 | B4 |
| L2.discipline_x_vision.vision_odds_ratio | 2 | odds ratio of chasing an off-speed pitch off the plate, gap tercile V3 over V1,… | [1.4,1.346,1.382] | 158802 | B4 |
| L1.aggressiveness.zone_swing_chase_r | 1 | corr(zone swing %, chase %), batter-seasons (the lean's target; engine in the m… | 0.532 [0.451, 0.606] | 362 | B4 |
| L1.contact.zone_contact_x_bat_speed | 1 | r of zone contact with bat speed, MLB 2024 / 2025 / 2026 | [-0.433,-0.588,-0.573] | 324,309,318 | E2 |
| L1.contact.zone_contact_woba_given_bat_speed | 1 | partial r of zone contact with wOBA holding bat speed, MLB 2024 / 2025 / 2026 | [0.211,0.083,0.133] | 324,309,318 | E2 |
| L1.launch.la_sd_value | 1 | wOBA points per degree of LA SD with popup %, sweet-spot % and bat speed held, … | -4.79 [-7.541, -2.04] | 309 | E2 |
| L3.half_inning.runs | 3 | runs per half-inning P(0), P(1), P(2), P(3+), variance, MLB 2025 | {"0":0.72781,"1":0.14732,"2":0.06888,"3":0.055993} | 43220 | H1 |
| L3.excess.game | 3 | excess share at the game horizon, MLB 2025: CSW %, whiff %, xwOBA against; batt… | {"csw":-0.021573,"whiff":0.1665,"xwoba":0.011533,"bat_xwoba":0.01074,… | 11429 | H1 |
| L3.condition.pit_fb_speed | 3 | AR(1)-plus-noise fit to the starters' fastball-speed residual ACF, 2025: decay … | 0.6 [0.54, 0.64] | 138 | H2 |
| L3.condition.hit_bat_speed | 3 | AR(1)-plus-noise fit to the hitters' bat-speed residual ACF, 2025: decay factor… | 0.88 [0.82, 0.92] | 282 | H2 |
| L3.order.tto3_wOBA | 3 | wOBA points above log5 at the batter's 3rd-or-later time through, same model (a… | 16.139 [-1.5112, 34.761] | 181724 | H3 |
| L3.order.tto3_K | 3 | strikeout percentage points at the 3rd-or-later time through, 2025 | -3.4026 [-4.911, -2.0154] | 181724 | H3 |
| L3.fatigue.75_wOBA | 3 | wOBA points at 75 pitches (order held), 2025 | -11.383 [-28.335, 4.8992] | 181724 | H3 |
| L1.velocity.fb_velo | 1 | mean release speed of fastballs (FF, SI, FC); Session 11 "fastball speed", mph | {"5":89.62,"25":92.14,"50":93.78,"75":95.42,"95":97.81} | 843 | P1 |
| L1.velocity.ff_velo | 1 | mean release speed of four-seamers, mph | {"5":90.82,"25":92.86,"50":94.39,"75":95.92,"95":97.88} | 749 | P1 |
| L1.extension.extension | 1 | mean release extension of fastballs, ft | {"5":5.77,"25":6.2,"50":6.48,"75":6.72,"95":7.16} | 843 | P1 |
| L1.arm_slot.arm_angle | 1 | mean arm angle, every pitch, deg | {"5":16.86,"25":31.31,"50":38.78,"75":45.45,"95":55.23} | 843 | P1 |
| L1.arm_slot.release_z | 1 | mean release height of fastballs, ft | {"5":5.02,"25":5.52,"50":5.81,"75":6.05,"95":6.48} | 843 | P1 |
| L1.arm_slot.release_x | 1 | mean release side of fastballs (sign: positive = toward the pitcher's throwing … | {"5":0.78,"25":1.4,"50":1.88,"75":2.32,"95":3.09} | 843 | P1 |
| L1.arsenal.fb_share | 1 | fastballs (FF, SI, FC) per pitch, % | {"5":37.66,"25":47.7,"50":54.71,"75":61.76,"95":73.69} | 843 | P1 |
| L1.command.meat | 1 | meatball %: share of pitches in a box 0.4 of the plate half-width and 0.4 of th… | {"5":6.38,"25":7.28,"50":8.03,"75":8.82,"95":10.06} | 843 | P1 |
| L1.command.edge | 1 | share of pitches in the shadow, in and out (edge %), % | {"5":39.05,"25":41.07,"50":42.37,"75":43.57,"95":45.4} | 843 | P1 |
| L1.command.waste_z | 1 | share of pitches in the waste zone, % | {"5":5.52,"25":7.08,"50":8.38,"75":9.77,"95":12.22} | 843 | P1 |
| L1.aim.zone | 1 | share of pitches in the zone (heart + shadowIn; zone %), % | {"5":44.33,"25":47.25,"50":49.54,"75":51.81,"95":55} | 843 | P1 |
| L1.command.bb | 1 | walks (and intentional) per plate appearance, % | {"5":4.82,"25":6.53,"50":7.95,"75":9.65,"95":12.31} | 843 | P1 |
| L1.stuff.k | 1 | strikeouts per plate appearance, % | {"5":15.57,"25":19.12,"50":22.32,"75":25.93,"95":31.68} | 843 | P1 |
| L1.stuff.whiff | 1 | whiffs per swing, % | {"5":18.27,"25":22.03,"50":24.92,"75":28.58,"95":33.14} | 843 | P1 |
| L1.stuff.csw | 1 | called strikes plus whiffs per pitch, % | {"5":24.8,"25":26.72,"50":28.19,"75":29.81,"95":32.8} | 843 | P1 |
| L1.velocity.fb_whiff | 1 | whiffs per swing at fastballs (FF, SI, FC), % | {"5":11.88,"25":15.63,"50":18.92,"75":22.58,"95":28.36} | 842 | P1 |
| L1.movement.off_whiff | 1 | whiff % of the non-fastball types, weighted by pitches (Session 11's arsenal ve… | {"5":21.73,"25":27.63,"50":32.09,"75":37.29,"95":44.33} | 817 | P1 |
| L1.deception_retired_.chase | 1 | swings per out-of-zone pitch against (chase against), % | {"5":24.14,"25":26.96,"50":29.07,"75":31.24,"95":34.8} | 843 | P1 |
| L1.deception_retired_.gap | 1 | off-speed chase minus fastball chase against, out of zone (G-READ), pts | {"5":-4.44,"25":2.95,"50":7.4,"75":11.43,"95":17.71} | 838 | P1 |
| L1.contact_suppression.ev | 1 | mean exit speed against, balls in play, mph | {"5":85.61,"25":87.29,"50":88.45,"75":89.33,"95":90.56} | 843 | P1 |
| L1.shape.gb | 1 | ground balls per batted ball against (GB %), % | {"5":32.22,"25":37.85,"50":41.97,"75":46.9,"95":56.27} | 843 | P1 |
| L1.movement.spd_FF | 1 | mean speed of FF (100+ pitches of the type), mph | {"5":90.82,"25":92.86,"50":94.39,"75":95.92,"95":97.88} | 749 | P1 |
| L1.movement.spin_FF | 1 | mean spin rate of FF (100+ pitches of the type), rpm | {"5":2055.13,"25":2210.9,"50":2293.74,"75":2386.42,"95":2535.71} | 749 | P1 |
| L1.movement.ivb_FF | 1 | mean induced vertical break of FF (100+ pitches of the type), in | {"5":10.8,"25":14.11,"50":15.76,"75":16.98,"95":18.65} | 749 | P1 |
| L1.movement.hb_FF | 1 | mean arm-side horizontal break of FF (100+ pitches of the type), in | {"5":2.47,"25":5.8,"50":7.77,"75":10.02,"95":13.55} | 749 | P1 |
| L1.movement.vaa_FF | 1 | mean vertical approach angle of FF (100+ pitches of the type), deg | {"5":-5.48,"25":-5,"50":-4.72,"75":-4.43,"95":-3.99} | 749 | P1 |
| L1.movement.haa_FF | 1 | mean horizontal approach angle (sign flipped for left-handers) of FF (100+ pitc… | {"5":0.12,"25":0.81,"50":1.23,"75":1.69,"95":2.42} | 749 | P1 |
| L1.movement.spd_SI | 1 | mean speed of SI (100+ pitches of the type), mph | {"5":89.94,"25":92.28,"50":93.76,"75":95.46,"95":97.61} | 551 | P1 |
| L1.movement.spin_SI | 1 | mean spin rate of SI (100+ pitches of the type), rpm | {"5":1959.29,"25":2094.39,"50":2192.56,"75":2292.06,"95":2424.3} | 551 | P1 |
| L1.movement.ivb_SI | 1 | mean induced vertical break of SI (100+ pitches of the type), in | {"5":2,"25":6.1,"50":8.58,"75":11.05,"95":14.24} | 551 | P1 |
| L1.movement.hb_SI | 1 | mean arm-side horizontal break of SI (100+ pitches of the type), in | {"5":10.9,"25":13.87,"50":15.23,"75":16.39,"95":17.81} | 551 | P1 |
| L1.movement.vaa_SI | 1 | mean vertical approach angle of SI (100+ pitches of the type), deg | {"5":-6.68,"25":-6.11,"50":-5.78,"75":-5.49,"95":-5.04} | 551 | P1 |
| L1.movement.haa_SI | 1 | mean horizontal approach angle (sign flipped for left-handers) of SI (100+ pitc… | {"5":-0.69,"25":-0.04,"50":0.39,"75":0.83,"95":1.64} | 551 | P1 |
| L1.movement.spd_FC | 1 | mean speed of FC (100+ pitches of the type), mph | {"5":85.14,"25":87.84,"50":89.65,"75":91.03,"95":93.31} | 335 | P1 |
| L1.movement.spin_FC | 1 | mean spin rate of FC (100+ pitches of the type), rpm | {"5":2096.5,"25":2259.88,"50":2369.39,"75":2494.97,"95":2680.54} | 334 | P1 |
| L1.movement.ivb_FC | 1 | mean induced vertical break of FC (100+ pitches of the type), in | {"5":3.71,"25":6.56,"50":8.19,"75":9.83,"95":12.18} | 335 | P1 |
| L1.movement.hb_FC | 1 | mean arm-side horizontal break of FC (100+ pitches of the type), in | {"5":-5.07,"25":-3.33,"50":-1.72,"75":-0.53,"95":1.56} | 335 | P1 |
| L1.movement.vaa_FC | 1 | mean vertical approach angle of FC (100+ pitches of the type), deg | {"5":-7.42,"25":-6.62,"50":-6.04,"75":-5.53,"95":-4.89} | 335 | P1 |
| L1.movement.haa_FC | 1 | mean horizontal approach angle (sign flipped for left-handers) of FC (100+ pitc… | {"5":1.51,"25":2.13,"50":2.56,"75":3.02,"95":3.67} | 335 | P1 |
| L1.movement.spd_SL | 1 | mean speed of SL (100+ pitches of the type), mph | {"5":81.41,"25":84.97,"50":86.39,"75":87.83,"95":89.84} | 516 | P1 |
| L1.movement.spin_SL | 1 | mean spin rate of SL (100+ pitches of the type), rpm | {"5":2081.85,"25":2293.59,"50":2428.88,"75":2570.89,"95":2781.99} | 516 | P1 |
| L1.movement.ivb_SL | 1 | mean induced vertical break of SL (100+ pitches of the type), in | {"5":-3.62,"25":-0.38,"50":1.92,"75":4.1,"95":7.09} | 516 | P1 |
| L1.movement.hb_SL | 1 | mean arm-side horizontal break of SL (100+ pitches of the type), in | {"5":-9.22,"25":-5.57,"50":-3.82,"75":-2.36,"95":-0.64} | 516 | P1 |
| L1.movement.vaa_SL | 1 | mean vertical approach angle of SL (100+ pitches of the type), deg | {"5":-8.76,"25":-8.13,"50":-7.64,"75":-7.24,"95":-6.4} | 516 | P1 |
| L1.movement.haa_SL | 1 | mean horizontal approach angle (sign flipped for left-handers) of SL (100+ pitc… | {"5":1.59,"25":2.4,"50":2.92,"75":3.45,"95":4.43} | 516 | P1 |
| L1.movement.spd_ST | 1 | mean speed of ST (100+ pitches of the type), mph | {"5":77.66,"25":80.73,"50":82.46,"75":84.21,"95":86.76} | 313 | P1 |
| L1.movement.spin_ST | 1 | mean spin rate of ST (100+ pitches of the type), rpm | {"5":2179.94,"25":2424.73,"50":2566.78,"75":2733.12,"95":3000.09} | 313 | P1 |
| L1.movement.ivb_ST | 1 | mean induced vertical break of ST (100+ pitches of the type), in | {"5":-4.56,"25":-1.32,"50":0.82,"75":3.1,"95":6.38} | 313 | P1 |
| L1.movement.hb_ST | 1 | mean arm-side horizontal break of ST (100+ pitches of the type), in | {"5":-17.42,"25":-15.21,"50":-13.58,"75":-11.94,"95":-8.58} | 313 | P1 |
| L1.movement.vaa_ST | 1 | mean vertical approach angle of ST (100+ pitches of the type), deg | {"5":-9.02,"25":-8.29,"50":-7.76,"75":-7.33,"95":-6.68} | 313 | P1 |
| L1.movement.haa_ST | 1 | mean horizontal approach angle (sign flipped for left-handers) of ST (100+ pitc… | {"5":2.96,"25":3.52,"50":4.11,"75":4.6,"95":5.49} | 313 | P1 |
| L1.movement.spd_CU | 1 | mean speed of CU (100+ pitches of the type), mph | {"5":73.66,"25":77.7,"50":79.82,"75":81.67,"95":84.77} | 336 | P1 |
| L1.movement.spin_CU | 1 | mean spin rate of CU (100+ pitches of the type), rpm | {"5":2182.5,"25":2430.16,"50":2582.02,"75":2742,"95":3059.74} | 336 | P1 |
| L1.movement.ivb_CU | 1 | mean induced vertical break of CU (100+ pitches of the type), in | {"5":-16.71,"25":-13.22,"50":-10.19,"75":-7.51,"95":-3.38} | 336 | P1 |
| L1.movement.hb_CU | 1 | mean arm-side horizontal break of CU (100+ pitches of the type), in | {"5":-15.4,"25":-11.45,"50":-8.8,"75":-6.46,"95":-2.85} | 336 | P1 |
| L1.movement.vaa_CU | 1 | mean vertical approach angle of CU (100+ pitches of the type), deg | {"5":-11.01,"25":-10.35,"50":-9.76,"75":-9.17,"95":-8.43} | 336 | P1 |
| L1.movement.haa_CU | 1 | mean horizontal approach angle (sign flipped for left-handers) of CU (100+ pitc… | {"5":1.56,"25":2.21,"50":2.79,"75":3.41,"95":4.5} | 336 | P1 |
| L1.movement.spd_CH | 1 | mean speed of CH (100+ pitches of the type), mph | {"5":80.03,"25":84.48,"50":86.26,"75":88.26,"95":90.84} | 506 | P1 |
| L1.movement.spin_CH | 1 | mean spin rate of CH (100+ pitches of the type), rpm | {"5":1306.89,"25":1581.66,"50":1755.88,"75":1977.65,"95":2213.81} | 505 | P1 |
| L1.movement.ivb_CH | 1 | mean induced vertical break of CH (100+ pitches of the type), in | {"5":-1.38,"25":2.07,"50":4.51,"75":7.39,"95":11.43} | 506 | P1 |
| L1.movement.hb_CH | 1 | mean arm-side horizontal break of CH (100+ pitches of the type), in | {"5":10.1,"25":12.69,"50":14.49,"75":15.87,"95":17.66} | 506 | P1 |
| L1.movement.vaa_CH | 1 | mean vertical approach angle of CH (100+ pitches of the type), deg | {"5":-8.3,"25":-7.72,"50":-7.34,"75":-7.02,"95":-6.54} | 506 | P1 |
| L1.movement.haa_CH | 1 | mean horizontal approach angle (sign flipped for left-handers) of CH (100+ pitc… | {"5":-0.81,"25":-0.13,"50":0.32,"75":0.82,"95":1.6} | 506 | P1 |
| L1.arsenal.size | 1 | starters' types thrown 5%+, 2025 | 4.725 [4.579, 4.877] | 171 | P1 |
| L1.arsenal.top_share | 1 | starters' top pitch share, %, 2025 | {"5":23.46,"25":31.97,"50":39.92,"75":45.79,"95":54.59} | 171 | P1 |
| L1.arsenal.fb_share | 1 | starters' fastball share (FF+SI+FC), %, 2025 | {"5":39.02,"25":49.18,"50":55.1,"75":59.83,"95":70.53} | 171 | P1 |
| L1.arsenal.top_not_fb | 1 | share of starters whose top pitch is not a fastball, 2025 | 0.094 [0.052, 0.14] | 171 | P1 |
| L1.arsenal.ff_share_per_fb_velo | 1 | four-seam share (points) per mph, starters 2025, both on | 1.696 [0.824, 2.509] | 161 | P1 |
| L1.arsenal.ff_share_per_ivb_FF | 1 | four-seam share (points) per in, starters 2025, both on | 1.864 [0.95, 2.864] | 161 | P1 |
| G-READ.gap_sd | 1 | off-speed chase minus fastball chase against, pts, 2025 (SD 6.658) | {"5":-3.48,"25":3.83,"50":7.65,"75":12.19,"95":18.15} | 288 | P1 |
| L1.mastery.FF_v_sd | 1 | FF vertical (induced vertical break) residual SD, in, 2025 (the per-pitch sprea… | 1.641 | 499 | P2 |
| L1.mastery.FF_h_sd | 1 | FF arm-side (horizontal break) residual SD, in, 2025 (the per-pitch spread the … | 2.666 | 499 | P2 |
| L1.mastery.SI_v_sd | 1 | SI vertical (induced vertical break) residual SD, in, 2025 (the per-pitch sprea… | 2.532 | 296 | P2 |
| L1.mastery.SI_h_sd | 1 | SI arm-side (horizontal break) residual SD, in, 2025 (the per-pitch spread the … | 1.683 | 296 | P2 |
| L1.mastery.FC_v_sd | 1 | FC vertical (induced vertical break) residual SD, in, 2025 (the per-pitch sprea… | 2.851 | 169 | P2 |
| L1.mastery.FC_h_sd | 1 | FC arm-side (horizontal break) residual SD, in, 2025 (the per-pitch spread the … | 1.828 | 169 | P2 |
| L1.mastery.SL_v_sd | 1 | SL vertical (induced vertical break) residual SD, in, 2025 (the per-pitch sprea… | 3.07 | 299 | P2 |
| L1.mastery.SL_h_sd | 1 | SL arm-side (horizontal break) residual SD, in, 2025 (the per-pitch spread the … | 2.567 | 299 | P2 |
| L1.mastery.ST_v_sd | 1 | ST vertical (induced vertical break) residual SD, in, 2025 (the per-pitch sprea… | 2.899 | 174 | P2 |
| L1.mastery.ST_h_sd | 1 | ST arm-side (horizontal break) residual SD, in, 2025 (the per-pitch spread the … | 2.482 | 174 | P2 |
| L1.mastery.CU_v_sd | 1 | CU vertical (induced vertical break) residual SD, in, 2025 (the per-pitch sprea… | 3.578 | 190 | P2 |
| L1.mastery.CU_h_sd | 1 | CU arm-side (horizontal break) residual SD, in, 2025 (the per-pitch spread the … | 2.968 | 190 | P2 |
| L1.mastery.CH_v_sd | 1 | CH vertical (induced vertical break) residual SD, in, 2025 (the per-pitch sprea… | 2.933 | 226 | P2 |
| L1.mastery.CH_h_sd | 1 | CH arm-side (horizontal break) residual SD, in, 2025 (the per-pitch spread the … | 2.088 | 226 | P2 |
| L1.mastery.FS_v_sd | 1 | FS vertical (induced vertical break) residual SD, in, 2025 (the per-pitch sprea… | 2.568 | 75 | P2 |
| L1.mastery.FS_h_sd | 1 | FS arm-side (horizontal break) residual SD, in, 2025 (the per-pitch spread the … | 2.377 | 75 | P2 |
| L2.command.zone_share.fb.heart | 2 | fastball share in the heart, %, 2025 | 31.897 [31.592, 32.206] | 124260 | P4 |
| L2.command.zone_share.fb.shadow | 2 | fastball share in the shadow, %, 2025 | 44.474 [44.281, 44.682] | 173256 | P4 |
| L2.command.zone_share.fb.chase | 2 | fastball share in the chase, %, 2025 | 18.772 [18.562, 18.991] | 73128 | P4 |
| L2.command.zone_share.fb.waste | 2 | fastball share in the waste, %, 2025 | 4.858 [4.716, 5.002] | 18925 | P4 |
| L2.command.zone_share.brk.heart | 2 | breaking share in the heart, %, 2025 | 24.712 [24.325, 25.107] | 54630 | P4 |
| L2.command.zone_share.brk.shadow | 2 | breaking share in the shadow, %, 2025 | 39.757 [39.456, 40.065] | 87891 | P4 |
| L2.command.zone_share.brk.chase | 2 | breaking share in the chase, %, 2025 | 23.961 [23.652, 24.277] | 52971 | P4 |
| L2.command.zone_share.brk.waste | 2 | breaking share in the waste, %, 2025 | 11.57 [11.207, 11.93] | 25578 | P4 |
| L2.command.zone_share.off.heart | 2 | off-speed share in the heart, %, 2025 | 18.708 [18.074, 19.357] | 18190 | P4 |
| L2.command.zone_share.off.shadow | 2 | off-speed share in the shadow, %, 2025 | 41.791 [41.257, 42.259] | 40633 | P4 |
| L2.command.zone_share.off.chase | 2 | off-speed share in the chase, %, 2025 | 28.317 [27.783, 28.844] | 27532 | P4 |
| L2.command.zone_share.off.waste | 2 | off-speed share in the waste, %, 2025 | 11.184 [10.7, 11.675] | 10874 | P4 |
| L2.locating.zone_by_count.0-0 | 2 | zone % at 0-0, 2025 | 55.092 [54.716, 55.474] | 182662 | P4 |
| L2.locating.zone_by_count.0-1 | 2 | zone % at 0-1, 2025 | 46.108 [45.642, 46.568] | 92234 | P4 |
| L2.locating.zone_by_count.0-2 | 2 | zone % at 0-2, 2025 | 32.461 [31.785, 33.19] | 47866 | P4 |
| L2.locating.zone_by_count.1-0 | 2 | zone % at 1-0, 2025 | 56.311 [55.863, 56.786] | 68976 | P4 |
| L2.locating.zone_by_count.1-1 | 2 | zone % at 1-1, 2025 | 51.237 [50.695, 51.761] | 71386 | P4 |
| L2.locating.zone_by_count.1-2 | 2 | zone % at 1-2, 2025 | 38.524 [37.953, 39.112] | 69621 | P4 |
| L2.locating.zone_by_count.2-0 | 2 | zone % at 2-0, 2025 | 60.136 [59.404, 60.906] | 23219 | P4 |
| L2.locating.zone_by_count.2-1 | 2 | zone % at 2-1, 2025 | 57.917 [57.352, 58.452] | 36654 | P4 |
| L2.locating.zone_by_count.2-2 | 2 | zone % at 2-2, 2025 | 47.635 [47.062, 48.162] | 59416 | P4 |
| L2.locating.zone_by_count.3-0 | 2 | zone % at 3-0, 2025 | 62.957 [61.84, 64.069] | 7143 | P4 |
| L2.locating.zone_by_count.3-1 | 2 | zone % at 3-1, 2025 | 62.739 [61.897, 63.629] | 14930 | P4 |
| L2.locating.zone_by_count.3-2 | 2 | zone % at 3-2, 2025 | 59.888 [59.255, 60.508] | 35802 | P4 |
| L1.locating.adj_zone_sd | 1 | zone % adjusted for mix and count, pts, 2025 (SD 3.159) | {"5":-4.515,"50":0.311,"95":5.389} | 289 | P4 |
| L1.command.scatter_ratio.brk_fb | 1 | location spread brk/fb, strike-intent counts, 2025 | 1.073 [1.056, 1.09] | 253 | P4 |
| L1.command.scatter_ratio.off_fb | 1 | location spread off/fb, strike-intent counts, 2025 | 1.074 [1.049, 1.099] | 124 | P4 |
| L1.command.scatter_ratio.brk_off | 1 | location spread brk/off, strike-intent counts, 2025 | 0.993 [0.955, 1.029] | 77 | P4 |
| L1.command.spread.fb | 1 | fastball location spread per axis, ft, strike-intent counts, 2025 (scatter + in… | {"5":0.601,"25":0.659,"50":0.7,"75":0.748,"95":0.836} | 586 | P4 |
| L1.command.spread.brk | 1 | breaking location spread per axis, ft, strike-intent counts, 2025 (scatter + in… | {"5":0.615,"25":0.692,"50":0.751,"75":0.817,"95":0.912} | 262 | P4 |
| L1.command.spread.off | 1 | off-speed location spread per axis, ft, strike-intent counts, 2025 (scatter + i… | {"5":0.575,"25":0.674,"50":0.733,"75":0.796,"95":0.907} | 126 | P4 |
| P5.ev_D.half | 3 | exit-speed residual after the full model, split-half 2025 | 0.269 [0.044, 0.432] | 289 | P5 |
| P5.ev_D.sd_true | 3 | true SD of the exit-speed residual after the full model, mph (2024 / 2025 / 202… | 0.5101 | 289 | P5 |
| P5.ev_R.half | 3 | exit-speed residual after the reduced model (speed, location, count, batter), s… | 0.408 [0.233, 0.544] | 289 | P5 |
| P5.ev_R.sd | 3 | SD across pitcher-seasons of the reduced-model exit-speed residual, mph, 2025 | 1.11 | 289 | P5 |
| P5.ev_raw.y2y | 3 | exit speed against, year to year 2024 to 2025 (Session 11: 0.51) | 0.536 [0.387, 0.658] | 163 | P5 |
| P5.gb_D.half | 3 | ground-ball-share residual after the full model, split-half 2025 | 0.477 [0.331, 0.59] | 289 | P5 |
| P5.gb_D.sd_true | 3 | true SD of the ground-ball-share residual after the full model, share (2024 / 2… | 0.0279 | 289 | P5 |
| P5.gb_raw.sd | 3 | SD across pitcher-seasons of the ground-ball share against, 2025 | 0.079 | 289 | P5 |
| P5.gb_R.half | 3 | ground-ball-share residual after the reduced model, split-half 2025 | 0.703 [0.616, 0.772] | 289 | P5 |
| P6.across.whiff.2024 | 1 | whiff per swing (pts) per mph of primary-fastball speed, across | 1.0373 [0.8483, 1.254] | 275 | P6 |
| P6.across.chase.2024 | 1 | chase % (pts) per mph of primary-fastball speed, across | 0.2367 [0.0968, 0.3835] | 275 | P6 |
| P6.across.k.2024 | 1 | K % (pts) per mph of primary-fastball speed, across | 1.0154 [0.7972, 1.26] | 275 | P6 |
| P6.across.bb.2024 | 1 | BB % (pts) per mph of primary-fastball speed, across | 0.1837 [0.0575, 0.2914] | 275 | P6 |
| P6.across.ev.2024 | 1 | exit speed (mph) per mph of primary-fastball speed, across | 0.0511 [-0.049, 0.1345] | 275 | P6 |
| P6.across.rv.2024 | 1 | run value (runs / 100 pitches) per mph of primary-fastball speed, across | 0.0791 [0.0438, 0.1207] | 275 | P6 |
| P6.across.whiff.2025 | 1 | whiff per swing (pts) per mph of primary-fastball speed, across | 0.8556 [0.6747, 1.0549] | 288 | P6 |
| P6.across.chase.2025 | 1 | chase % (pts) per mph of primary-fastball speed, across | 0.2473 [0.1017, 0.3921] | 288 | P6 |
| P6.across.k.2025 | 1 | K % (pts) per mph of primary-fastball speed, across | 0.9361 [0.7454, 1.132] | 288 | P6 |
| P6.across.bb.2025 | 1 | BB % (pts) per mph of primary-fastball speed, across | 0.2088 [0.1013, 0.3011] | 288 | P6 |
| P6.across.ev.2025 | 1 | exit speed (mph) per mph of primary-fastball speed, across | 0.0649 [-0.0264, 0.151] | 288 | P6 |
| P6.across.rv.2025 | 1 | run value (runs / 100 pitches) per mph of primary-fastball speed, across | 0.0693 [0.0246, 0.1192] | 288 | P6 |
| P6.across.whiff.2026 | 1 | whiff per swing (pts) per mph of primary-fastball speed, across | 0.9736 [0.7528, 1.1982] | 277 | P6 |
| P6.across.chase.2026 | 1 | chase % (pts) per mph of primary-fastball speed, across | 0.3477 [0.2022, 0.4907] | 277 | P6 |
| P6.across.k.2026 | 1 | K % (pts) per mph of primary-fastball speed, across | 1.148 [0.9159, 1.4526] | 277 | P6 |
| P6.across.bb.2026 | 1 | BB % (pts) per mph of primary-fastball speed, across | 0.1556 [0.0509, 0.265] | 277 | P6 |
| P6.across.ev.2026 | 1 | exit speed (mph) per mph of primary-fastball speed, across | 0.0895 [-0.0215, 0.2008] | 277 | P6 |
| P6.across.rv.2026 | 1 | run value (runs / 100 pitches) per mph of primary-fastball speed, across | 0.0778 [0.0341, 0.1229] | 277 | P6 |
| P6.game.whiff.2024 | 1 | whiff per swing (pts) per mph of primary-fastball speed, game | 1.499 [1.1885, 1.8625] | 274 | P6 |
| P6.game.chase.2024 | 1 | chase % (pts) per mph of primary-fastball speed, game | 0.9229 [0.5874, 1.256] | 274 | P6 |
| P6.game.k.2024 | 1 | K % (pts) per mph of primary-fastball speed, game | 2.2452 [1.8037, 2.6458] | 274 | P6 |
| P6.game.bb.2024 | 1 | BB % (pts) per mph of primary-fastball speed, game | -0.4738 [-0.7399, -0.2362] | 274 | P6 |
| P6.game.ev.2024 | 1 | exit speed (mph) per mph of primary-fastball speed, game | -0.0246 [-0.2093, 0.1522] | 274 | P6 |
| P6.game.rv.2024 | 1 | run value (runs / 100 pitches) per mph of primary-fastball speed, game | 0.2918 [0.1689, 0.4111] | 274 | P6 |
| P6.game.whiff.2025 | 1 | whiff per swing (pts) per mph of primary-fastball speed, game | 1.4655 [1.1339, 1.7839] | 286 | P6 |
| P6.game.chase.2025 | 1 | chase % (pts) per mph of primary-fastball speed, game | 1.1138 [0.8196, 1.3952] | 286 | P6 |
| P6.game.k.2025 | 1 | K % (pts) per mph of primary-fastball speed, game | 2.3885 [1.9814, 2.7859] | 286 | P6 |
| P6.game.bb.2025 | 1 | BB % (pts) per mph of primary-fastball speed, game | -0.4412 [-0.7208, -0.1473] | 286 | P6 |
| P6.game.ev.2025 | 1 | exit speed (mph) per mph of primary-fastball speed, game | -0.0919 [-0.2697, 0.0728] | 286 | P6 |
| P6.game.rv.2025 | 1 | run value (runs / 100 pitches) per mph of primary-fastball speed, game | 0.2179 [0.1082, 0.3323] | 286 | P6 |
| P6.game.whiff.2026 | 1 | whiff per swing (pts) per mph of primary-fastball speed, game | 1.6734 [1.3219, 2.0605] | 275 | P6 |
| P6.game.chase.2026 | 1 | chase % (pts) per mph of primary-fastball speed, game | 1.1783 [0.8767, 1.4804] | 275 | P6 |
| P6.game.k.2026 | 1 | K % (pts) per mph of primary-fastball speed, game | 2.4978 [2.1246, 2.8841] | 275 | P6 |
| P6.game.bb.2026 | 1 | BB % (pts) per mph of primary-fastball speed, game | -0.618 [-0.8448, -0.3995] | 275 | P6 |
| P6.game.ev.2026 | 1 | exit speed (mph) per mph of primary-fastball speed, game | -0.0615 [-0.2382, 0.1001] | 275 | P6 |
| P6.game.rv.2026 | 1 | run value (runs / 100 pitches) per mph of primary-fastball speed, game | 0.3084 [0.1986, 0.4203] | 275 | P6 |
| P6.y2y.whiff.2024 | 1 | whiff per swing (pts) per mph, same pitcher 2024 -> 2025 | 1.6434 [1.0325, 2.2182] | 162 | P6 |
| P6.y2y.chase.2024 | 1 | chase % (pts) per mph, same pitcher 2024 -> 2025 | 0.7732 [0.1376, 1.4443] | 162 | P6 |
| P6.y2y.k.2024 | 1 | K % (pts) per mph, same pitcher 2024 -> 2025 | 1.6135 [1.0102, 2.264] | 162 | P6 |
| P6.y2y.bb.2024 | 1 | BB % (pts) per mph, same pitcher 2024 -> 2025 | -0.3284 [-0.6143, -0.0334] | 162 | P6 |
| P6.y2y.ev.2024 | 1 | exit speed (mph) per mph, same pitcher 2024 -> 2025 | -0.296 [-0.6757, 0.0562] | 162 | P6 |
| P6.y2y.rv.2024 | 1 | run value (runs / 100 pitches) per mph, same pitcher 2024 -> 2025 | 0.2497 [0.0811, 0.4299] | 162 | P6 |
| P6.y2y.whiff.2025 | 1 | whiff per swing (pts) per mph, same pitcher 2025 -> 2026 | 1.6752 [1.1668, 2.1814] | 172 | P6 |
| P6.y2y.chase.2025 | 1 | chase % (pts) per mph, same pitcher 2025 -> 2026 | 0.698 [0.1181, 1.2167] | 172 | P6 |
| P6.y2y.k.2025 | 1 | K % (pts) per mph, same pitcher 2025 -> 2026 | 1.939 [1.3211, 2.5488] | 172 | P6 |
| P6.y2y.bb.2025 | 1 | BB % (pts) per mph, same pitcher 2025 -> 2026 | -0.3143 [-0.6729, 0.028] | 172 | P6 |
| P6.y2y.ev.2025 | 1 | exit speed (mph) per mph, same pitcher 2025 -> 2026 | 0.0299 [-0.2254, 0.2813] | 172 | P6 |
| P6.y2y.rv.2025 | 1 | run value (runs / 100 pitches) per mph, same pitcher 2025 -> 2026 | 0.1578 [0.0133, 0.3015] | 172 | P6 |
| P6.sep.fe.whiff.2025 | 1 | secondaries' whiff per swing per mph of the day's fastball, own speed held | 0.0173 [0.013, 0.0218] | 288 | P6 |
| P6.sep.fe.rv.2025 | 1 | secondaries' runs per 100 pitches per mph of the day's fastball, own speed held | 0.09 [-0.05, 0.23] | 288 | P6 |
| L2.mirror.velocity_timing | 2 | oriented corner double ratio of sq over log5 (2025) | 0.985 [0.89, 1.096] | 69735 | X1 |
| L2.mirror.velocity_discipline | 2 | oriented corner double ratio of chase over log5 (2025) | 1.026 [0.923, 1.129] | 104997 | X1 |
| L2.mirror.velocity_contact | 2 | oriented corner double ratio of whiff over log5 (2025) | 1 [0.883, 1.118] | 102268 | X1 |
| L2.mirror.movement_contact | 2 | oriented corner double ratio of whiff over log5 (2025) | 0.951 [0.83, 1.077] | 102526 | X1 |
| L2.mirror.movement_vision | 2 | oriented corner double ratio of oo_chase over log5 (2025) | 1.004 [0.887, 1.147] | 54917 | X1 |
| L2.mirror.movement_launch | 2 | oriented corner double ratio of sq over log5 (2025) | 0.976 [0.88, 1.099] | 69919 | X1 |
| L2.mirror.slot_vision | 2 | oriented corner double ratio of oo_chase over log5 (2025) | 0.954 [0.825, 1.074] | 54917 | X1 |
| L2.mirror.slot_timing | 2 | oriented corner double ratio of sq over log5 (2025) | 1.01 [0.901, 1.126] | 69919 | X1 |
| L2.mirror.command_discipline | 2 | oriented corner double ratio of chase over log5 (2025) | 0.989 [0.894, 1.1] | 105313 | X1 |
| L2.mirror.command_contact | 2 | oriented corner double ratio of whiff over log5 (2025) | 1.042 [0.921, 1.173] | 102526 | X1 |
| L2.mirror.command_launch | 2 | oriented corner double ratio of sq over log5 (2025) | 0.966 [0.862, 1.077] | 69919 | X1 |
| X2.r_stuff_location | 2 | r(Stuff, Location) per pitcher-season, 2025 | -0.089 [-0.194, 0.011] | 289 | X2 |
| X2.stuff.half | 2 | stuff split-half (Spearman-Brown), 2025 | 0.993 [0.99, 0.994] | 289 | X2 |
| X2.stuff.y2y.2024 | 2 | stuff year to year 2024 -> 2025 | 0.884 [0.831, 0.923] | 163 | X2 |
| X2.stuff.y2y.2025 | 2 | stuff year to year 2025 -> 2026 | 0.88 [0.837, 0.914] | 172 | X2 |
| X2.stuff.ladder | 1 | stuff, runs per 100 pitches, 2025 | {"5":-0.487,"25":-0.206,"50":-0.003,"75":0.218,"95":0.614} | 289 | X2 |
| X2.loc.half | 2 | loc split-half (Spearman-Brown), 2025 | 0.791 [0.734, 0.837] | 289 | X2 |
| X2.loc.y2y.2024 | 2 | loc year to year 2024 -> 2025 | 0.683 [0.599, 0.76] | 163 | X2 |
| X2.loc.y2y.2025 | 2 | loc year to year 2025 -> 2026 | 0.748 [0.687, 0.802] | 172 | X2 |
| X2.loc.ladder | 1 | loc, runs per 100 pitches, 2025 | {"5":-0.118,"25":0.082,"50":0.242,"75":0.378,"95":0.579} | 289 | X2 |
| X2.pit.half | 2 | pit split-half (Spearman-Brown), 2025 | 0.923 [0.902, 0.94] | 289 | X2 |
| X2.pit.y2y.2024 | 2 | pit year to year 2024 -> 2025 | 0.765 [0.682, 0.823] | 163 | X2 |
| X2.pit.y2y.2025 | 2 | pit year to year 2025 -> 2026 | 0.754 [0.678, 0.806] | 172 | X2 |
| X2.pit.ladder | 1 | pit, runs per 100 pitches, 2025 | {"5":-0.411,"25":-0.079,"50":0.162,"75":0.39,"95":0.888} | 289 | X2 |
| X2.slope.FF.speed | 1 | Stuff of a FF, runs per 100 pitches per 1 mph, holding the other nine physics t… | 0.1617 | 54831 | X2 |
| X2.slope.FF.ivb | 1 | Stuff of a FF, runs per 100 pitches per 1 in, holding the other nine physics te… | 0.2104 | 54831 | X2 |
| X2.slope.FF.hb | 1 | Stuff of a FF, runs per 100 pitches per 1 in (arm side +), holding the other ni… | -0.0231 | 54831 | X2 |
| X2.slope.FF.ext | 1 | Stuff of a FF, runs per 100 pitches per 1 ft, holding the other nine physics te… | 0.1177 | 54831 | X2 |
| X2.slope.FF.d_speed | 1 | Stuff of a FF, runs per 100 pitches per 1 mph, holding the other nine physics t… | 0.002 | 54831 | X2 |
| X2.slope.SI.speed | 1 | Stuff of a SI, runs per 100 pitches per 1 mph, holding the other nine physics t… | 0.1217 | 26881 | X2 |
| X2.slope.SI.ivb | 1 | Stuff of a SI, runs per 100 pitches per 1 in, holding the other nine physics te… | -0.0617 | 26881 | X2 |
| X2.slope.SI.hb | 1 | Stuff of a SI, runs per 100 pitches per 1 in (arm side +), holding the other ni… | 0.1034 | 26881 | X2 |
| X2.slope.SI.ext | 1 | Stuff of a SI, runs per 100 pitches per 1 ft, holding the other nine physics te… | 0.213 | 26881 | X2 |
| X2.slope.SI.d_speed | 1 | Stuff of a SI, runs per 100 pitches per 1 mph, holding the other nine physics t… | -0.0763 | 26881 | X2 |
| X2.slope.FC.speed | 1 | Stuff of a FC, runs per 100 pitches per 1 mph, holding the other nine physics t… | 0.0443 | 12644 | X2 |
| X2.slope.FC.ivb | 1 | Stuff of a FC, runs per 100 pitches per 1 in, holding the other nine physics te… | 0.0305 | 12644 | X2 |
| X2.slope.FC.hb | 1 | Stuff of a FC, runs per 100 pitches per 1 in (arm side +), holding the other ni… | -0.0907 | 12644 | X2 |
| X2.slope.FC.ext | 1 | Stuff of a FC, runs per 100 pitches per 1 ft, holding the other nine physics te… | 0.0341 | 12644 | X2 |
| X2.slope.FC.d_speed | 1 | Stuff of a FC, runs per 100 pitches per 1 mph, holding the other nine physics t… | -0.1277 | 12644 | X2 |
| X2.slope.SL.speed | 1 | Stuff of a SL, runs per 100 pitches per 1 mph, holding the other nine physics t… | 0.1505 | 24633 | X2 |
| X2.slope.SL.ivb | 1 | Stuff of a SL, runs per 100 pitches per 1 in, holding the other nine physics te… | 0.0528 | 24633 | X2 |
| X2.slope.SL.hb | 1 | Stuff of a SL, runs per 100 pitches per 1 in (arm side +), holding the other ni… | -0.0465 | 24633 | X2 |
| X2.slope.SL.ext | 1 | Stuff of a SL, runs per 100 pitches per 1 ft, holding the other nine physics te… | -0.0952 | 24633 | X2 |
| X2.slope.SL.d_speed | 1 | Stuff of a SL, runs per 100 pitches per 1 mph, holding the other nine physics t… | -0.265 | 24633 | X2 |
| X2.slope.ST.speed | 1 | Stuff of a ST, runs per 100 pitches per 1 mph, holding the other nine physics t… | 0.0316 | 13224 | X2 |
| X2.slope.ST.ivb | 1 | Stuff of a ST, runs per 100 pitches per 1 in, holding the other nine physics te… | 0.0558 | 13224 | X2 |
| X2.slope.ST.hb | 1 | Stuff of a ST, runs per 100 pitches per 1 in (arm side +), holding the other ni… | -0.0302 | 13224 | X2 |
| X2.slope.ST.ext | 1 | Stuff of a ST, runs per 100 pitches per 1 ft, holding the other nine physics te… | -0.2954 | 13224 | X2 |
| X2.slope.ST.d_speed | 1 | Stuff of a ST, runs per 100 pitches per 1 mph, holding the other nine physics t… | -0.0708 | 13224 | X2 |
| X2.slope.CU.speed | 1 | Stuff of a CU, runs per 100 pitches per 1 mph, holding the other nine physics t… | 0.031 | 15719 | X2 |
| X2.slope.CU.ivb | 1 | Stuff of a CU, runs per 100 pitches per 1 in, holding the other nine physics te… | 0.0145 | 15719 | X2 |
| X2.slope.CU.hb | 1 | Stuff of a CU, runs per 100 pitches per 1 in (arm side +), holding the other ni… | -0.0188 | 15719 | X2 |
| X2.slope.CU.ext | 1 | Stuff of a CU, runs per 100 pitches per 1 ft, holding the other nine physics te… | 0.1235 | 15719 | X2 |
| X2.slope.CU.d_speed | 1 | Stuff of a CU, runs per 100 pitches per 1 mph, holding the other nine physics t… | -0.0617 | 15719 | X2 |
| X2.slope.CH.speed | 1 | Stuff of a CH, runs per 100 pitches per 1 mph, holding the other nine physics t… | 0.0504 | 18324 | X2 |
| X2.slope.CH.ivb | 1 | Stuff of a CH, runs per 100 pitches per 1 in, holding the other nine physics te… | -0.0565 | 18324 | X2 |
| X2.slope.CH.hb | 1 | Stuff of a CH, runs per 100 pitches per 1 in (arm side +), holding the other ni… | 0.0702 | 18324 | X2 |
| X2.slope.CH.ext | 1 | Stuff of a CH, runs per 100 pitches per 1 ft, holding the other nine physics te… | 0.0086 | 18324 | X2 |
| X2.slope.CH.d_speed | 1 | Stuff of a CH, runs per 100 pitches per 1 mph, holding the other nine physics t… | -0.1794 | 18324 | X2 |
| X2.slope.FS.speed | 1 | Stuff of a FS, runs per 100 pitches per 1 mph, holding the other nine physics t… | 0.055 | 5505 | X2 |
| X2.slope.FS.ivb | 1 | Stuff of a FS, runs per 100 pitches per 1 in, holding the other nine physics te… | -0.0346 | 5505 | X2 |
| X2.slope.FS.hb | 1 | Stuff of a FS, runs per 100 pitches per 1 in (arm side +), holding the other ni… | 0.0385 | 5505 | X2 |
| X2.slope.FS.ext | 1 | Stuff of a FS, runs per 100 pitches per 1 ft, holding the other nine physics te… | 0.2312 | 5505 | X2 |
| X2.slope.FS.d_speed | 1 | Stuff of a FS, runs per 100 pitches per 1 mph, holding the other nine physics t… | -0.1217 | 5505 | X2 |
| L3.guardrail.FF_up.vaa_x_aa | 3 | four-seamers up, 2025: whiff %, popup %, fly-ball %, run value per 100 pitches … | {"50":28.739} | 26365 | X3 |
| L3.guardrail.SI_down.vaa_x_aa | 3 | sinkers down, 2025 (tables SI_down_raw_2025_*, SI_down_height_2025_*; n in each) | {"50":13.446} | 7616 | X3 |
| L1.air.pitch_break_ratio | 1 | break magnitude at Coors over elsewhere (density ratio 0.82) | 0.80408 [0.79661, 0.81297] | 14120 | X3 |
| L2.platoon.by_type | 2 | opposite-hand whiff lift by pitch type, 2025 (table platoon_by_type_2025) | {"50":0.97882} | 336698 | X3 |
| L2.stretch.fastball_share | 2 | fastball share change with runners on, points, within pitcher and count | -2.27 [-2.8204, -1.7215] | 206271 | X3 |
| L2.value.contact_zone | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.1629 [0.06206, 0.2616] | 546 | X4 |
| L2.value.contact_sq | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.4099 [0.2938, 0.5123] | 546 | X4 |
| L2.value.raw_power | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.6736 [0.5631, 0.7899] | 546 | X4 |
| L2.value.timing | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | -0.04479 [-0.1121, 0.0332] | 546 | X4 |
| L2.value.launch | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.09842 [0.01529, 0.18] | 546 | X4 |
| L2.value.swing_path | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.1315 [0.0512, 0.2027] | 546 | X4 |
| L2.value.discipline | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.1254 [0.02727, 0.2178] | 546 | X4 |
| L2.value.vision | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.05154 [-0.02198, 0.1277] | 546 | X4 |
| L2.value.aggressiveness | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.07475 [-0.015, 0.1698] | 546 | X4 |
| L2.value.speed | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.144 [0.05, 0.2309] | 546 | X4 |
| L2.value.baserunning | 2 | runs a team-game per +10 points (whole lineup), MLB 2024-26 pooled pairs | 0.03258 [-0.04312, 0.1147] | 546 | X4 |
| L2.value.velocity | 2 | runs a team-game per +10 points (whole staff), MLB 2024-26 pooled pairs | 0.2555 [0.1605, 0.3833] | 337 | X4 |
| L2.value.extension | 2 | runs a team-game per +10 points (whole staff), MLB 2024-26 pooled pairs | 0.03503 [-0.06244, 0.1241] | 337 | X4 |
| L2.value.movement | 2 | runs a team-game per +10 points (whole staff), MLB 2024-26 pooled pairs | 0.2791 [0.1502, 0.3651] | 337 | X4 |
| L2.value.command | 2 | runs a team-game per +10 points (whole staff), MLB 2024-26 pooled pairs | -0.05173 [-0.1399, 0.03788] | 337 | X4 |
| L2.value.fielding | 2 | runs a team-game per +10 points | 0.1199 [0.08861, 0.1464] | 371 | X4 |
| L2.value.framing | 2 | runs a team-game per +10 points | 0.067 [0.04719, 0.08502] | 86 | X4 |

## Claude's defaults (this file)
- The ledger verdict of G-KN is "inconclusive" (the state.md ruling says only "too thin to calibrate on").
- A ruling that agrees with the frozen verdict is still listed in the "Why" column when it adds a reading the spec needs (G-HZN.inning, G-HZN-adj, G-TTO, G-ADAPT, G-SOFT, G-STUFF).
- The consumer column is one hand-keyed line per gate (code table), from each gate's consequence and brief; "tooling only" marks plumbing checks.
- Rule text is cut at 140 characters, values at 70; the JSONs hold the full text.
- Targets show their first of value, slope, mean, p, per, var, table; a table target prints "(table)".
