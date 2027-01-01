# Step 7b2f36: near the bag the infielder may feed the ball, not only carry it (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 704 (part 2) and 704a, 703a, 702; `tools/lib/audit/r24-07b2f35/` (HANDOFF, `cover35.py`, `after35.py`) and `tools/lib/audit/r24-07b2f34/HANDOFF.md` (the copy chain to `t10`); in the copy's `js/core/ball.js`, whole: in `groundBall`, what a fielder does with the ball inside 22 ft of a bag (the carry), the feed, the choice (`askAt`), the draw at second, the relay. Report as `state.md` section **705**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t10` (`d609d87f`).

## What is known (first only taken, under two outs; MLB 2024 to 2026)
- Inside 22 ft of a bag our fielder always carries the ball to it, from a standing start (1.15 s on short's balls; a feed timed as ours from 22 to 30 ft would take .82 s and is quicker on 86 of 100). There is no feed.
- Short under 75 mph, inside 22 ft of second: gone to second 47.6 of 100 for MLB's 70.3 (41 himself, 29 by a feed). Letting him take the quicker of the two overshoots on paper: 87.8 would pass his bar.
- Short under 75 mph in all goes 64.5 for 71.9; near third of his feet 75.3 for 81.1; at 90 up 83.8 for 87.9; his double plays with first only 51.1 for 54.0. Second and third have the same rule; they weren't read. MLB's places are on 15 ft squares.

## Part 0. MLB's rows first, on paper (`plan.md` holds each reading's rule before it is read)
For second and for short: balls he has inside 30 ft of second and at 30 to 45 ft, under 75 and at 75 mph up: gone of 100; of those gone, taken to the bag himself and by a feed; out at second of 100 gone each way. **Put our places on MLB's 15 ft squares before any row is compared.** Third at his own bag (first and second taken): the same counts, read only.

## Part 1. The lever table, before anything is fitted: the lever; the one measure that pins it; where it acts (read from the code)
| Lever | Pinned by |
|---|---|
| the rule (no number): inside 22 ft he may feed as well as carry, and takes the one he believes quicker | nothing; it is the code's missing play |
| **one number, its form chosen on paper by misfit** among (a) the least seconds a flip takes (the hand-over); (b) a floor on his bar near the bag; (c) the carry's start (his speed at pick-up kept, not a standing start). Another form the code offers may be added if you say why before fitting | gone to second of 100 inside 30 ft of second, second and short, under 75 and 75 mph up (four rows) |
| NOT levers | the bar's two numbers, `know`, `fail`; the pivot and the turn; the pitcher's and catcher's; first base; misplays; the runner; the bat |
If an "acts in" isn't what this table supposes, or the carry and the feed are not what 704 says, tell the architect before any season is read.

## Part 2. The part (`t11`): fitted on paper (the same balls replayed), played once on 631 to 634. A second round only if a pinned row is past two errors on pooled balls.

## Part 3. The read (`t11` beside `t10` and a null pair; MLB with its years). Unfitted rows are the test
1. **Unfitted:** of those gone inside 30 ft, the share he takes himself (short and second; MLB's from part 0); gone at 30 to 45 ft; short's and second's went under 75, 75 to 90 and 90 up (balls caught in the air out of both sides, as 704); went by feet from second by man; out at second of 100 gone by feet (98.0, 96.5, 95.7, 95.2) and by man; went by the runner's third (the slopes of 702 are not to move).
2. Double plays with first only by man (short 54.0, second 43.1); the relay's seconds after short's and second's feeds and after a carry.
3. Guards beside the null pair's shift: third's and first's rows; the pitcher's three rows (703); the four's by-the-bat hits and errors; infield hits; runs (read only).
4. What cancels, named; the other states beside first only, read (third at his own bag above all).

## Told beforehand (the architect; each with what would overturn it)
1. **Short under 75 mph ends within two errors of MLB's 71.9:** 1 in 2.
2. **The share he takes himself inside 30 ft, unfitted: within 10 of 100 of MLB's for both men:** 2 in 5.
3. **Short's double plays with first only end nearer 54.0 than now (51.1):** 3 in 5.
4. **Second's pinned rows were already within two errors on `t10` and stay there:** 1 in 2.

## Rules
Own branch `claude/r24-07b2f36` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Levers off, the old checksums must come back (`7aa3cff8`, `8ecad8d6`, `d609d87f`). Every reader prints its balls in play a game beside MLB's before any row is read. No row sorted by what a man did is fitted or judged (the share he takes himself is an outcome to match, not a sort). Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000; part 3 items 1 and 3 come before 2 and 4.** Report: the measure first; the spread; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
