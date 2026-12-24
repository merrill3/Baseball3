# R2.4 step 4b8, the trial: the plan, written before any fitting season

*Dec 24, 2026. The brief is `docs/overhaul/r24/04b8-types.md`. `js/` stays unchanged. Today = this branch's engine in a salted copy (41a7cf741c53); build = the same copy with `trial.patch` and a set of levers. All lines are in `rule.json` (19 gates, 183 guards, 46 printed), written by `mkrule8.py`. What follows is Claude's default unless it says otherwise.*

*Seasons used so far: today's engine on 104 to 109 only, played again to get every pitch (they are 4b5's stored seasons to the last value). Everything below about a build is arithmetic on those pitches.*

## 1. The cause (`out/cause.txt`, `cause2.txt`, `heart.txt`)
Our hitters have one line and one take for every type. The type enters only through movement they misread, and that is too weak and can only make a pitch look better.

| Tested, no season played | What it says |
|---|---|
| **Swings down the middle at 0-0** (0.4 ft or more inside) | MLB: four-seamers 58 %, changeups 59, sliders 52, sinkers 50, sweepers 41, **curves 36**. Ours: 51 to 52 at every type. With two strikes MLB's types are alike (92 to 97), and so are ours |
| Misread movement taken out | sinkers off the zone +6.7 becomes +5.4; off-speed gets worse. So it helps, and it isn't the sinker's fault |
| Misreads allowed both ways (`lookCloser` off) | far worse: swings in the zone at curves -23 |
| Judgment sharper or rougher for all | moves every type alike |
| Inside and away alike | sinkers -1.0 points, the rest nearly nothing |

**Two causes, then:**
1. **Hitters sit on fastballs early, and ours don't.** It is the chance to take all the way, by type.
2. **Each type has its own lean:** out for changeups, splitters, curves, sliders and sweepers, in for sinkers and four-seamers. **Sinkers have another with two strikes** (MLB's hitters give up on them).

| The best by arithmetic, average miss, points | Off the zone | In it |
|---|---|---|
| Today | 4.5 | 3.1 |
| A lean a type | 1.7 | **2.3: fails gate 2** (curves +10.7 in the zone before two strikes, four-seamers -3.1) |
| A lean and a blur | 1.0 | 1.8: fails |
| **A lean and a take** | **1.3** | **0.6** |
| The same, and the sinker's two-strike lean | **about 0.4, with the counts re-solved** | **0.3** |

So the build is `CPU.swing.type`: for each type `lean` (feet) and `take` (its odds of being taken all the way, times this), and `two` for sinkers only. 17 numbers. A blur by type covers part of the same gap but gives the wrong two-strike swings (curves -9 in the zone).

## 2. Where the brief needed a reading
| The brief | What I found | Reading |
|---|---|---|
| "The hitters' lean by type, one number a type" | one number can't meet gate 2, and the cause is mostly another mechanism | two numbers a type, the second being the cause itself. "Prefer the cause" |
| "Two strikes: only if one a type leaves the sinker's gap past its limit" | it leaves +2.5 to +5.3 | sinkers only |
| 🚩 "Nearly all of the strikeout gap is strikes hitters should take, mostly sinkers" | **half right.** With every type's swings at MLB's, sinkers give back about 3 of their 5 missing (a 1,000 two-strike pitches), but changeups, sliders and curves lose about as many, since our hitters let too many of those go by. **The total stays near 4.8 % of batters.** What is left is the umpire: with two strikes ours calls MLB **2025's** strikes at the same places (-0.1 points), as ruled in 481c, and fewer than 2024's (-1.0) | the umpire doesn't move. Looking is held "no farther than today beyond noise", with this as the reason |
| Strikeouts "about 5.3 and 17.3" | without bunts and intentional walks 2024-25: **5.24 and 17.16, together 22.40** (2025 alone 5.14, 17.08, 22.22) | those |
| The reader's model beside 4b4's grid: which judges? | 4b4's grid has no single types. I tested 4b3's table (types in cells) and trees on MLB's unseen games: both within 0.5 points a type off the zone and in it; the trees fit better (log loss 0.4768 against 0.4841). **The reader's own trees read the height of the zone, and that leaks:** MLB's printed zone is measured on the pitch, and hitters "swing" 7 to 12 points less where it is very tall or short | **trees judge this step's gates,** with the type and without the zone's height, stored as a table (`surface8.npz`, `like8.py`). 4b5's gates keep 4b5's tables |
| MLB 2024-25, or 2021-25 if steady | not steady: sinkers off the zone +2.9 in 2022, -0.3 in 2025 | 2024-25 |
| "4b5's gates, all of them, as they stand" | two are "half of today's miss", and today is now mended | the same limits in points: half of the engine before 4b5 (calls 0.94, swings 1.16). The 36 counts: no farther than today beyond noise, **or within a point** (else the limit would shrink to noise around zero) |
| "Whiffs by type (MLB, not our own number)" | six types' lines were drawn around our own engine | all eight are drawn around MLB 2024-26, no farther than today by half the old width |
| "`reach` by type, so each type's whiffs stay where they are" | today's whiffs are 0.1 to 1.3 under MLB's | aimed between today's and MLB's |

## 3. The rule's own lines
- **t1, t2, t3** (off the zone; in it; off it with two strikes): the average miss at most half of today's; no type farther than today beyond noise (0.3 to 1.2 points, `noise8.py`: two standard errors at 12 seasons a side, with MLB's). **Sinkers with two strikes: 3 points at most** (today 14.4).
- **Strikeouts looking, swinging, together:** no farther from MLB than today beyond noise (0.10, 0.32, 0.36).
- **Guards:** 4b5's season lines; whiffs by type; run value by type inside MLB's seasons or no farther than today (**changeups: no farther at all**); how far apart hitters are in chase (MLB 5.54, today 5.72) and strikeouts (5.59, 6.18); Discipline worth no less than today beyond noise (1.5, wide: it swings by 1.7 a season).
- **Both ways:** today's engine misses t1, t2, t3 and sinkers on 104 to 109, and nothing else (`out/today.txt`).

