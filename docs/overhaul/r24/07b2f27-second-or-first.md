# Step 7b2f27: second or first: why does ours get the force at second too often on a ball under 90 mph? (paper only; no lever, no arm)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 695 (from "Double plays of 100 chances" to its end) and 695a, 693 part 2; `tools/lib/audit/r24-07b2f26/HANDOFF.md` and `after26.py`; in the copy's `js/core/ball.js`, whole: in `groundBall`, how the man chooses where to throw with a runner on first, the feed, the runner's start and run from first (his lead, when he goes), the draw at second. Report as `state.md` section **696**. Nothing in `js/` or `tools/tests`. Ours is `t6` (`e4225206`) on spent seasons 631 to 634. **Seeds 687 to 690 and 561 to 566 are NOT played. Nothing is fitted.**

## Part 1. The choice or the race
First only taken, under two outs, balls each of the four (and the pitcher and catcher apart) ended with. Matched by exit speed (under 75, 75 to 90, 90 up), the man, and where he had it (feet from second base, three bands; places on the lists' squares on both sides). Of 100 such balls, MLB (by year) and ours: **went to second** (MLB: a double play, a force or a fielder's choice there; say what that leaves out); **out at second of 100 that went**; out at first only; nobody out. **Rule, set now:** the choice is at fault where ours goes to second 5 of 100 more often than MLB or more, past two errors, in at least half the matched cells under 90 mph; the race is at fault where ours goes as often (within 5) and gets the out 5 of 100 more often. Both can be.

## Part 2. The race at second, by leg
Ours, 10th 50th 90th, by man: the ball at second (stop, release, the feed's flight) and the runner from first at second (how far off he is at contact; when he starts; his seconds), and the margin. **MLB beside it, from what the lists and earlier steps give:** the runner's feet off first at release (678a's tables: about 12 ft against left-handers and 14.5 against right-handers on all chances), sprint speeds, and the seconds to take off or add to ours for our outs at second to match MLB's (as 693 did for the relay), by man and by exit speed. Which leg could hold those seconds?

## Part 3. Two rows traced
1. Double plays of 100 chances at first base: 695 counts MLB 28.0 where 692 printed 36.8. Which ruler each is, and which is right for the men.
2. The catcher's double plays: 2.9 to 8.3 for MLB's 5.2 with the turn's new form. Which balls, and what in the form moves them.

## Told beforehand (the architect; each with what would overturn it)
1. **The race, not the choice, by the rule** (ours goes about as often and wins too easily): 1 in 2. **Both:** 1 in 4.
2. **Our runner from first is at second .15 s or more later than MLB's outs ask:** 2 in 5.
3. **First's two counts differ in the ruler (who ended with the ball against who had it first), and neither is wrong:** 3 in 5.

## Rules
Own branch `claude/r24-07b2f27` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first (your own told lines; each reading's rule before you look). No row sorted by what a man did is judged, except where the brief names it as the thing measured (the choice itself). Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000.** Report: the measure first; MLB's years beside every number; the spread; what cancels; told and got; what was chosen after rows were seen.
