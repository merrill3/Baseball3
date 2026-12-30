# Step 7b2f26: the four infielders' misplay, a level for each man; the double play's turn (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 694 (part 1's two tables) and 694a, 693 (the fair ruler; parts 2 and 3) and 693a, 681a; `tools/lib/audit/r24-07b2f24/` and `r24-07b2f25/` (scripts; HANDOFF if any), `r24-07b2f22/HANDOFF.md` (the null pair `85c919db`); in the copy's `js/core/ball.js`, whole: the misplay's code and `groundBall`'s double play (the feed, the turn, `BALL.two`). Report as `state.md` section **695**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t5` (`a75a19bb`).

## What is known
- **By the bat alone** (exit speed and launch, ours on MLB's mix; hits of 1,000 low balls on balls each man ended with, ours less MLB): first -1.95, second +3.00, third -3.00, short +5.09; at 90 mph up -.74, +1.76, -1.42, +2.18. Errors of 100 balls had, MLB then ours: first 1.8, 1.1; second 1.3, 2.0; third 3.2, 2.4; short 2.4, 3.0. MLB's errors hardly move with exit speed or with the ball's time; ours come from one chance for all four that rises with exit speed (`BALL.misplay` .110, `ev` .327, `time` 1.33 s, `err` .311).
- **The relay** (first only taken, out made at second), seconds to take off ours for MLB's turned of 100: third .25, short .12, first .11, second .05. Turned of 100: MLB 59.3, 69.0, 59.7, 59.1 (third, short, second, first); ours 38.5, 58.7, 53.8, 45.2; with the long feed's extra (`BALL.two.wide`) out 59.6, 61.4, 56.8, 75.2; with every turn .1 s quicker 46.2, 65.8, 60.8, 53.7.

## Part 1. The lever table, before anything is fitted (`plan.md`): the lever; the one measure that pins it; where it acts (read from the code)
| Lever | Pinned by (MLB, on 693's fair ruler, ours on MLB's mix) |
|---|---|
| a misplay level for each of the four men (four numbers in place of one) | that man's **hits and errors of 100 balls he had at 80 mph and up** |
| the common slope by exit speed (`ev`) | the four together: hits and errors of 100 had in the bands 80, 90, 100 up (the shape only) |
| the common share scored an error (`err`) | the four together: errors of 100 balls had |
| the turn: at most two numbers (its base seconds; the long feed's extra, by feet or by where the feed comes from: say which and why, from the code and the baseball) | **the relay's seconds by man** (693's B), not the count of double plays |
| NOT levers here | `time`; the pitcher's and catcher's misplay; reach (`BALL.quick`, `BALL.after`); the push; anything of the bat's |
If an "acts in" isn't what this table supposes, tell the architect before any season is read.

## Part 2. The part (`t6`): fitted on paper first (the same balls replayed), then played once on 631 to 634. A second round only if a pinned row is past two errors; say what moved.

## Part 3. The read (`t6` beside `t5`, the null pair, MLB with its years). Unfitted rows are the test
1. **Unfitted:** errors of 100 had by man (1.8, 1.3, 3.2, 2.4); by-the-bat hits by man in all five speed bands (694's table); hits and errors of 100 had under 80 mph by man; turned of 100 by man and by exit speed (three bands) and by the batter's time; double plays of 100 chances by man (third 39.0, short 53.3, second 42.6, first 36.8).
2. The fair ruler by man (hits, errors, outs); the four's outs within 10 ft of their spots (-7.0 now).
3. Guards, each beside the null pair's shift: the pitcher's and catcher's rows of 688; where chops are picked up; infield hits by sprint speed; all hits on low balls (276.0 for 264.1; read); runs (read only).
4. What cancels, named: above all first and third too good against second and short too poor, and whether any total is right by two wrong halves.

## Told beforehand (the architect; each with what would overturn it)
1. **Unfitted errors by man come within .5 of 100 of MLB's at three of the four or more:** 3 in 5.
2. **Each man's by-the-bat total comes within 1.5 hits of 1,000 (now -1.95, +3.00, -3.00, +5.09):** 2 in 5; short stays over by 1 or more (his slow balls): 3 in 5.
3. **Turned of 100 within 4 of MLB's at all four men with two numbers:** 1 in 2. **Double plays of 100 chances: third 35 to 42 and short 49 to 56:** 3 in 5.
4. **The four's outs within 10 ft come from -7.0 to within 3:** 2 in 5.

## Rules
Own branch `claude/r24-07b2f26` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Levers off, the old checksums must come back (`7aa3cff8`, `39096a04`, `cfa2be74`, `d967b5d0`, `a75a19bb`). Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. No row sorted by what a man did (the ball's time to him, feet he ran) is fitted or judged. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000.** Report: the measure first; the spread, not only the middle; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
