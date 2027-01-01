# Step 7b2f49: the infielder's wild throw, by the throw's length and by man (a part on a scratch copy; no verdict)
**Base: arm `t15` (`76d687ef`; `state.md` 716a), on the copy made by `tools/lib/audit/r24-07b2f47/copy47.sh` after the chain its HANDOFF names. Your branch: `claude/r24-07b2f49`. New arm: `t16`. Checksums that must come back with your levers off: `7aa3cff8`, `6b9d2de7`, `76d687ef`.**
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 716 and 716a, 707 (part 0: what MLB's event column holds), 707b (the failed feed's own error shares, which you don't touch); `tools/lib/audit/r24-07b2f47/` (`HANDOFF.md`, its "Not done" part, `read47.py`, `after47.py`); in the copy's `js/core/ball.js`, whole: the infield's ground ball from the choice of base to the wild throw (`E.throw`, `E.hard`, `throwD`, where the runners go after one). Report as `state.md` section **718**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; no unplayed seed. At most two rounds.**

## What is known (716)
- Own wild throws of 100 low balls had, MLB then ours: first .31, .13; second .24, .60; third 1.43, .93; short .99, .96; pitcher .92, .47. With nobody on: second .31, .72; third 1.72, 1.15; pitcher 1.01, .49; first .36, .21; short 1.28, 1.20. Flat by the ball's speed for the four in MLB and in ours. The pitcher's are not: MLB 1.37, .21, .19 (under 75, 75 to 95, 95 up), ours .44, .49, .55.
- Ours: one line, the chance = `E.throw` x his Hands x the throw's feet / 100 (x `E.hard` after a dive): straight in the length, one rate for all. Second's short throws go wild too often, third's long ones too seldom. **So the form is the first suspect, not five men.**
- Fumbles are pinned (`t15`'s shares) and stay. The pitcher's fumbles are wrong by the ball's speed (under 75: .45 for MLB's 1.24; 75 to 95: .96 for .43; 95 up: 1.78 for .06).

## Part 0. MLB's wild throws by the throw's length (rules in `plan.md` first)
With nobody on and under two outs or two, a ground ball fielded by an infielder is thrown to first. The throw's length: from where the ball was fielded (the hit's coordinates, as earlier readers place it) to first base. **Own wild throws of 100 throws (a throw = the ball had, less the plays he finishes himself; say how you count it, the same for ours), by length in bands of 15 ft, all four men pooled, and each man in his own bands beside it.** The same for ours on `t15`, from the engine's own `throwD`. Print how our `throwD` and the estimate from coordinates differ on our own balls (the middle and the spread), so it is known what the estimate costs. Then: at the same length, do MLB's men differ (second against short at 75 to 105 ft; third against short at 105 to 135 ft)? The pitcher apart: his wild throws by where he picked it up (feet from home, three bands) and by the ball's speed.

## Part 1. The lever table (`plan.md`): the lever; the one measure that pins it; where it acts
| Lever | Pinned by |
|---|---|
| **the form of the chance by the throw's length, for the four:** either (i) a rate times (feet/100) to a power (two numbers), or (ii) a scatter in angle against a reach: chance = the share of a normal spread of s x feet that lands past r feet, plus a floor (s/r and the floor: two numbers). **Fit both on paper; take the one with the smaller misfit; if they tie within the noise, take (i).** | the pooled bands with nobody on, part 0 (five bands or more) |
| **a man's own multiplier, ONLY where his unfitted row is past two errors after the form** (say which, and that it was added after his row was seen) | his own wild throws of 100 balls had, all states |
| **the pitcher's throw:** one number on balls he picks up going in (the rule for "going in" from part 0, set before fitting), on top of the form | his own wild throws in that band |
| **the pitcher's fumble scored an error, by the ball's speed:** a share that falls with exit speed (two numbers) in place of one | his own-glove errors under 75 and at 95 up; the middle band is unfitted |
| NOT levers | Hands and `E.hard`; the glove shares and misplay levels; `BALL.two.err` and `fail`; the relay's `ERR.adv`; where runners go after a wild throw |
**Where it acts:** the one line HANDOFF names; keep the two recorders in step. The chance must stay a single draw at the same place, so that with your levers off the old checksums come back.

## Part 2. On paper (replaying `t15`'s throws with their lengths), then played once
The throw changes the field, so the seasons won't be the same balls: **a null pair of `t15` beside every guard.**

## Part 3. The read. Unfitted rows are the test
1. **Unfitted:** each man's own wild throws of 100 balls had, all states (five rows); each with men on; each by the ball's speed; all of count (a) by man (fumbles and throws together: first 1.79, second 1.27, third 3.17, short 2.40, pitcher 1.99); counts (b) and (c); the pitcher's fumbles at 75 to 95 mph.
2. **The spread, not only the middle:** wild throws by length in MLB's bands, ours beside, every band; the share of all wild throws that come from throws over 120 ft.
3. **Guards beside the null pair:** each man's hits by the bat alone and on the fair ruler; infield hits of 100; the four's double plays (44.7) and second or first's rows (gone to second by man); runs after an error and runs a team-game (read only); errors a game (read only; MLB's scorers about 1.0).
4. What cancels, named.

## Told beforehand (the architect)
1. **A power form fits the pooled bands with a power between 2 and 3:** 1 in 2. 2. **After the form alone, second and third are both within two errors on their own rows (no multiplier needed):** 2 in 5. 3. **At the same length MLB's second basemen throw wild less often than its shortstops:** 3 in 5 (then the form can't be all of it). 4. **All of count (a) within two errors at four of the five men on `t16`:** 1 in 2. 5. **The four's double plays move by less than .5 of 100:** 4 in 5.

## Rules
Own branch only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen. `plan.md` first, pushed before any row is read (part 0's counting rule, the lever table, the rule for "going in", your own told lines). Levers off, the old checksums must come back; `gametest` must print all checks passed for `t16`. Every reader prints its balls in play a game beside MLB's before any row is read. A paper fit isn't corrected cell by cell from played arms. If a fitted number is outside what a throw can do (a power under 1 or over 4; a floor under 0), don't play: report. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000. If your room runs short before the play: commit the patch and the paper fit, write a `HANDOFF.md`, and say so.** Report: the measure first; MLB's years beside every number; the spread; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
