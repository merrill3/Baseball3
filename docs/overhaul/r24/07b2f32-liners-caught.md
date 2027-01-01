# Step 7b2f32: balls at launch 10 to 25 degrees: are ours caught 23 times of 100 where MLB's are caught 33? (measuring only; no lever, no arm)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 699 (its guards table, the rows "caught by anyone" and the note under "Chosen after rows were seen") and 699a; `tools/lib/audit/r24-07b2f30/` (`read30.py`, `after30.py`, HANDOFF); `node tools/docs-index.js state.md --grep="10 degrees"` to find what earlier steps said of balls at 10 degrees and up (650's infield hits; the outfield's steps), and read only those lines. Report as `state.md` section **701**. Nothing in `js/` or `tools/tests`. Spent seasons 631 to 634; no unplayed seed. **Nothing is fitted.**

## Part 1. Real, or the reader's?
699's row: balls at launch 10 to 25 degrees, 70 mph up, "caught by anyone" 32.9 of 100 in MLB (32.7 33.4 32.7), ours 23. Say exactly what each side counts (MLB: which events and ball types; ours: which codes; our season files call every ball under 10 degrees a ground ball). Then count it a second way that doesn't lean on a ball type on either side: all balls in play at launch 10 to 25 (and 25 to 40 beside it), by exit speed in four bands, ours on MLB's mix of speed, launch (5-degree steps) and the batter's side: **outs of 100, hits of 100 (singles, doubles, triples apart), home runs out of it.** **Rule, set now: real if outs of 100 differ by 4 or more and past two errors on the second count.**

## Part 2. Whose balls
By who ended with the ball (an infielder in the air; an infielder on a bounce; each outfielder in the air; the outfield on the ground): of 100 such balls, MLB and ours, and hits of 100 for each. Where the ball came down (feet from home, six bands): outs of 100, MLB and ours.

## Part 3. Which arm
The same two counts for the game as it is (all levers off), for the working arm for bases (`hbfw2`), and for `t7b`: is it in today's game, or did a part bring it?

## Told beforehand (the architect)
1. **Real by the rule:** 1 in 2. 2. **If real, it is balls that come down 120 to 220 ft from home (over the infield, in front of the outfield):** 3 in 5. 3. **It is in today's game too:** 7 in 10.

## Rules
Own branch `claude/r24-07b2f32` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first (your own told lines; each reading's rule before you look). Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000.** Report: the measure first; MLB's years beside every number; the spread; what cancels; told and got; what was chosen after rows were seen.
