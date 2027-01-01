# Step 7b2f40: first base with a man on first: step on first and throw to second; his choice; the relay after his throw (a part on a scratch copy; no verdict)
**Base: arm `t13` (`07d2c0cf`; `state.md` 707c), on the copy made by `tools/lib/audit/r24-07b2f38b/copy38.sh` after the chain in `tools/lib/audit/r24-07b2f37/HANDOFF.md`. Your branch: `claude/r24-07b2f40`. Checksums that must come back with your levers off: `7aa3cff8`, `3cf0d972`, `07d2c0cf`.**
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 708 and 708a, 707a, 706c, 700 (the bar's form for the four); `tools/lib/audit/r24-07b2f39/` (HANDOFF, `plan.md`, the paper replay and readers); in the copy's `js/core/ball.js`, whole: in `groundBall`, the first baseman's choice (`BALL.two.pick.at`, `askAt`), a play that starts at first, the feed to second, the relay to first and who covers it (`cover`), a tag play on a runner. Report as `state.md` section **709**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.**

## What is known (MLB 2024 to 2026; first only, under two outs, balls caught in the air out of both sides)
Of 100 balls he has, MLB then ours: himself at first, one out 23.6, 12.7; a feed to the man covering first 5.6, 8.9; second first, one out 27.6, 31.4; second first, two 23.6, 39.2; himself, then second, two 10.3, 0. Second first in all 51.2, 70.6 (within 15 ft of his bag 44, 77; 15 to 30 ft 60, 72; 30 to 45 ft 45, 47). Two of 100 second-first balls 46.1, 55.5. Of balls he takes himself MLB gets the second out 30.3 of 100 (about 16, 33, 47 by speed). His double plays 33.9, 39.2. In the code a play that starts at first ends there.

## Part 1. The lever table, before anything is fitted (`plan.md`): the lever; the one measure that pins it; where it acts (read from the code)
| Lever | Pinned by |
|---|---|
| the new play (no number): having stepped on first, he may throw to second, where the runner must be TAGGED (the force is gone) | nothing; MLB's play |
| the tag: seconds the man at second needs beyond a force's catch, one number | the second out of 100 balls he takes himself (30.3) |
| his choice (a rule): of the plays whose first out passes his bar, he takes the one he believes likeliest to make two; else the surest out | nothing |
| his bar for second first: **at most two numbers, the form chosen on paper by misfit** (flat; growing with the throw's feet, as the four's; growing with how near his own bag he is) | second first of 100 balls, by feet from his bag (three bands) |
| seconds added to the relay after HIS throw to second (the man covering first is coming to the bag): one number | two of 100 second-first balls (46.1) |
| NOT levers | `pivot`, `back`, the four's `bar`, `know`, `fail`, `near`, `own`; the pitcher's and catcher's; where he stands; misplays; the runner; the bat |
If an "acts in" isn't what this table supposes, or the tag play can't be written inside `groundBall`, tell the architect before any season is read.

## Part 2. The part: all of it fitted together on paper (the same balls replayed), then played once on 631 to 634. A second round only if a pinned row is past two errors on pooled balls.

## Part 3. The read (beside the base and a null pair; MLB with its years). Unfitted rows are the test
1. **Unfitted:** 708's whole table by exit speed and by feet (five plays, each of 100 balls); himself at first, one out (23.6); the feed to the man covering first (5.6); his double plays (33.9); the second out of 100 taken himself by speed (16, 33, 47); out at second of 100 gone for him (94.8).
2. Guards beside the null pair's shift: second's, third's and short's went, double plays (catches out) and who takes it himself; the pitcher's three rows; the four's by-the-bat hits and errors; infield hits; runs (read only).
3. The other states (first and second taken: his double plays 26 to 31 of 100 for MLB's 10.8), read only.
4. What cancels, named.

## Told beforehand (the architect; each with what would overturn it)
1. **The three pinned rows all within two errors in one round:** 2 in 5.
2. **His double plays, unfitted, within two errors of 33.9:** 1 in 2.
3. **Himself at first, one out, unfitted: within 4 of 100 of MLB's 23.6:** 2 in 5.
4. **None of the other men's guard rows moves past the null pair:** 4 in 5.

## Rules
Own branch only (named in your prompt); never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen. Levers off, the old checksums must come back. Every reader prints its balls in play a game beside MLB's before any row is read, and **counts double plays with balls caught in the air out of both sides.** No row sorted by what a man did is fitted or judged. Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000; part 3 items 1 and 2 come before 3 and 4. If your room runs short before the play: commit the patch and the paper fit, write the hand-off, and say so.** Report: the measure first; the spread; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
