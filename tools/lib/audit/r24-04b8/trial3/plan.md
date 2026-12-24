# R2.4 step 4b8, the third trial and the last: the plan, written before any fitting season

*Dec 24, 2026. The brief is `docs/overhaul/r24/04b8-types.md`, its last part. `js/` stays unchanged. Today = this branch's engine in a salted copy (41a7cf741c53); build = the same with `trial2/trial.patch`, `trial2/diagnostic.patch` and a set of levers. Everything here is Claude's default unless it says otherwise. What isn't named stands as in `../trial2/plan.md`.*

*Seasons played before this was pushed: none. What follows rests on stored seasons.*

## 1. The mechanism
The second trial's, plus `SWING.noStrike` (the diagnostic's line, now allowed). At 1, 1 and 0.80 the patch changes nothing.

## 2. The rule
`rule.json`, written by `mkrule3.py`: **all 260 lines are the second trial's, byte for byte** (the script stops if one differs). Only the title, the note, the folder of seasons and the new lever's name differ. The seeds are the same too: fit 104 to 115, read 305 to 328.

## 3. Can the brief work? Checked first
**Sliders' run value has a lever, but it is the lean, not `reach`.** From the ten rounds of both trials (`trial2/slopes.py`): 1 % of sliders' `reach` moves it by about 0.01, inside the noise. Mending their chases (29.7 to 33.2 %) moved it by about -0.11: more chases are worth more to the pitcher. Round 4's -0.337 is also partly luck: rounds with the same swings averaged about -0.25, and one arm's 12 seasons carry a standard error of 0.02.

**The second look** (`look2.js`): round 4's own seasons drawn again, 12 from 12, 16 times each, with sliders' run value moved.

| Sliders' run value | No line missed | 85 % or more | Both | The chance it reads, middle draw |
|---|---|---|---|---|
| As played, -0.337 | 15 of 16 | 3 | **3 of 16** | 76 % |
| -0.287 | 16 | 9 | **9** | 88 % |
| -0.257 | 16 | 12 | **12** | 88 % |

- **So the brief can work, and the second look is a hard door:** even a point whose own seasons read 99 % (round 4 with 0.08 more there) gets through about three times in four. Twelve seasons can't tell 85 % from 95 %.
- It never let a line be missed. So what the second look tests is mostly the margin. **I aim for the widest margin, not for 85.**
- I change nothing in the brief for this. If the second look stops the trial, the report says how far that speaks against the point.

## 4. Fitting: seeds 104 to 115, at most five rounds (`s1` to `s5`)
1. **First, round 4 again on some of its seeds,** for its pitches. They must equal the stored seasons to the last value. It isn't a round.
2. **Round 1:** round 4 with **sliders' lean cut from 0.088 to about 0.070 ft** (about four fifths of their chase gap still mended), then `reach` for all eight types and the three shares by `search3.py`: the second trial's arithmetic, starting from this arm. Aim: sliders' run value -0.27 or higher.
3. **Each next round** moves only what the last one showed to be tight, by the same arithmetic. Rounds that hardly differ may be pooled to guess levels, never to judge.
4. What it takes from sliders' whiffs or swings is said in the report.

## 5. How a point is chosen
1. Only a point with **no line missed** and **85 % or more, two-stage, at 24 seasons** on 104 to 115, as before.
2. **The first round with 92 % or more is frozen.** From 85 to 92 I may play on, since the second look needs 85 on seasons nobody chose. Between rounds that qualify: the higher chance; within 3 points, the earlier.
3. If none qualifies after five rounds: stop, and say what holds it down.
4. `point.json` is committed and pushed. `play.sh` refuses 116 to 127 before that.
5. **The second look,** 116 to 127, both engines: `rule.js judge --trial=116-127` and `rule.js chance --seeds=116-127`, 10,000 trials. **No line missed and 85.0 % or more, or I stop.** No refit after.
6. **The read,** 305 to 328, both engines, once: `rule.js judge`.
7. If it passes, the guards: `test.js`, `gametest.js`, both ladders, worth, the old save, season time.

## 6. Predictions, before any fitting season
- Some round reaches 85 % on 104 to 115: **85 %.** 92 %: 65 %.
- The point's sliders' run value there: -0.31 to -0.22: 80 %. Sliders' whiffs 32.8 to 33.6: 80 %.
- The shares: none 1.04 to 1.07, one 0.96 to 0.98, two 0.77 to 0.79: 75 %.
- Strikeouts together 22.2 to 22.5; runs 4.42 to 4.52; walks 8.35 to 8.52: 80 % each.
- Swings off the zone end at 12 to 20 % of today's miss: 80 %.
- **If frozen, the second look passes: 65 %.** (Section 3 gives about 75 for a point as good as it looks; mine will look a little better than it is.) After that, **the read passes: 85 %.**
- The tightest lines: run value of sliders, of four-seamers, whiffs on splitters.
- Discipline is worth 0.5 to 2 more than today: 75 %.
- In the guards, the ladder's two-strike whiff line moves out of its band: 70 %. Season time within 3 %: 80 %.
- **Everything passes: 45 %.**

