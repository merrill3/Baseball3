# Step 7b2f31: second or first, the four infielders: a flat failure at the bag, and the bar's form (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 696 (part 1 and part 2) and 696a, 698b, 699a, 691a (the null pair); `tools/lib/audit/r24-07b2f27/` (`lib27.py`'s `go`, `part1.py`; HANDOFF), `tools/lib/audit/r24-07b2f30/HANDOFF.md` (the copy chain to `t7b`), `tools/lib/audit/r24arch/out/gem29.txt`; in the copy's `js/core/ball.js`, whole: in `groundBall`, the choice of second or first, the feed, the draw at second, what follows a runner safe at second. Report as `state.md` section **700**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t7b` (`8ab20ae1`).

## What is known (MLB 2024 to 2026, first only taken, under two outs; ours `t6`, which `t7b` shouldn't change for the four)
- Went to second of 100, under 75, 75 to 90, 90 up: MLB 59.8, 75.6, 81.0; ours 66.9, 82.4, 79.2. By man, MLB then ours: second 59.6, 75.0, 81.1; 65.5, 81.7, 81.5. Third 53.4, 74.8, 78.1; 65.9, 83.7, 75.3. Short 71.9, 80.5, 84.8; 73.9, 83.9, 82.0. Near the bag second and short go no more often than MLB; the surplus is in the middle feet. Third is over in every cell under 90.
- **Out at second of 100 that went: MLB 96.0, flat** (4.4, 4.0, 3.8 nobody out of 100 gone by speed; 3.8, 3.6, 4.5 by the runner's third; first to short 5.1, 3.6, 4.5, 3.5); ours 99.5. Nearly all are a plain fielder's choice with nobody out.
- MLB goes less for a fast runner (slow against fast third: 63.7, 54.5; 78.9, 72.2; 84.5, 77.1) and not for a fast batter.
- In the code he goes whenever the runner's true time less the ball's true time is over a bar: .12 s (second, third, short), .45 with a spread (first).

## Part 1. The lever table, before anything is fitted (`plan.md`): the lever; the one measure that pins it; where it acts (read from the code)
| Lever | Pinned by |
|---|---|
| a flat chance that a play to second by one of the four gets no out there, nobody out: one number | out at second of 100 that went, the four (96.0) |
| the bar for second, third and short: **at most two numbers, the form chosen on paper by its misfit** among (a) one flat bar; (b) a bar that grows with the feed's feet; (c) a bar that grows with how much he is moving away from second when he has the ball (his speed then, and its direction against the line to second). Another form the code offers may be added if you say why before fitting | went to second of 100, by man (second, third, short) at under 75 and at 75 to 90 mph: six rows |
| NOT levers here | first base's bar (his step-on-the-bag play doesn't exist yet); the pitcher's and catcher's; the feed's speed, the pivot, the turn (695); the runner; misplays; the bat |
If an "acts in" isn't what this table supposes, tell the architect before any season is read.

## Part 2. The part (`t8`): the form chosen and fitted on paper (the same balls replayed), then played once on 631 to 634. A second round only if a pinned row is past two errors; say what moved.

## Part 3. The read (`t8` beside `t7b` and the null pair; MLB with its years). Unfitted rows are the test
1. **Unfitted:** went at 90 mph up by man; went by feet from second (three bands) by man; went by the runner's sprint speed (thirds) in the three speed bands (MLB's slopes above); won of 100 gone by speed, by the runner's third and by man (flat in MLB); out at first only and nobody out by speed (MLB 30.0, 18.3, 13.6 and 10.2, 6.2, 5.4).
2. Double plays of 100 chances with first only, by man (MLB: first 37.5, second 43.1, third 39.7, short 54.0 by who ended with it) and the four together; the other states beside them (read).
3. Guards, each beside the null pair's shift: the relay's seconds by man (695); the four's by-the-bat hits and errors; infield hits; the pitcher's row; runs (read only).
4. What cancels, named.

## Told beforehand (the architect; each with what would overturn it)
1. **One flat bar leaves third past two errors in one of its two rows or more; the form chosen is (b) or (c):** 3 in 5.
2. **Went by the runner's speed, unfitted: fast less slow within 3 of 100 of MLB's in all three bands:** 1 in 2.
3. **Went at 90 mph up for second, third and short ends under 79 of 100 (MLB 81.5), worse than now:** 1 in 2. *If so, say which balls they are.*
4. **Double plays with first only, the four: within 2 of MLB's 44.7:** 1 in 2.
5. **The relay's seconds by man move by less than .02:** 4 in 5.

## Rules
Own branch `claude/r24-07b2f31` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Levers off, the old checksums must come back (`7aa3cff8`, `e4225206`, `8ab20ae1`). Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000; part 3 items 1 and 3 come before 2 and 4.** Report: the measure first; the spread; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
