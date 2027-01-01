# Step 7b2f47: each infielder's errors pinned again on his own rows (a part on a scratch copy; no verdict)
**Base: arm `t14` (`6b9d2de7`; `state.md` 709a), on the copy made by `tools/lib/audit/r24-07b2f40/copy40.sh` after the chain its HANDOFF names. Your branch: `claude/r24-07b2f47`. New arm: `t15`. Checksums that must come back with your levers off: `7aa3cff8`, `07d2c0cf`, `6b9d2de7`.**
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 695 (its levers and error rows) and 695a, 707 (part 0: what MLB's event column holds and misses), 707b (its "needs the architect's eye" and error tables) and 707c, 709a; `tools/lib/audit/r24-07b2f38b/` (`HANDOFF.md`, `lib38b.py`, its error readers) and `tools/lib/audit/r24-07b2f38/lib38.py`; in the copy's `js/core/ball.js`, whole: the misplay on a ground ball (`BALL.misplay`, `misplay.four`, `misplay.P`), how a misplay becomes a hit or an error, and the throwing error. Report as `state.md` section **716**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; no unplayed seed. At most two rounds.**

## What is known
- 695 set a misplay level for each of the four (`misplay.four.at`: first .1663, second .0743, third .1519, short .0792) on each man's hits by the bat alone, with ONE share of misplays scored an error for all four (`misplay.four.err` .315). Errors by man were then the unfitted test and passed on `t6`.
- Since then the choice, the flip, the carrier and first base's plays changed which balls each man plays. On `t13`, errors of 100 low balls had, by the game's own code for an error on the ball (MLB's event column beside it): second 1.61 for 1.27; pitcher 1.51 for 1.99; third 2.73 for 3.17; short 2.18 for 2.40; first just inside. First base with first only: 3.0 of 100 balls for 1.5 (709).
- MLB's event column misses about 517 infield errors a season that the plays' words hold (707): on the play to second (now made by ours, `fail`), on the relay, on hits (176; ours can't), other (56; ours can't).

## Part 0. Today's table on `t14`, before any lever (rules in `plan.md` first)
Errors of 100 low balls had, by man (five and the pitcher), **three counts side by side, MLB and ours alike:** (a) the event column's kind only; (b) with the words' errors of kinds ours can make; (c) all. Each by exit speed (three bands) and split fielding or throwing. **And each man's hits by the bat alone on the fair ruler (693), so it is seen what a change of the error share would cost there.**

## Part 1. The lever table (`plan.md`): the lever; the one measure that pins it; where it acts (read from the code)
| Lever | Pinned by |
|---|---|
| the share of a man's misplays scored an error, one for each of the four (four numbers in place of one) | his errors of 100 balls had, count (a), all speeds |
| the pitcher's share (`misplay.P.err`) | his, the same |
| NOT levers | the misplay levels and their slope (they are pinned by hits); `fail`, `failP` and the feed's error shares; the throwing error's rate unless part 0 shows the miss is there (then say so and ask) |
**If in the code an error and a hit from a misplay differ in more than the scoring (where the batter and runners end), say what a change of share moves besides the count.**

## Part 2. On paper, then played once
## Part 3. The read (beside `t14` and a null pair). Unfitted rows are the test
1. **Unfitted:** each man's errors by exit speed (three bands); fielding against throwing; counts (b) and (c); first base's errors with first only (1.5).
2. **Guards beside the null pair:** each man's hits by the bat alone (must stay inside what 695a and 699 read); infield hits of 100; the four's double plays; runs and errors a game (read only).
3. What cancels, named.

## Told beforehand (the architect)
1. **All five pinned rows within two errors in one round:** 7 in 10. 2. **By exit speed, unfitted: no man has a band past two errors:** 1 in 3 (a level can't mend a slope). 3. **No man's by-the-bat hits move by more than 1 of 1,000 low balls:** 3 in 5. 4. **First base with first only: within two errors of 1.5:** 2 in 5.

## Rules
Own branch only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen. `plan.md` first, pushed before any row is read. Levers off, the old checksums must come back; `gametest` must print all checks passed for `t15`. Every reader prints its balls in play a game beside MLB's before any row is read. A misplay level isn't touched to mend an error count. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000. If your room runs short before the play: commit the patch and the paper fit, write a `HANDOFF.md`, and say so.** Report: the measure first; MLB's years beside every number; the spread; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