## 4. Fitting: seeds 104 to 109, at most six rounds
1. `fit8.py`: from the arm's own pitches, line and take by count, lean and take by type and the sinker's two-strike lean, all at once by least squares on the 24 cells by count (4b5's table) and the 32 by type (the trees'). Then `reach` by type for whiffs.
2. Next round: the same on the new seasons. If a season line misses, the lever is `reach`, all eight together.
3. The hitters' corner radius moves only if 4b5's gates 4 to 6 pass 70 % of a limit.

## 5. How I choose between points
As 4b5's: 1. fewest lines missed; 2. the highest two-stage chance at 12 seasons; 3. within 3 points, the smaller sum of squared gate misses over limits, then the earlier round. **Stop** at no line missed and 85 %, or after two rounds in a row that add under 3 points, or at six. Then **freeze** (`point.json`, pushed) and play 269 to 280 once, both engines. One read, no refit. **If nothing passes:** name the line and the lever, stop, move no line.

**Never played:** 79 to 90, 97 to 99, 122 to 127, 281 to 304.

## 6. Predictions, before any fitting season
- t1 falls from 4.5 to 0.3 to 0.9 points, t2 from 3.1 to 0.3 to 0.9, both under a third of today's: 85 %. Sinkers with two strikes under 1.5: 80 %.
- **Strikeouts looking 4.7 to 4.95 %, not 5.24:** 80 %. Swinging 17.3 to 18.0; together 22.1 to 22.8: 75 %.
- Walks within 0.15 of today's: 75 %. Runs within 0.06: 75 %.
- Changeups' run value falls by 0.1 or more: 65 %; splitters' too: 70 %. Curves': no idea.
- Hitters' spread in chase and strikeouts moves under 0.3: 75 %. Discipline is worth the same within noise: 75 %.
- The tightest lines: zone % behind for cutters (4b5's), strikeouts looking, ground balls on curves, whiffs for one type.
- `reach` ends lower for four-seamers and sinkers (fewer chases, easier swings), higher for curves.
- One point has every line inside on 104 to 109: 80 %. The frozen point has every line inside on 269 to 280: **55 %.**

## Rounds (written as they were played)
**Before the rounds.** The rebuilt copy of today's engine replays 4b5's stored seasons exactly. With the patch in and every type's numbers off, season 104 has 8,379 values and none differs from today's.

**Round 1** (whiffs aimed halfway to MLB's). Gates against today's miss: off the zone 7.9 %, in the zone 10.6 %, off the zone with two strikes 16.6 %; sinkers 0.26 points. **Five lines missed:** swinging strikeouts 18.01 (limit 17.72), off-zone swings at 3-0 1.11 (1.00), whiffs on curves 32.59 (32.50), walk spread 2.37 (floor 2.38), curves' run value -0.205 (floor -0.191). Chance 0 %.

**Round 2** (two-strike chases and 3-0 weighted more in the fit; whiffs aimed at 21.35, 13.4, 22.55, 32.7, 31.0, 31.0, 30.3, 33.7). Gates 14.0 %, 10.2 %, 9.3 %; sinkers 0.18. **One line missed, on the edge:** swinging strikeouts 17.72 (limit 17.72). Two-stage chance 20 % at 6 seasons, 25.5 % at 12, 29.1 % at 24; held down by swinging strikeouts (50) and strikeouts looking (81; 4.76 against a floor of 4.73).
What it says: with swings and whiffs by type at MLB's or under, swinging strikeouts still sit above MLB's. So round 3 raises `reach` about 1 % a type (whiffs aimed at 21.3, 13.35, 22.5, 32.4, 31.0, 31.0, 30.1, 33.8, all inside their bands) and aims in-zone swings with two strikes 0.2 points under MLB's, for a few more strikeouts looking. Expected: 17.4 swinging, 4.85 looking, 22.3 together. (`reach` goes up here, never down; the brief forbids lowering it.)

**Round 3.** Gates 14.4 %, 10.2 %, 9.3 %; sinkers 0.38. **No line missed.** Strikeouts looking 4.82, swinging 17.42, together 22.24; runs 4.46; walk spread 2.45. But the two-stage chance is 9 % at 6 seasons, 13.5 % at 12, 18 % at 24: swings in the zone at 0-2 sit 0.99 points from MLB's (limit 1.00) because my 0.2 landed there and not on the fuller counts, and whiffs on four-seamers (21.18, floor 21.12) and sinkers (13.23, floor 13.18) went too low.
Round 4: swings at 0-2 back near MLB's; in-zone swings at 1-2, 2-2 and 3-2 aimed 0.4 to 0.7 points under it; whiffs up to 21.48, 13.52, 22.75, 32.75, 31.4, 31.3, 30.2, 34.1. Expected: looking 4.79, swinging 17.55.

**Round 4.** Gates 16.7 %, 11.7 %, 6.6 %; sinkers 0.15. **No line missed.** Looking 4.82, swinging 17.52, together 22.34; runs 4.46; Discipline 6.92 (today 4.95). Two-stage chance 17.5 % at 6 seasons, 24.6 % at 12, 29 % at 24. Held down by the walk spread (2.41, floor 2.38; 66), whiffs on sliders (32.50, floor 32.42; 72) and splitters (33.71, floor 33.32; 88).
Round 5: `reach` only, the swing numbers stay round 4's. Rounds 2 to 4 pooled give each type's whiffs within 0.15 points of what 1.9 a unit of `reach` says, so `reach` comes from all three: whiffs at 21.5, 13.55, 22.8, 32.9, 31.4, 31.4, 30.4, 34.2. **Nothing allowed here moves the walk spread;** it read 2.47, 2.45 and 2.41 on points that hardly differ, so the 0.06 is noise and about 2.44 is what the point has (MLB's own is about 2.0: the line is drawn around our engine).

**Round 5.** Gates 15.1 %, 11.5 %, 9.6 %; sinkers 0.33. **One line missed: the walk spread,** 2.38 against a floor of 2.38 (the judge's own floor is today's on the same seasons less 0.21; round 5 is 0.213 under). Looking 4.79, swinging 17.62, together 22.40; every whiff inside; runs 4.44. Two-stage chance 21.6 % at 12, 23.6 % at 24. It adds nothing to round 4.

**What moves the walk spread** (`bbspread.py`, each pitcher's own pitches through the counts; `out/bbspread.txt`): all five points take the same off it, 0.092 to 0.095 by arithmetic (about 0.14 on the played scale; that arithmetic shrinks pitchers toward the league). Played, they read -0.22, -0.12, -0.15, -0.19 and -0.21: **one number, about -0.18, and noise.** It comes from the off-speed types: with MLB's chases at changeups, splitters and sliders, wild pitchers get outs they used to walk. Putting changeups back alone would return 0.06. No allowed lever gives it back without leaving MLB's swings: every one that raises it by 0.02 costs 0.1 points of walks or more. **MLB's own spread is about 2.0, so the step moves toward MLB and the line punishes it.** I don't move the line.

Round 6, the last: round 4's swings; `reach` from rounds 2 to 5 pooled, with whiffs a shade under round 5's for swinging strikeouts (21.45, 13.5, 22.75, 32.8, 31.35, 31.35, 30.3, 34.15). Nothing in it is meant to move the walk spread.

**Round 6.** Gates 14.5 %, 10.3 %, 8.9 %; sinkers 0.19. **One line missed, the walk spread again,** 2.36 against 2.38. Looking 4.84, swinging 17.58, together 22.43; runs 4.43; every whiff inside. Two-stage chance 20.9 % at 12, 23.0 % at 24.

**The six rounds**

| Round | Lines missed, of 240 | Two-stage chance at 12 seasons | Walk spread less today's (floor -0.21) |
|---|---|---|---|
| 1 | 5 | 0 % | -0.22 |
| 2 | 1 (swinging strikeouts) | 25.5 % | -0.12 |
| 3 | **0** | 13.5 % | -0.15 |
| **4** | **0** | **24.6 %** | -0.19 |
| 5 | 1 (walk spread) | 21.6 % | -0.21 |
| 6 | 1 (walk spread) | 20.9 % | -0.23 |

**Frozen: round 4** (`point.json`), by section 5's order: fewest lines missed, then the chance. No round came near 85 %. Rounds 2 to 6 are close to one point played five times, and on the walk spread they are the same point.

**Before the one read, my odds:** the walk spread is inside on 269 to 280: 60 % (its true move is about -0.19, the floor -0.21, and chance over 12 seasons about 0.045). Every line inside: **40 %,** down from the 55 % of section 6.

**The one read, 269 to 280, both engines, 12 seasons a side** (`out/read.txt`, `read-print.txt`, `read-chance.txt`). **One line missed of 240: whiffs on sliders,** 32.658 against a floor of 32.669. Gates 15.1 %, 13.5 %, 8.5 %; sinkers 0.31. The walk spread is inside by 0.006 (-0.204, floor -0.210). Two-stage chance at 24 seasons 12.7 %. So nothing passes, nothing is refitted, and the guards of the build are not rehearsed. The report is `state.md` section 484.
