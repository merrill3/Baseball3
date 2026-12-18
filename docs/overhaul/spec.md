# The ratings overhaul's spec: the rating math (signed off)

*Status: **signed off by the owner, Dec 11, 2026** (all six decisions in section 6 as recommended: "1 yes, 2 yes, 3 yes, 4 yes, 5 yes, 6 yes"). Drafted by the architect, Dec 11. It is written from `docs/overhaul/ledger.md` (60 gates: 21 pass, 36 fail, 3 inconclusive; every 2026 replication done by H4). Nothing in `js/core/` changes until the owner signs it off; Phase 2 (R2.0–R2.5) builds it. Numbers carry their n; "per +10" means runs a team-game when a whole lineup (or staff) gains 10 rating points (1 SD = 12.2 points), X4's unit. Section 6 holds the owner's decisions.*

---

## 1. The principles (from the ledger)

1. **Each rating owns physics, never a value.** A rating moves one or two physical quantities (bat speed, spatial error, fastball speed, spin, scatter...); runs come out of the engine. The overall prices what those physics are worth, measured, not set (the influence map, R2.5).
2. **Size every rating to MLB's value ladder** (X4, corrected for survivorship by H1), not to the old equal-value rule (about 0.45 per +10 each), retired by the charter.
3. **No interaction hooks.** The five synergy pairs fail (X4, G-SYN 0 of 5); the eleven mirroring cells are additive only (X1, 0 of 11; placebo passes); VAA × attack angle only adds (X3). Interactions that exist come from the physics (G-SEP's fastball-speed lift on secondaries is a physical term, not a pair).
4. **No hidden state layers in Phase 3 on this evidence.** Condition: a real speed state but no effect on run value (G-COND fail, n 102 pitcher-seasons); Form: none (G-FORM fail, both seasons); inning and 2–3-inning clustering: none beyond the engine (G-HZN.inning fail; .short fails in 2026, p 0.030, n 4,192 pitcher-games); opposition adaptation: none (G-ADAPT fail, −0.4 [−3.6, 2.3] xwOBA points per meeting tier, n 181,724 PA). Phase 3 shrinks to an optional cosmetic speed state (section 7).

## 2. The batter's ratings

| Rating | Stored? | Owns (physics) | MLB value per +10 (X4 / H1) | Ledger basis |
|---|---|---|---|---|
| **Raw Power** | yes | bat speed (mean and top); the Statcast collision 1.23 × bat + 0.23 × pitch; the effort cost | 0.67 [0.56, 0.79] (tier A) | B3: all four cost knobs refit to MLB (G-RP fail: `SWING.effort` about 24× too big, n 362) |
| **Contact** (split back out of Barrel in R2.2s, owner's choice Dec 12) | yes | the spatial *where* error (`contactSd`: zone contact, whiffs, fouls), its share of the temporal error (`timingSd`) and handling velocity (`timingTop`) | zone contact 0.16 [0.06, 0.26] (tier A with squared-up) | R2.2s's split; G-SQ's held r against zone contact (R2.2s, R2.2e) |
| **Barrel** (Timing merged in, 6.1; Contact split back out, R2.2s) | yes | **the squared-up residual** (`bat.square`, owner's choice; its own table since R2.2c) | squared-up 0.41 [0.29, 0.51] (tier A) | G-SQ pass (SB 0.51, n 362; owned by the spatial block, partial R² 0.24 vs 0.03) |
| ~~Timing~~ (merged into Barrel, 6.1) | no | temporal error (`timingSd`, `timingTop`; Contact's since R2.2s) | −0.04 [−0.11, 0.03] (tier D); H1's 100+ PA check −1.14 runs per SD (survivorship doesn't move it) | B1: a stable trait (SB 0.78) worth about 0; H1: no edge against 95+ (whiffs per inch of error −1.23 [−1.38, −1.08] lower, n 328,553 swings) |
| **Launch** | yes | the vertical plane: LA spread, vertical where-error, popups; and horizontal spray on a mishit (`sprayNoise`, Launch's since R2.0b) | 0.10 [0.02, 0.18] (C) | E2: G-E2-LAUNCH inconclusive (said so); LA-spread value as a target |
| **Bat Control** | no (display) | the rollup of Contact, Barrel and Launch (`B3.ratings.batControl`, R2.2f; weights 0.24 / 0.61 / 0.15 by MLB's value per +10, Claude's default until R2.5's influence map); shown on the player page, not in the overall | — | charter rule 3 |
| **Swing Path** | yes (continuous) | mean attack angle → launch angle | 0.13 [0.05, 0.20] (C); Lift +3.8 runs per 600 PA per SD (B4, n 1,107) | owner's choice: Lift slightly better, sized to MLB, costs kept; X4-SWPATH inconclusive (within-hitter 1.15 [−0.46, 4.31], n 546) so B4's size stands |
| **Vision** (was Recognition) | yes | Gate 1's read against movement and slot | 0.05 [−0.02, 0.13] (C, at the floor) | G-LAY pass weakly: a plain log5 of Discipline and Vision is about right (n 69,458) |
| **Discipline** | yes | the swing/take decision on location | 0.13 [0.03, 0.22] (C) | G-AGG pass: low Discipline leans Aggressive, `aggLean` > 0 (MLB r 0.53, engine 0.37) |
| **Aggressiveness** | tendency | zone swing % | 0.07 [−0.02, 0.17]; not in the overall (a tendency) | — |
| **Speed** | yes | sprint speed (running, a fielder's top speed) | 0.14 [0.05, 0.23] (C) | B1: for fielders, Range (the jump) carries most of the reach, Speed a smaller share |
| **Baserunning** | yes | reads, jumps, sends beyond Speed | 0.03 [−0.04, 0.11] (D) → the floor (6.4) | Speed × Baserunning pair retired (6.2) |

**Refits the ledger names (R2.2, Layer 1):** `SWING.effort`, `speedCost`, `barrelCost`, `twoStrike` to B3's MLB slopes; popups (engine 11.7 % against 6.8) and LA spread (33° against 28) to B1's ladders; `sprayNoise` to its owner (6.1).

**Generation (R2.4):** `GEN.hitLinks` (Contact with Raw Power −0.5, Vision −0.4, Discipline −0.35) are what make Contact look worthless (E2: Contact's raw r with wOBA −0.09, +0.23 with the links off, n 1,867); the physics alone gives MLB's zone-contact × bat-speed trade-off (−0.53 against MLB's −0.43 to −0.59). Decided in 6.5 (owner's choice): cut to MLB's size.

## 3. The pitcher's ratings

| Rating | Stored? | Owns (physics) | MLB value per +10 | Ledger basis |
|---|---|---|---|---|
| **Velocity** (+ **Extension** add-on) | yes | fastball speed and extension → per-pitcher `flightMs`; the four ripples (decision window, timing window, speed separation, collision) | Velocity 0.26 [0.16, 0.38] (B; starters 0.38, n 219); Extension 0.04 [−0.06, 0.12] (D) priced only through `flightMs` | G-VELO pass (1.47 whiff points per mph within, n 286); G-VELO-engine fail: the engine's across-pitcher whiff slope 1.07 against MLB's 0.86, K slope 1.6× → re-size (R2.1); G-SEP pass: +1.73 whiff points per mph of that day's fastball on secondaries (lift 1.13, replicated) as the physical term |
| **Movement** (display) | no | rollup of the stored movement inputs (structure: 6.6) | 0.28 [0.15, 0.37] (B) | G-MOV fail → structure B (spin is the pitcher-level factor: 0.43 of the residual variance; Ride / Break / Gyro are not pitcher-level, median cross-type |r| 0.24) |
| **Spin** (6.6) | yes | pitcher-level spin capacity → every pitch's break | inside Movement's 0.28 | P2 |
| **Mastery** (per pitch) | yes | the pitch's residual shape and polish (1.6–3.6 in of break SD, year to year 0.73–0.96) | inside Movement's 0.28 | P2 |
| **Command** | yes | one scatter (dense at the aim point, size ∝ 1 / Command); breaking ≈ off-speed, both about 7 % wider than fastballs (an upper bound) | about 0.08 (H1: walks 0.09, Location 0.06 per +10 on 100+ BF; X4's 0 was survivorship) — section 6.3 | G-SCAT fail (one scatter, not three steps); G-STUFF pass: Stuff / Location r −0.09 / −0.13 (n 289 / 277) as the engine's target |
| **Zone intent** | hidden | each pitcher's zone % beyond mix, count and stuff (replaces Aim) | not priced (a style) | G-AIM pass: 64 % of adjusted zone % left, split-half 0.77, year to year 0.61 / 0.62 (n 289 / 172) |
| **Arm Slot** | yes (tendency) | release height and side → ride, sweep, approach angles, the platoon split | no rarity term (G-SLOT fail: 0.08 [−0.07, 0.22] runs per 9 per SD, n 289); its value comes through the physics (6.6) | P3: ride r 0.72 with arm angle; platoon gap shrinks with a lower slot |
| **Craftiness** | yes | sequencing and tunneling (`pitch pairs`: chase lift 1.18 after a matched early path, H3, descriptive) | not measurable (no proxy) → the floor | — |
| **Stamina** | yes | the quadratic fade; innings | priced by innings, not per batter faced | H3: the game's fade and familiarity are inside MLB's intervals (no refit in size); the strikeout mix by order is a target (MLB's K % falls through the order, −3.4 points by the 3rd time, n 181,724; the engine's falls with pitch count instead) |
| **Shape** (per pitch) | hidden | the leftover ground-ball tilt after break and approach angle | small, carries value (owner's choice) | G-SHAPE: SB 0.48, true SD about 2.8 GB points |

**Removed:** Deception and `pit.soft` (G-SOFT and G-SOFT-xw fail, replicated: contact suppression emerges, MLB's residual SB 0.27, true SD 0.51 mph; the engine's 0.82 is nearly all `pit.soft`); Aim (G-AIM → zone intent); the five synergy pairs; the knuckleball (G-KN, parked).

**Physics added (R2.1 / R2.3):** air density on movement (G-AIR: Coors 0.80 against 0.82 for the density ratio); platoon from break side (G-PLAT); the scoring-position fastball-share drop (X3: −4.3 points with runners in scoring position) in the pitch-mix rules; day-to-day fastball-speed variation (engine 0.17 mph SD against MLB's 0.68, P6), which is also the cosmetic Condition (section 7).

## 4. Fielding

Fielding as X4 measures it is worth 0.12 [0.09, 0.15] per +10 (n 371) and Framing 0.07 [0.05, 0.09] for catchers (n 86); both priced by position as today. Range (the jump: reaction plus burst beyond speed) carries most of a fielder's reach and Speed a smaller share (B1: standardized betas 0.87–1.11 against 0.07–0.24).

## 5. The overall

- **Weights:** each counted rating's weight in `B3.overall` is its measured worth per +10 in the engine after Phase 2 (the influence map), checked against MLB's column above; a rating outside MLB's interval fails R2.5 (a stop, not a note). Tendencies (Aggressiveness, Swing Path's direction, zone intent, Arm Slot) are not counted, except Swing Path's Lift edge (owner's choice) and the slot's physics, which come in through the ratings they move.
- **The floor:** section 6.4.
- **Anchor:** 50 for a league-average regular, starter and reliever (owner's choice, item 9); roles priced by role (starters by innings and Stamina).
- **Tiers on the player page** (display): A ≥ 0.30, B 0.15–0.30, C 0.05–0.15, D under 0.05 per +10 (X4's tiers).

## 6. The owner's decisions (owner's choices, Dec 11; each was the architect's recommendation)

### 6.1 Timing: merged into Contact (with a new name) or kept?
**Amended Dec 12 (owner's choice):** Barrel splits into **Contact** (bat to ball: the spatial miss, the timing spread, handling velocity) and **Barrel** (quality: squared-up), because the two skills are separate in MLB (r about 0.49) and both carry value; Timing stays merged. Built in R2.2s (`phase2-r22.md`).

**Decided (owner's choice): merge.** Timing is a real, stable trait (SB 0.78) but worth about 0 in both seasons (−0.04 per +10, n 546) and survivorship doesn't explain it away (H1, 100+ PA); it has no edge against velocity (H1, n 328,553 swings); its main lever, squaring up, already moved to Contact. One rating then owns "barrel to ball" in space and time. To keep the texture (some hitters are early, some late), the temporal error keeps a small hidden per-player spread drawn independently (not counted in the overall). **Name (owner's choice):** **Barrel** ("Barrel" + "Launch" roll up into Bat Control). Other options: Feel, Touch. Velocity's timing ripple then bites through Barrel.

### 6.2 The synergy pairs
**Decided (owner's choice): retire all five.** None shows an interaction in MLB (0 of 5; Contact × Raw Power leans negative and its interval excludes the engine's size in the product form). The nearest miss, Speed × Baserunning (share 0.15 [−0.01, 0.29], n 546), is about the engine's own size; keeping it alone isn't worth a special case.

### 6.3 Command's weight
**Decided (owner's choice): about 0.08 per +10 (tier C)**, the middle of H1's two survivorship-corrected readings (walks 0.09, Location 0.06; walks' interval [0.01, 0.21] runs per 9 per SD, n 231 pitchers on 100+ BF). It is not a set weight: Command owns the scatter, and R2.5 checks the engine's measured worth lands in 0.05–0.15. X4's "about 0" (on 250+ BF) is a survivorship artifact: bad-command pitchers don't reach 250.

### 6.4 The value floor
**Decided (owner's choice): 0.05 per +10** (tier C's bottom) for every stored, counted rating, so none is a dump stat. Where MLB's own interval reaches the floor, the engine sizes that rating up to it: Baserunning (0.03 [−0.04, 0.11]), Vision (0.05), Extension (0.04, through `flightMs`). Craftiness and Stamina, which have no MLB proxy, are built to sit at or above it. **Exception (owner's choice, Dec 18, 2026): Game Calling (the catcher's rating, R2.3) isn't held to the floor; it's sized at its measured worth.** Timing is gone if 6.1 merges it; otherwise it would need the floor against MLB's own reading (pushback: that would be the one rating sized against the data).

### 6.5 Flagged, not asked before: the generation's rating links
**Decided (owner's choice): cut `GEN.hitLinks` to MLB's size** (R2.4 fits them to the stat-level target, zone contact × bat speed −0.43 to −0.59), since the physics already makes the trade-off. This changes a Session 31 owner's choice, replacing that choice.

### 6.6 Flagged, not asked before: Movement's sub-ratings and Arm Slot's price
Part 2 locked Movement as three pitcher-level sub-ratings (Ride, Break, Gyro) and Arm Slot priced by role. The data say otherwise: movement is pitcher-level only through **spin** (G-MOV, structure B), and slot rarity has no measurable value (G-SLOT). **Decided (owner's choice):** store **Spin** (pitcher-level) and per-pitch **Mastery**; Ride, Break and Gyro become each pitch's shape coordinates (shown on the pitch card, derived); Movement stays the display rollup. Arm Slot stays a tendency whose worth comes through the ride, sweep, approach angles and platoon split it makes, with no rarity or role premium. Both replace locked Part 2 items.

## 7. Phase 3, resized

Only an optional, cosmetic **speed state** survives: starters' fastball speed carries across starts (φ 0.60 per start, state SD 0.48 mph, innovation 0.38; n 138) and hitters' bat speed (φ 0.88 per game, state SD 0.73 mph; n 282). It moves whiffs and K − BB (about +1 point per mph) but not run value. R2.1's day-to-day speed variation may make it unnecessary. No Form, no inning momentum, no opposition adaptation.

## 8. Inconclusive gates this spec leans on (said so, per plan 8.3)
- **X4-SWPATH:** Lift's size rests on B4's cross-section (+3.8 runs per 600 PA per SD), not on the within-hitter check (inconclusive).
- **G-E2-LAUNCH:** Launch's value is X4's 0.10 per +10; E2 couldn't flag a stage.
- **G-TTO:** the order and pitch count are not refit in size (the engine sits inside MLB's intervals, which are ±18 wOBA points wide); only the strikeout mix is a target.

## 9. Calibration targets for R2.5 (the stops)
Each with its n in the ledger's targets table (331 rows): the value ladder above (each rating inside MLB's interval, or at the floor); the pitch-type guardrail (run value per 100 pitches by type, X2's tables); Stuff / Location r about −0.1; the strikeout mix by order (H3); the Velocity whiff and K slopes (P6); B1's batter ladders (popups, LA spread, pull); runs 4.3–4.6 a team-game.
