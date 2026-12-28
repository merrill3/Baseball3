# Step 7b2q: the infield's choice on a grounder with a force (paper; nothing in `js/`)

**For:** the runner session (`claude/r24-07b2r4`; its machine holds MLB's plays). **Report:** `state.md` section 623 (two hashes). **Based on:** docs version 570; 501d, 618b, 618c, 620.

## Why
`groundBall` (`ball.js`): under two out the defense takes, of the runners it has by `leadMargin` (.12 s), the one at the farthest base, then relays to first; it never weighs whether two outs are there. 620, of 100 chances: with first and second, double plays 21.5 (`h8`) and 18.5 (`hb13`) against MLB's 32.3, a runner only 39.4 and 45.7 against 24.9; all three on, 17.5 and 14.7 against 27.2. A man on first alone is near (31.4 to 32.5 against 32.6). The old steady run hid part of it (618c). `BALL.clock.hits` isn't switched on until this is mended.

## Tell first (pushed before any reading).

## Parts
1. **The reader and its controls.** From a play's record: who fielded it, where, the first throw's base, the outs made. Read on our own plays it gives back the engine's rule (zero); a known change of rule put in reads as itself. Low balls as Savant writes them (whole degrees: ours under 9.5); **directions written Savant's way** (615a); bunts out; Denver and Montreal out.
2. **MLB's choice, as whole shapes:** the first throw's base and the outs made (two; the lead runner only; the man at second only; the batter only; none; an error), by men on base (the eight states), outs (none, one), who fielded it and where (depth, side), how hard it was hit and the time in hand, the batter's and runners' speed, the score and inning (the infield in, the run that matters). 2024, 2025, 2026 each alone.
3. **Ours beside it** (`h8` and `hb13`, the seasons you hold), the same tables. Which cells carry the fault. **What else differs that isn't the choice:** the pivot and the relay's time, the batter's run, where our infield stands with a man on third (does our game bring the infield in at all?). Say which belong to the double plays' own step.
4. **The cause in the engine's words, and MLB's rule in one sentence if it has one** (for instance: two when the time for two is there, else the surest one; home with the bases full and the infield in). Whether MLB's choice follows time in hand as our `leadMargin` assumes, and its spread (a choice isn't made on a knife's edge).
5. **One candidate on a scratch copy,** every number measured on the choice and never on the double plays' total; fitted on seeds 599 to 602, read on 603 to 606, told first: the tables of part 2 again; double plays, force plays, infield hits; the A and B gates (do any move?); errors on throws; runs as a check.
6. No sheet in this step: end with what a sheet would hold and its gates.

## What could cancel
The choice against the runner's time (618c's pair); the choice against the pivot's time; first alone (near) against a man on second (far); two out against under two.

## Rules
Paper and scratch on the merged build; don't play 449 to 452, 561 to 566, 573 to 578, 585 to 590. Keep rules and told numbers in `plan.md`. Commit and push often; leave `docs/plan.md` alone; merge nothing; no pull request. Say how your context stands; if it is too far gone, stop after part 4 and say so.