## Rounds (written as they are played)
**Round 4 again** (12 seasons): 101,752 values, none different from the stored ones.

**Round 1** (`s1`, `out/search-s1.txt`): sliders' lean 0.088 to 0.070, `take` as it was. By arithmetic sliders off the zone go from 0.9 to 1.7 points under MLB's hitters (today 4.1 under). Shares 1.062, 0.971, 0.7825; reach the mean of two searches on six seasons each. Expected: sliders' run value about -0.27, no line missed, 90 % or more.

**Round 1** (`out/s1.txt`): **no line missed.** Misses by strikes 22.5 % of today's, sliders' run value -0.301, strikeouts 22.35, runs 4.46. **Chance 80.6 %,** held by two lines I hadn't named: hit batters 1.256 % (limit 1.27; 89 %) and the run value of cutters 0.020 (0.074; 94 %). Hit batters have no lever here and are mostly luck: today's engine reads 1.233 on these seeds and 1.216 over 30 seasons; every arm of all three trials is 1.23 to 1.26.

**Round 2** (`s2`): round 1 with cutters' lean -0.064 to -0.050 (their chases about 1 point over MLB's hitters, today 2.0) and their `reach` 1.105 to 1.109; the line at 0-2 0.003 ft farther out (swings in the zone at 0-2 were 0.67 off, limit 1). Expected: cutters' run value about -0.03, no line missed, 80 to 93 %, most of the spread being hit batters.

**Round 2** (`out/s2.txt`): **no line missed, 82.7 %.** Cutters' run value -0.071 and sliders' -0.267, both now well inside. What holds it down: zone % behind in the count for cutters, 60.45 (limit 60.65; 90 %), and hit batters 1.248 (95 %).

**Both are luck more than the point.** Nothing in this step moves where pitches are aimed. Over the last six arms, 12 seasons each, zone % behind for cutters reads 60.08 to 60.45 (mean 60.28; one arm's standard error 0.11), hit batters 1.23 to 1.26. Against the means, both limits are three standard errors or more away at 24 seasons.

🚩 **So from here a round's chance swings by more than my changes do,** and stopping at the first round over 85 % partly picks a lucky draw. The second look is there for that.

**Round 3** (`s3`): the last real room I see. Sliders' lean 0.070 to 0.074, now that their run value allows it (more swings at inside sliders, fewer hit batters: 278 a season with round 1's lean, 265 with round 4's of the second trial, though that is also near the noise). The lines at 1-2 and 2-2 0.004 and 0.003 ft farther out (swings in the zone at 1-2 are 0.71 off, limit 1). Expected: no line missed; 75 to 95 %.

**Round 3** (`out/s3.txt`): **no line missed, 87.7 %.** Swings by type 15, 9 and 10 % of today's miss, misses by strikes 17 %. Sliders' run value -0.308, cutters' -0.015, four-seamers' 0.246. Strikeouts 4.78 looking, 17.49 swinging, 22.28 together; runs 4.45; walks 8.45. The lowest lines alone: zone % behind for cutters 95 %, whiffs on sweepers 97, sinkers' use by starters 97.

**Frozen: round 3** (`point.json`). It is the first round with both. I may play on up to 92 %, and don't: rounds 1 to 3 are nearly one point, and another round would mostly draw new luck. Strikeouts looking (4.78, floor 4.69) are 0.06 under rounds 1 and 2, the price of the two-strike lines.

**My odds before the second look:** no line missed 93 %; 85 % or more as well: 60 %.

**The second look, 116 to 127, both engines** (`out/point-116.txt`, `point-116-chance.txt`): **no line missed, chance 50.9 % at 24 seasons. The bar is 85, so the trial stops here.** One line does it: zone % behind in the count for cutters, 60.61 with a limit of 60.65 (63 % alone). Whiffs on cutters 92 %, on sweepers 96.

**What I got wrong after round 2:** I wrote that this line was three standard errors inside. I had averaged arms that share the same 12 seeds, and those seeds run low: today's engine reads 60.27 on them and 60.43 over 60 seasons.

*A repair on the way:* today's stored 122 to 127 carried another stamp than my 116 to 121, and the judge refuses a mix. I played them again with my copy: 50,828 values, none different. The verdict is the judge's on one engine a side.

**No refit, no read, no guards. Seeds 305 to 328 are unplayed.** The report is `state.md` section 486.
