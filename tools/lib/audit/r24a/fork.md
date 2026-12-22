# R2.4a: the rule, written before any number (phase2-r24.md 3.4 as changed by 3.4a; 3.4a wins where they differ)

Goal **movement, try 1 of 2**. Branch `claude/r24a-spin`, from `ac7dedc` (`js/` checksum 709832db). Everything here is **Claude's
default** unless it quotes the packet. No gate or band changes after this file is committed. A gate found wrong as written is
said so in the report and judged as written.

## 1. Seeds
Fit and every choice **104, 105, 106**. Noise check **107-112**, the unchanged engine only. Judge **113-118**, read once, the build and
the head on the same seeds. Nothing is refitted after the judge. Drift check on the pinned base's own seeds (58-60; pitch ladder
58-63). Paired worth: seed strings `r24a-<seed>`.

## 2. What is read, the same on both sides
- **Unit:** a pitcher-season-type with **250+ pitches and 80+ swings** and an arm angle. MLB: caches v2 + v3, 2021-26, KC pooled into
  CU, **SL is the slider only** (no sweeper anywhere). Engine: one season a seed, regular season, through a hook on `pitch.resolve`.
- **Whiff %** = whiffs / swings, **foul tips not counted as whiffs** on MLB's side (they stay swings; the engine has none).
- **Season terms:** each variable less its season x type mean over the units used (each engine seed is a season). Squares are
  computed first. Regressions are ordinary least squares, each unit weight 1.
- **Intervals:** 95 % bootstrap over pitchers, 1,000 draws, regressions refitted in each. Engine pitchers are clustered as seed + id.
- **Ride slope:** whiff points an inch of ivb with velocity, arm angle and hb held (four-seamers).
- **Spread:** sqrt(variance of whiff % between units - mean of p(1-p)/swings), by type.
- **Seam slope:** whiff points a seam inch with velocity, ivb, hb, arm angle, its square and spin efficiency held (R2.4m's set A).
  MLB: seam inches = hypot(ivb, hb) x sin(movement axis - measured axis), left-handers flipped, from Savant's spin-direction board,
  efficiency = the board's active spin. Engine: seam inches = the draw itself (z x the type's SD); efficiency = the pitch's own.

## 3. The build
1. **Seam part:** a new own draw `m` (from the id, never saved) x `MOVE.seam[type]` = FF 0.96, SI 1.59, FC 1.32, SL 2.45, CU 2.28, CH 2.28,
   FS 1.88 inches along [hb_n, -ivb_n] / |n|. Counts in the break, the hooks and the approach angle like any inch.
2. **The spread budget** by type and axis: Spin and efficiency as today; seam; Mastery's inches at SD `MOVE.mIn[type]` on the quality line;
   then the own draw refilled to today's `sd`. Every variance at least 0. `step` and `unit` unchanged, and what reads them.
