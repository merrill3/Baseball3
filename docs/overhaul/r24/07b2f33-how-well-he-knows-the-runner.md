# Step 7b2f33: second or first: how well the infielder knows the runner (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 700 and 700a, 699c, 698b; `tools/lib/audit/r24-07b2f31/` (HANDOFF, `plan.md`, the paper fit's script and the reader); in the copy's `js/core/ball.js`, whole: in `groundBall`, the choice of second or first (`askAt` and what it is given), the draw at second, the scoring of a runner safe there. Report as `state.md` section **702**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t8` (`f9ba6827`).

## What is known (first only taken, under two outs; MLB 2024 to 2026)
- Went to second of 100, slow then fast third of runners (cuts 26.7 and 28.0 ft/s): under 75 mph MLB 63.7, 54.5; `t8` 75.1, 48.1. 75 to 90: 78.9, 72.2; 85.8, 73.8. 90 up: 84.5, 77.1; 89.9, 79.6. Our man chooses on this runner's true time.
- MLB's failures at second barely go with the runner: nobody out of 100 gone 3.8, 3.6, 4.5 (slow, middle, fast third); by the batter's third and by speed flat.
- `t8`: bar .101 s + .030 s for each 10 ft of the feed; `fail` .0454 of fed balls.

## Part 1. The lever table, before anything is fitted (`plan.md`): the lever; the one measure that pins it; where it acts (read from the code)
| Lever | Pinned by |
|---|---|
| how well he knows the runner, **one number, the form chosen on paper by its misfit** between (A) he knows a share of this runner's own speed and takes the rest as an average runner's (start and lead as they are); (B) a spread, in seconds, on the whole race as he sees it. Another form the code offers may be added if you say why before fitting | went to second by the runner's sprint, fast less slow third, in the three speed bands (-9.2, -6.7, -7.4) |
| the bar's two numbers, fitted again with it | the six rows of 700 (second, third, short; under 75 and 75 to 90) |
| `fail`, pinned again | out at second of 100 gone, the four (96.0) |
| NOT levers | first base's, the pitcher's and the catcher's bars; the feed, the pivot, the turn; the runner himself; misplays; the bat |
**The race he runs stays the true one:** only what he believes changes. So some throws to second will now lose the race itself. **Scoring, ruled (700a): a race lost at second with nobody out is a fielder's choice when a throw to first would have had the batter, else a single.** If an "acts in" isn't what this table supposes, tell the architect before any season is read.

## Part 2. The part (`t9`): the form chosen and all four numbers fitted on paper, then played once on 631 to 634. A second round only if a pinned row is past two errors.

## Part 3. The read (`t9` beside `t8` and the null pair; MLB with its years). Unfitted rows are the test
1. **Unfitted:** out at second of 100 gone by the runner's third (MLB 96.1, 96.3, 95.5), by speed, by man, by feet from second (98.0, 96.5, 95.7, 95.2); went at 90 mph up by man; went by feet from second by man; went by the batter's sprint (flat in MLB: 63.4, 59.9, 58.0 under 75 mph with the runner in the middle half); out at first only and nobody out by speed; how the plays lost at second are scored (a fielder's choice or a single, of 100 lost; MLB 384 fielder's choices of 388).
2. Double plays of 100 chances with first only by man, the other states beside them (read).
3. Guards beside the null pair's shift: the relay's seconds by man; the four's by-the-bat hits and errors; infield hits; the pitcher's row; runs (read only).
4. What cancels, named: above all whether the level under 75 mph is still made of a surplus for slow runners and a shortfall for fast ones.

## Told beforehand (the architect; each with what would overturn it)
1. **One form brings all three slopes within 3 of 100 of MLB's with no more than one of the six level rows past two errors:** 1 in 2.
2. **Out at second of 100 gone stays within 1.5 of MLB's in each third of runners:** 3 in 5.
3. **Went at 90 mph up for second, third and short ends nearer MLB's 81.8 than `t8`'s 78.8:** 2 in 5.

## Rules
Own branch `claude/r24-07b2f33` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Levers off, the old checksums must come back (`7aa3cff8`, `8ab20ae1`, `f9ba6827`). Every reader prints its balls in play a game beside MLB's before any row is read. Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000; part 3 items 1 and 3 come before 2 and 4.** Report: the measure first; the spread; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
