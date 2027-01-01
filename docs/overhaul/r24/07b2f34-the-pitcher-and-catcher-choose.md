# Step 7b2f34: second or first: the pitcher and the catcher (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 702 and 702a, 700a, 699 (the pitcher's double plays) and 699a, 696 (the pitcher's and catcher's rows); `tools/lib/audit/r24-07b2f33/` (HANDOFF, `lib33.py`, `fit33.py`, `read33.py`); in the copy's `js/core/ball.js`, whole: in `groundBall`, the choice of second or first for the pitcher and for the catcher (`askAt`, `BALL.two.pick.at`), the feed, the draw at second, the relay to first after a feed, and who covers second. Report as `state.md` section **703**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t9` (`8ecad8d6`).

## What is known (first only taken, under two outs; MLB 2024 to 2026)
- **The pitcher:** MLB goes to second 45.3 of 100 balls he has and gets the out there 90.5 of 100 times; with the lead out made the relay gets the batter 63.2 of 100. Double plays 26.3 of 100 chances. Ours (`t7b`): 35 to 36 double plays of 100 chances; the out at second never fails; the relay after his feed gets the batter 85 of 100. In the code his bar is 1.0 s with a spread of .4.
- **The catcher:** MLB goes 15.8 of 100 (114 balls); ours 54.7 (696, on `t6`).
- The four have, since `t9`: a bar that grows with the feed's feet, a quarter of the runner's own speed known, a flat failure .0448 on fed balls.

## Part 0. MLB's rows first, on paper (`plan.md` holds each reading's rule before it is read)
The pitcher's balls: went of 100 by exit speed (two or three bands, as the counts allow); of those gone, how each failure was scored (a fielder's choice with nobody out; an error on the throw; an error on the catch), by speed and by the runner's third if the counts allow; turned of 100 with the lead out made. **An error is not the failure lever's: say what the code already does for a wild feed.** The catcher's: went, won, turned, with their errors. Say each row's count and error.

## Part 1. The lever table, before anything is fitted: the lever; the one measure that pins it; where it acts (read from the code)
| Lever | Pinned by |
|---|---|
| the pitcher's bar: its middle (the spread as it is, unless part 0 shows the shape by speed needs it; say so before fitting) | went to second of 100 balls he has |
| a flat chance that his fed ball gets no out at second (a fielder's choice, nobody out) | out at second of 100 gone, less the errors (part 0) |
| seconds added to the relay after the pitcher's feed (the man covering second is coming to the bag, not set at it): one number | turned of 100 with the lead out made, after his feed (63.2) |
| the catcher's bar: one number | went of 100 (15.8) |
| NOT levers | the four's numbers; first base's bar; the runner; the pitcher's misplay and reach (698, 699); who has the ball; the bat |
Whether the pitcher and the catcher are given the four's "knows a quarter of the runner" is not fitted: leave them as the code has them, and read the pitcher's slope by the runner beside MLB's if the counts allow. If an "acts in" isn't what this table supposes, tell the architect before any season is read.

## Part 2. The part (`t10`): fitted on paper (the same balls replayed), played once on 631 to 634. A second round only if a pinned row is past two errors on pooled balls.

## Part 3. The read (`t10` beside `t9` and a null pair; MLB with its years). Unfitted rows are the test
1. **Unfitted:** double plays the pitcher starts, of 100 chances (26.3), and by exit speed; out at first only and nobody out on his balls; went by exit speed; the catcher's double plays and outs at first.
2. The pitcher's row on the fair ruler (699: hits, errors, outs, balls had) and his level-ball rows: not to move.
3. Guards beside the null pair's shift: the four's went, won and double plays with first only; the relay's seconds by man; infield hits; runs (read only).
4. What cancels, named; the other states (first and second, first and third, full) beside first only, read.

## Told beforehand (the architect; each with what would overturn it)
1. **The pitcher's three pinned rows all within two errors in one round:** 3 in 5.
2. **Double plays he starts, unfitted: within 3 of 100 of MLB's 26.3:** 1 in 2. *699 put 6 of the +9 on which balls he has, which no lever here mends.*
3. **The catcher's went within two errors with one number:** 4 in 5.
4. **None of the four's guard rows moves past the null pair:** 4 in 5.

## Rules
Own branch `claude/r24-07b2f34` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Levers off, the old checksums must come back (`7aa3cff8`, `8ab20ae1`, `8ecad8d6`). Every reader prints its balls in play a game beside MLB's before any row is read. No row sorted by what a man did is fitted or judged. Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000; part 3 items 1 and 3 come before 2 and 4.** Report: the measure first; the spread; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
