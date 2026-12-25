# Each pitch type at the bat, the build: method and predictions, written before any count or game of mine

*Dec 25, 2026 (UTC). Brief: `docs/overhaul/r24/04b21-build.md`. Known to me when I wrote this: 502 to 504a, the stored tables of `r24-04b21/out` (`played.txt`, `rule-u1.txt`), the stored verdicts of `w2`, and the code of `expect()` and `resolve()`. No MLB pitch counted, no game read by me. (`w2`'s seasons 104 to 106 were being replayed in the background as the starting point; the first half's numbers for `v1` on `u1` are known.)*

## 1. Method
1. **Rehearse first.** Loose games (made-up leagues, no season's seed) are recorded in the form the rule reads, so all 490 pitch lines, the brief's gates and the league's lines can be read before a season is played. `w2`'s loose games against its own stored seasons say how far to trust the level; after that only the CHANGE from `w2` on the same leagues is used, added to `w2`'s seasons (504: 489 to 496 and 104 to 106).
2. **Refit on `w2` in 503's order,** by arithmetic on `w2`'s own swings: middle, slope, edges, chase, reach and fair core by type; then launch, then loss in loose games; then `squareOff`.
3. **`TYPE.*.lift` and `SWING.evSd`:** `lift` is refitted to MLB's launch by type. `evSd` (a die on exit speed): MLB's spread of exit speed among balls of the same swing, place and depth can't be split into a die and a cause, so it is read against the spread of the best-met balls.
4. **Not a trick, before any season:**
   a. *Between two types:* one pitch slid in steps from one type's usual speed and movement to another's, under both names. Read: misses, exit speed, launch. A jump is the gap between the two names at the same pitch. MLB's own jump at matched speed and movement beside it. If the table jumps, the numbers are read off the pitch's own speed and movement (a blend of the eight types by how near it is) and not off its name.
   b. *A better pitch:* one pitch's grade up by one spread, `w2` and the new point on the same swings, by type. If chase makes it grow, the new part of chase is taken out of the grade's reach.
   c. *MLB 2021 to 2023,* read once at the end: exit speed and misses by type. Bat speed isn't known there.
5. **Every gate that can't be met, every pair that can't both hold, and every gate that can't be read: one message to the architect** before building on.
6. Expected numbers here, then 104 to 106 (two settings at most), then 497 to 504 once.

## 2. Predictions
| | Odds |
|---|---|
| `w2`'s loose games give its stored seasons' pitch lines the same verdict on 95 % or more of the 490 | 60 % |
| Of `w2`'s ten lines out on 489 to 496, the refit mends six or more in loose games | 55 % |
| The refit breaks four or more lines that `w2` holds | 65 % |
| Pitch lines, 8 or fewer, can be met at all by a refit aimed at MLB's types only | 35 % |
| They can be met if the fit also aims at those lines | 65 % |
| `v1`'s table played on `w2` as it is keeps misses by height under 1.3 | 60 % |
| `v1`'s table played on `w2` leaves exit speed by type more than .4 off (slow swings already soften slow pitches) | 70 % |
| Changeups' loss comes out smaller than `v1`'s 1.44 | 75 % |
| Four-seamers at the bottom 12.0 or less in loose games | 75 % |
| Homers: changeups, splitters, curves and sinkers all in the rule's bands | 40 % |
| Run value by type, worst .25 or less | 45 % |
| Barrel +.17 to +.25 with `squareOff` near .22 | 60 % |
| Doubles under the stop of 1.65 | 60 %; BABIP under .300: 75 % |
| The table by name jumps between types by more than MLB does | 85 % |
| Reading the numbers off speed and movement mends it without losing a gate | 50 % |
| `v1`'s sinker and sweeper chase makes a better pitch worth more than 1.3 times what it was | 65 % |
| On 2021 to 2023 misses by type hold as well as on 2024 to 2026 (within .3 points) | 65 %; exit speed (within .2 mph) 60 % |
| At least one gate of the brief can't be met or read as written | 65 % |
| Every gate on 104 to 106, first setting | 15 %; second 30 % |
| Every gate on 497 to 504 | 20 % |

## 3. Changed on the way (before any trial season)
- *Dec 25, 10:14 UTC, the architect:* the trial settings (two at most) are played on **489 to 496**, not 104 to 106: `w2`, `v2` and today's engine are stored there, and 104 to 106 read .002 to .003 low on BABIP. Tools that only know 104 to 106 are read only beside `w2` on the same three. If misses by height, strikeouts and sinkers' homers can't all hold: send the trade, don't keep refitting.

## 4. The architect's ruling (Dec 25, 10:51 UTC), before any trial season
Asked because misses by height and strikeouts can't both hold here (called third strikes are .43 short of MLB in `w2`: umpire .11, places .16, takes .13, pitches seen .04; no lever of this step reaches them).
- **The point:** halfway between `n8` and `n9` (`arms/n10.json`).
- **Misses by height** stays 1.3 (the big test wants 1.15, and 11.04 for four-seamers at the bottom).
- **Strikeouts swinging** gated on its own band. **All strikeouts** recorded, owned by 4b20; level = `w2`'s mean over 20 stored seasons (22.22) + the paired change; expected about 21.9; the big test's floor is 21.90. **Stop if the paired change is worse than -.45.**
- **Pitch lines** 8 or fewer, with `j strikeouts`, `k together` and `g K%` counted as one; the plain count beside it.
- **Between two types:** no jump added by this step's numbers; say how steep the slide is. **A better pitch:** .75 to 1.25 times `w2`.
- **Then** 489 to 496 in pairs with `w2`; if it holds, once on 497 to 504. If misses by height or the pitch lines miss, one more setting; after that, write to the architect.

## 5. Expected numbers, written before `n10` plays 489 to 496 (Claude's default)
Levels are `w2`'s own on those eight seasons (stored) plus the paired change on loose leagues 911 to 914; range = about two errors. For 497 to 504 the same numbers with half as much room again, `w2`'s 20-season mean as the level.

| Number | `w2`, 489-496 | Change | Expected | Range | Odds of its gate |
|---|---|---|---|---|---|
| Misses by height and type (pooled) | 2.88 | -1.6 | 1.28 | 1.10 to 1.50 | 55 % |
| Four-seamers at the bottom | 17.3 | -5.7 | 11.6 | 11.1 to 12.1 | 90 % |
| Strikeouts, all (recorded; stop at -.45) | 22.20 | -.33 | 21.87 | 21.7 to 22.05 | 88 % no stop |
| Strikeouts swinging | 17.46 | -.25 | 17.2 | 17.0 to 17.4 | 98 % |
| Homers CH / FS / CU / SI | 2.83 / 2.54 / 3.86 / 3.01 | +.44 / +.55 / +.75 / -.15 | 3.28 / 3.05 / 4.6 / 2.86 | .15 (FS .3) | 70 / 90 / 98 / 90 %, all four 55 % |
| Exit speed by type, out | - | - | 0 or 1 | 0 to 2 | 90 % |
| Run value by type, worst | - | - | .18 | .13 to .25 | 90 % |
| Homers / runs / BABIP / doubles | 1.141 / 4.46 / - / - | .00 / -.05 / -.003 / -.035 | 1.145 / 4.41 / .290 / 1.59 | .02 / .05 / .0015 / .025 | 90 % together |
| Pitch lines, the three strikeout lines as one | 10 | -1 | 9 | 6 to 12 | 45 % |

All of the gates on the first go: 25 %. With one more setting: 45 %. Then again on 497 to 504, if they held: 45 %.
Measured before: Barrel, ten points, `n10` +.228 (.024) against `w2` +.093 (.024), same 24 x 600 games (band .17 to .25). MLB 2021-23, never fitted: misses by height `n10` 1.46 off, `w2` 3.19; exit speed .27 and .62.

## 6. After `n10`, before `n11` plays any season
`n10` on 489 to 496: 3 pitch lines out, misses by height 1.21 pooled, all strikeouts -.22 from `w2`, every gate of the ruling holds. **But one of 4b22's own gates fails, found in paired games before freezing:** one SD of Swing Path adds 1.71 points of misses (gate 2.1 to 2.9, `w2` 2.19 on the same games). High less low, 8.3 (gate 8 to 11), also shrank. Cause: the refit mended the average miss, and both answers act as multipliers on it.
**`n11`, the second and last setting:** `n10` with `SWING.pathMiss` 1.10 (fast) and 1.21 to 1.32 (slow) times, `SWING.highLow.sd` .2859 to .334. Only how far hitters differ moves. A first try (`pathMiss` 1.15 and 1.28 to 1.45) gave +2.36 misses but -.033 runs (.019), so it was cut to 70 % before any season; paired games then read misses +2.20, homers +.202, runs +.035 (.014).
**Expected on 489 to 496:** as `n10` within chance (pitch lines 3 to 8, 85 % to hold; misses by height 1.21, .06 either way, 90 %; strikeouts 21.98, .1; the rest within one error); high less low about 9.5. All gates: 75 %. **On 497 to 504:** pitch lines 7, 4 to 11, 65 %; misses by height 1.25, 1.1 to 1.45, 65 %; all 50 %.

## 7. The second ruling (11:38 UTC): freeze `n11`, play 497 to 504 once
If Barrel lands in .17 to .25, or within one error of an edge. Every gate stays, changeups' homers at 3.226 included; the best estimate of that number is `n10` and `n11` together, 3.32. No third setting. Played beside it on the same seeds: today's engine (the rule needs it) and `w2` (for the strikeouts' pair).

**Frozen (11:50 UTC): `arms/n11.json`, sha1 1f350d20fd46.** Barrel, ten points: +.227 (.019), `w2` +.093 (.024) on the same 24 x 600 games. The rule: `rule21b.json`. Expected numbers: part 6.