3. **`MOVE.play[type]`:** the *where* spread x exp(play x mz - c); mz = Mastery steps / `stepsSd`, untouched by fatigue.
4. **Four-seamer:** `moveSd` split: the usual move (this throw's less its scatter) to `usualSd` = f x [0.3, 0.8]; the throw's move over the
   usual one keeps [0.3, 0.8]. At f = 1 it is today's engine exactly.
5. **Seam term:** the same spread x exp(k x seam inches), FF and SL only.
6. **`B3.tune.moveParts`:** spin and seam inches from R2.4m's per-type law. Not shown anywhere.

**Levers and ranges** (nothing else is fitted):
| lever | range | fitted to |
|---|---|---|
| `mIn.FF` | 0.4 to 1.57 (start 0.8) | gates 1, 5, hangers |
| `mIn` others | half of the most that fits, to the most that fits (SI 1.71, FC 1.58, SL 2.63, CU 2.57, CH 1.28, FS 1.44; start there) | gates 5 and 2 |
| f (usual exponents) | 0 to 1 | gate 1 |
| `play` by type | 0 to 0.25 | gate 2 (then gate 5) |
| k, FF / SL | 0 to +0.15 / -0.15 to 0 an inch | gate 4's slopes |
| c by type | free | the level only |

**`c` (scope default):** starts where the league's mean factor is 1 on 104-106. Because the other parts (f, k, less Mastery in the inches)
also move a type's level, c is then moved so each type's league whiff % on 104-106 is the head's (within 0.3 points). It is the only level
key (3.4a). Option not taken: c at mean factor 1 only, the level left to drift.

## 4. Step 0: the reach check (an edited copy of `js/core/` outside git)
Seed 104: `mIn.FF` 0.4 / 0.8 / 1.2 x f 0 / 0.25 / 0.5, `play` solved for gate 2 at each. The best two points on 105 and 106; then secant
steps inside the ranges are allowed on 104-106 (at most six more rounds). **The reach stop:** if no point read on 104-106 pooled passes
gates 1, 2, 3, 5 and the hanger rows together, stop: no `js/` change, no strike, the report says what would reach.

## 5. The gates (judged on 113-118)
1. **Ride:** the pooled four-seam slope inside MLB's 2021-26 interval.
2. **Spread:** each type's SD within 15 % of MLB's or within 2 SE of the difference (bootstrap, both sides), whichever is wider. A type
   outside that band at the head passes if it is no farther from MLB than the head is on the same seeds.
3. **Movement held:** each type's SD of ivb and of hb between units (season means removed) within 5 % of the head's, or the difference inside
   2 SE (said when used); the means within 0.2 in.
4. **Seams:** the FF and SL slopes inside MLB's 2021-26 intervals. The draws' SD within 10 % of target is a build test. No other
   type has a seam term.
5. **Mastery's worth:** all pitches' Mastery at 50 +- 12.2 (one draw SD), paired replays (`tools/lib/value.js`), half the difference in runs a
   team-game, six samples: the build's mean within 20 % of the head's. By type, Mastery 70 against 40 with the inches made equal
   (`mIn` 0 in the tool's sandbox) must give more whiffs for 70, for all seven types; sizes reported.
6. **The league,** the six-seed mean:
   - absolute: runs 4.3-4.6, HR 1.049-1.231, K % 21.85-23.15 (the bands of R2.3's judges, `r23j3s2/rule.md`);
   - BB %, whiff % and BABIP as drift against the head on the same seeds, band 3.5 x SD x sqrt(2 / 6), the SD from the noise check
     (charter 5.6's level rule: these have no fixed band here).
   - **Hanger rows** (`R21f.hanger.*`, pitch ladder): a row whose head mean over the seeds 58-63 is inside MLB's interval must stay inside
     at the build's mean on 58-63. Not exempt. (Head: all, FF, SI, SL, CU, CH, FS inside; FC 1.228 just outside 1.221.)
   - **The ladders:** `driftcheck.js` against `base-r24.json` (both ladders, seed 58). Passes if the unnamed flagged ladder values are at
     most 1 % of those compared (the base's own rule) . Exempt and listed: `L1.movement.*`, `L1.mastery.*`, `R21f.eff_link.*`, `P3 ff_ride`,
     `X3 FF_*`.
7. **Tests and cost:** `test.js`, `gametest.js 1000 7`, `seasontest.js`, `boot-check.js` pass; a season's time at most 5 % over the head's
   (alternating single runs on an idle machine, median of three each).

**The noise check (charter 5.6), before the judge:** the head on 107-112. Each season-read part (gates 1, 2, 3, 4 and the league) is centred on
its own six-seed mean; 10,000 sets of six drawn with replacement; the share of sets whose mean leaves any band's half-width (differences
against the head use sqrt(2) x the noise). Over 1 in 10: every such band widens by one factor until it is not. Written to `out/noise.md` and
committed before the judge. MLB's intervals are never narrowed.

## 6. The fork
All seven pass -> ship on the branch for the architect's merge. Any miss on the judged seeds -> try 1 used, `js/` put back to the head, the
candidate kept as a patch here, and for each miss: what, by how much, why. The reach stop -> no strike.

## 7. Read, not gated
Spin's and efficiency's worth (paired), starters' innings and Stamina, the pitch mix, SI's and FC's launch angle, the VAA slope, SI's
ride slope, K % spread between pitchers, the ledger, and the share of units beyond 2.5 SD by type and axis (backlog item 22).
