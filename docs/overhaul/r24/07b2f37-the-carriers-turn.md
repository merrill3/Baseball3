# Step 7b2f37: the man who steps on second himself: his turn, and carry-or-feed chosen for the double play (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 705 and 705a, 703a, 695 (the pivot and the turn's numbers); `tools/lib/audit/r24-07b2f36/` (HANDOFF, `plan.md`, the paper fit, `dp36.py`); in the copy's `js/core/ball.js`, whole: in `groundBall`, the carry and the feed inside 22 ft (705's patch), the pivot and the relay to first after a feed and after a carry. Report as `state.md` section **706**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t11` (`56ff8118`).

## What is known (first only taken, under two outs; MLB 2024 to 2026)
- A man who carries the ball to second then waits the same turn as a man who catches a feed there (705, read in the code). Of outs he made himself under 30 ft ours turns 60.9 (second) and 58.3 (short) of 100 into two, MLB 84.0 and 83.4; ours late by .30 and .24 s. *Rows sorted by what he did: read, never fitted.*
- On `t11` he takes carry or feed by which gets the ball to the bag sooner as he believes it. Of 100 gone under 30 ft he takes it himself: second 43.1 for MLB's 31.3, short 37.0 for 48.1.
- Short's double plays with first only 50.9 of 100 chances for 54.0; second's level.

## Part 0. MLB's rows first, on paper (`plan.md` holds each reading's rule before it is read)
**Double plays of 100 chances on balls he has inside 30 ft of second, by man (second, short), under 75 and at 75 mph up** (places on MLB's 15 ft squares on both sides, as 705), with counts and errors; the same at 30 to 45 ft beside them. These are sorted by the ball's place, not by what he did.

## Part 1. The lever table, before anything is fitted: the lever; the one measure that pins it; where it acts (read from the code)
| Lever | Pinned by |
|---|---|
| the rule (no number): inside 22 ft, when the out at second passes his bar either way, he takes whichever he believes gets the relay to first sooner | nothing; MLB's men play for two |
| the carrier's turn: seconds from touching the bag himself to letting the relay go. One number for second and one for short, **or one for both if the paper misfit says one serves** (second turns back toward first; short is going that way) | double plays of 100 chances on balls inside 30 ft, by man (part 0's rows) |
| NOT levers | `flip` 1.07 s; the pivot and the turn after a fed ball (695); the bar, `know`, `fail`; the pitcher's and catcher's; first base; third; misplays; the runner; the bat |
If an "acts in" isn't what this table supposes, tell the architect before any season is read.

## Part 2. The part (`t12`): fitted on paper (the same balls replayed), played once on 631 to 634. A second round only if a pinned row is past two errors on pooled balls.

## Part 3. The read (`t12` beside `t11` and a null pair; MLB with its years). Unfitted rows are the test
1. **Unfitted:** of 100 gone under 30 ft, taken himself, by man (31.3, 48.1): does each move toward MLB's; gone to second under 30 ft (705's four rows: not to move past two errors on pooled balls); double plays with first only by man in all (short 54.0, second 43.1) and the four's; out at second of 100 gone by feet.
2. Read only (sorted by what he did): turned of 100 and seconds late after a carry and after a feed, by man.
3. Guards beside the null pair's shift: went by man and by the runner's third (702); the pitcher's three rows; third's and first's rows; infield hits; runs (read only).
4. What cancels, named; the other states beside first only, read.

## Told beforehand (the architect; each with what would overturn it)
1. **Short's double plays with first only end within two errors of MLB's 54.0:** 1 in 2.
2. **The share taken himself moves toward MLB's for both men (second down, short up):** 1 in 2. *If not, the carrier's turn is not why they differ.*
3. **705's four "gone" rows stay within two errors on pooled balls:** 7 in 10.

## Rules
Own branch `claude/r24-07b2f37` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Levers off, the old checksums must come back (`7aa3cff8`, `d609d87f`, `56ff8118`). Every reader prints its balls in play a game beside MLB's before any row is read. No row sorted by what a man did is fitted or judged. Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000; part 3 items 1 and 3 come before 2 and 4.** Report: the measure first; the spread; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
