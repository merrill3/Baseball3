# R2.4a, the re-run: the whole rule, written before any number of this run

`phase2-r24.md` 3.4, 3.4a, 3.4b and 3.4c put in one place (a later one wins). Goal **movement, still try 1 of 2** (the first run stopped at
its reach check, `state.md` 418). Branch `claude/r24a-spin2`, from `16cf328` (`js/` checksum 709832db). No gate or band changes after this file
is committed; a gate found wrong as written is said so in the report and judged as written. Marked **(D)**: where the packet leaves a
detail open and this file settles it (Claude's default).

## 1. Seeds
| Use | Seeds |
|---|---|
| Fit and the reach check | 104, 105, 106 |
| Noise check, the unchanged engine only | 107-112 |
| Judge, build and head on the same seeds, read once, nothing refitted after | 113-118 |
| The changeup's hanger row only, beside the judge's | 119-124 |
| Ladders (the pinned base's own reference seed, not fresh) | 58 |

One season (2,430 games) a seed. Paired worths: 800 games a sample, sample strings `r24a-<seed>`.

## 2. What is read, the same on both sides
- **Unit:** a pitcher-season-type with **250+ pitches and 80+ swings** and an arm angle. MLB: 2021-26, KC in CU, SL is the slider only.
  Engine: one season a seed, regular season, `r24a/season.js` plus each unit's mean rpm.
- **Whiff %** = whiffs / swings; MLB's foul tips are swings, not whiffs (the engine has none).
- Each variable less its season x type mean (an engine seed is a season); least squares, each unit weight 1; intervals: 95 % bootstrap over
  pitchers, 1,000 draws (seed + id on the engine's side).
- **Ride slope:** whiff points an inch of ivb; velocity, arm angle, hb held. **Seam slope:** whiff points a seam inch; velocity, ivb, hb, arm
  angle, its square, spin efficiency held. **Spread:** sqrt(variance of whiff % between units - mean of p(1-p)/swings).
- **Per SD (gates 8, 8b, 9):** the slope x the SD of the part of the variable that the held ones don't explain, each side on its own SD (as
  `r24arch/spinworth/read.py` read MLB's numbers).

## 3. The build
`r24a/candidate.patch` (point E: the seam draw `MOVE.seam`, `mIn`, `mMid`, `play`, `playC`, `seamPlay`, the split of the four-seamer's
`moveSd`, `moveParts`), with two four-seam changes:
1. **`mIn.FF` = 0:** Mastery adds no inches to the four-seamer; its own draws take the room (every axis's variance at least 0, a test).
2. **`MOVE.spinPlay.FF`:** the *where* spread x exp(spinPlay x z); z = (Spin's part of the rpm + the pitch's own rpm draw) / the type's
   rpm SD in `MOVE.model`, without the fade. No other type.

| Lever | Range | Start | Fitted to |
|---|---|---|---|
| f: `TYPE.FF.usualSd` = f x [0.3, 0.8] | 0 to 0.4 | 0.1 | gates 1, 9 |
| `play.FF` | 0.05 to 0.08 | .07 | gates 2, 5 |
| `spinPlay.FF` | 0 to 0.05 | .03 | gates 8, 8b |
| `seamPlay` FF / SL | 0 to 0.15 / -0.15 to 0 | E's .02 / -.028 | gate 4 |
| g: `TYPE.CH.usualSd` = g x [0.5, 0] | 0 to 1 | 1 (today's) | CH's hanger, only if it reads above 2.7 on 104-106 |
| `playC` by type | free | E's | each type's league whiff % at the head's; the only level key |
| every other type's `mIn`, `play`; `seam`, `mMid` | fixed at E's | | |

## 4. Gates
"Head": the unchanged engine on the same seeds. Judged on 113-118 pooled unless a line says otherwise.
1. **Ride:** the four-seam slope inside MLB's **0.75 to 1.12**.
2. **Spread:** each type's SD within 15 % of MLB's or 2 standard errors of the difference (both sides' bootstrap), whichever is wider. MLB: FF
   4.79, SI 3.64, FC 5.83, SL 7.73, CU 7.22, CH 7.05, FS 8.68. A type outside that at the head passes if it is no farther from MLB than the head.
3. **Movement held.** *SD:* each type's SD of ivb and of hb between units within 5 % of the head's, or inside 2 standard errors of the difference
   (said when used). *Mean:* the same pitchers on both sides (the unit counts on both, same seed), the mean difference within **0.10 in**, each
   type and axis. *Mix:* each type's share of all pitches within **0.5 points** of the head's.
4. **Seams:** the slopes inside MLB's intervals, FF **+0.39 to +0.97**, SL **-1.13 to -0.55**. (The draw's SD within 10 % of `MOVE.seam` is a test.)
5. **Mastery's worth:** every pitch's Mastery at 50 +- 12.2, paired replays, half the difference in runs a team-game, the mean over the
   judge's six samples within **20 %** of the head's on the same samples. **Direction:** for each of the seven types, Mastery 70 against 40
   with that type's `mIn` at 0 (equal movement), the same targets and random numbers, gives more whiffs a swing at 70. **(D)** Mastery's
   effect on the throw's scatter stays on, as in the first run's rule; the same with it switched off is printed.
6. **The league and what must not be lost**
   - runs a team-game **4.3 to 4.6**, HR **1.049 to 1.231**, K % **21.85 to 23.15**;
   - BB %, whiff %, BABIP: the build less the head within 3.5 x the head's seed SD x sqrt(2 / 6), the SDs from 107-112: **0.2750, 0.8953, 0.0052**
     (already printed in `r24a/out/noise.txt` for the same engine and seeds). On three seeds x sqrt(2).
   - **Hanger rows** (runs per 100 pitches, least-breaking tenth less most-breaking; the mean over the seeds), inside MLB's interval: all 0.953 to
     1.503, FF 1.182 to 2.076, SI 0.656 to 1.810, SL -0.345 to 1.012, CU 0.099 to 1.950, FS -2.198 to 1.605. **CH: at most 2.51 on the twelve seeds
     113-124.** FC is printed, not judged; the changeup's build less head is printed, not judged.
   - **The ladders:** `driftcheck.js` against `drift/base-r24.json`, both ladders on seed 58: the unnamed flagged ladder values at most 1 % of those
     compared. Named beforehand (exempt, listed in the report): `L1.movement.*`, `L1.mastery.*`, `R21f.eff_link.*`, `P3 ff_ride`, `X3 FF_*`.
7. **Tests and cost:** `test.js`, `gametest.js 1000 7`, `seasontest.js`, `e2e/boot-check.js` pass; a season's time at most 5 % over the head's
   (alternating single runs, idle machine, median of three each). A test is changed only where it pins a number this packet moves on
   purpose, each listed.
8. **Spin rate:** four-seam whiff points per SD of the unit's mean rpm, velocity and arm angle held, inside MLB's **0.72 to 1.23**.
   **8b:** with ivb and hb held too, inside **0.04 to 0.52**.
9. **Efficiency:** four-seam, per SD, velocity, arm angle and rpm held, inside **-0.10 to 1.21**.

**The manager's test** (a Mastery-75 slider "about as often", within 0.03): read over 12 fixture ids, **(D)** `HOM-SP-1` to `HOM-SP-12` (the test
starter's id with a number), on the head and the build. The build's mean difference inside 0.03: the test becomes that mean with the same
0.03, listed as a test change. Outside: the CPU mix's `moveExpect` leaves the seam part out and it is read again.

## 5. The reach check (an edited copy of the repo outside git; no `js/` change before it passes)
The start, then **at most four fitting rounds** (a round: levers changed once, all three seeds played). **(D)** Changing `playC` is a change of
levers like any other. A point passes if it itself passes, on 104-106: gates 1, 2, 3, 4, 5 (worth on three samples, all seven directions), 8,
8b, 9, the league lines of 6, and the hanger rows but CH and FC. Not the ladders. CH is printed; above 2.7, g is used in the next round. The
first point that passes is the build's. None passes: **the reach stop**, no `js/` change, no strike, the report says what would reach.

## 6. The noise check, before the judge
The head on 107-112. Every season-read part (gates 1, 2, 3's SDs, 4 with the draw as a placebo, 8, 8b, 9 and 6's league lines) centred on its
own six-seed mean; 10,000 sets of six drawn with replacement, each mean's spread x sqrt(6/5); a part read against the head carries sqrt(2) x
the noise. The share of sets with any part outside its half-width; over 1 in 10, one common factor (steps of .05) on every band until it
isn't. **MLB's intervals (1, 4, 8, 8b, 9) are never widened;** their half-widths stay as they are inside the check. Gate 3's means are left out.
**Factor over 1.5, or no factor that gets there: stop and report before the judge.** **(D)** The hanger rows' own noise is printed beside it and
widens nothing (counting it could only loosen the rest).

## 7. The fork
Every gate passes -> ship on the branch for the architect's merge. **Any miss on the judged seeds -> try 1 used,** `js/` back at the head, the
candidate a patch here, and for each miss: what, by how much, why. The reach stop or the noise stop -> no strike.

## 8. Read, not gated
Spin's and efficiency's paired worth; starters' pitches; the pitch mix; SI's and FC's launch angle; the VAA slope; SI's ride slope; K % spread
between pitchers; the share of units beyond 2.5 SD by type and axis.

## 9. The architect's prediction (3.4b)
1, 3, 4, 5, 8 and 9 pass; gate 2 on the four-seamer is the risk (it reads high when f rises), then the changeup's hanger row.
