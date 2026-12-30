# Step 7b2f29: the pitcher's misplay by how the ball comes to him; his catch of a level ball (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 697 and 697a, 695a, 691a (the null pair); `tools/lib/audit/r24-07b2f28/` (scripts; `after28.py`), `r24-07b2f26/HANDOFF.md`, `tools/lib/audit/r24arch/out/liner.txt`; in the copy's `js/core/ball.js`, whole: the pitcher's misplay (`BALL.misplay.P`, and where `ev`, `at`, `err` reach him), how he catches a ball in the air (a low liner back at him: his reach, his time to react), and what happens to a ball he doesn't catch. Report as `state.md` section **698**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t6` (`e4225206`).

## What is known (MLB 2024 to 2026; ours `t6`)
- Hits and errors of 100 balls he ended with, 70 mph up, by launch (under -35, -35 to -15, -15 to 0, 0 to 10): MLB 13, 8, 17, 32; ours 36, 27, 25, 5. Under 70 mph the first three want about half today's level. MLB's fielding errors: .58 of 1,000 low balls (ours 0: his `err` is 0).
- Level balls (launch 0 to 10, 70 mph up) he touched first: MLB catches 39.2 of 100 in the air (41.0, 39.4, 36.9); at 0 to 5 degrees 19 and 26 (70 to 90 mph, 90 up); at 5 to 10 degrees 56 and 52. Ours catches 73 of 100 at 0 to 10.

## Part 1. The lever table, before anything is fitted (`plan.md`): the lever; the one measure that pins it; where it acts (read from the code)
| Lever | Pinned by (MLB; ours on MLB's mix, by the bat alone) |
|---|---|
| his misplay's level: **at most three numbers.** Either by launch band, or by something the code already has that launch stands for (how low or how fast the ball is when it reaches him, whether it is on a hop): take the physical one if it sorts MLB's six rows as well with no more numbers, and say why | hits and errors of 100 he had in three launch bands under 0 degrees, at under 70 mph and at 70 up (six rows) |
| his share scored an error (his own key) | his fielding errors of 1,000 low balls (.58) |
| his catch of a level ball in the air: one number, on whatever in the code decides it | caught in the air of 100 he touched first, launch 0 to 10, 70 mph up (39.2) |
| NOT levers here | the four's levels and the turn (695); the catcher's; who has a chop; the bounce; a ball off him that another man plays; his throw; anything of the bat's |
If an "acts in" isn't what this table supposes (above all if no single thing decides his catch in the air), tell the architect before any season is read.

## Part 2. The part (`t7`): fitted on paper first (the same balls replayed), then played once on 631 to 634. A second round only if a pinned row is past two errors; say what moved.

## Part 3. The read (`t7` beside `t6`, the null pair, MLB with its years). Unfitted rows are the test
1. **Unfitted:** his hits of 1,000 low balls in the seven speed bands of 697 and the four launch bands; hits and errors of 100 had in the two-way cells of launch by speed that weren't pinned (90 up apart from 70 to 90); caught in the air at 0 to 5 and at 5 to 10 degrees by speed; what a level ball he doesn't catch becomes (MLB: other outs 24.6, hits 35.3 of 100); his errors, fielding and throwing apart.
2. His row on the fair ruler (had, hits, errors, outs: MLB 66.7, 8.7, 1.3, 56.6).
3. Guards, each beside the null pair's shift: the four's by-the-bat rows of 695; all hits on low balls; line drives caught by all fielders and hits on balls of 0 to 10 degrees through the middle (his missed liners go somewhere: say where); runs (read only).
4. What cancels, named: chops against level balls; too many balls against too few errors in his outs.

## Told beforehand (the architect; each with what would overturn it)
1. **His hits by speed band, unfitted, all within .3 of 1,000 or two errors:** 1 in 2.
2. **One number brings his catch in the air to 35 to 45 of 100 AND the 0 to 5 and 5 to 10 split within 8 of 100 each:** 2 in 5.
3. **His hits on level balls come from -1.5 to within .5:** 2 in 5.
4. **The four's rows move less than the null pair's shift:** 7 in 10.

## Rules
Own branch `claude/r24-07b2f29` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Levers off, the old checksums must come back (`7aa3cff8`, `39096a04`, `a75a19bb`, `e4225206`). Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. No row sorted by what a man did is fitted or judged. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000.** Report: the measure first; the spread, not only the middle; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
