# Step 7b2f25: the late ball: why does the throw lose the race when the ball takes long to reach the infielder? (paper only; no lever, no arm)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 693 (part 3 and "what cancels") and 693a, 664a (where an infielder meets the ball); `tools/lib/audit/r24-07b2f24/` (its scripts and HANDOFF if any); in the copy's `js/core/ball.js`, whole: `groundBall` from the man's start to the out at first (how he moves to the ball, the stop, the release, the throw, the draw at first). Report as `state.md` section **694**. Nothing in `js/` or `tools/tests`. Ours is `t5` (`a75a19bb`) on spent seasons 631 to 634. **Seeds 687 to 690 and 561 to 566 are NOT played. Nothing is fitted.**

## What is known (693)
On balls that take 2.09 s or more to reach the man, hits and errors of 100 balls he had: third MLB 27.4, ours 58.8; short 12.0, 32.5; second 8.1, 20.6. Ours are beaten throws. MLB's seconds there are its tracked place turned to seconds by OUR ball.

## Part 1. Is it real on a ruler that doesn't use our ball's clock?
The same balls matched by what both sides measure: exit speed (bands of 10 mph), launch (four bands), the man, and feet from home where he had it (tracked places on MLB's side, on the lists' squares on both sides). Hits and errors of 100 he had, MLB (by year) and ours, and the surplus in hits of 1,000 low balls by man. Then how many such balls each side has (ours may simply have more slow balls reaching the men late). **Rule, set now: real if the surplus of hits on like-for-like cells is at least half of 693's and past two errors at two men or more.**

## Part 2. How many seconds
As 693 did for the relay: the seconds to take off ours' throw on these balls for our hits to match MLB's, by man, by exit speed, by feet from home where he had it, with errors. And the slope: hits of 100 by the batter's time (thirds), MLB and ours.

## Part 3. Which leg
Ours, 10th 50th 90th, by man, on these balls: when he starts; when he has it and where; stop to release; the throw's feet and seconds; the batter's time; the margin at first. **Beside them, what MLB's lists give:** where he had it (feet from home and from his spot: does MLB's man come in farther on a slow ball than ours? 664a); the throw's feet; arm strength by position if Savant's open arm-strength table is on this machine or can be fetched from baseballsavant.mlb.com (generic User-Agent, one request; counts only); nothing that isn't openly published. **For each leg: could it hold part 2's seconds? Yes or no, with the number.** A leg is named the cause only if a second reading agrees; otherwise say "no cause shown" and give the facts an outside question would need.

## Told beforehand (the architect; each with what would overturn it)
1. **Real by part 1's rule:** 3 in 5.
2. **.2 to .4 s at third and short:** 1 in 2.
3. **The leg is where he gets the ball (MLB's man has a slow ball nearer home, or sooner), not the release or the throw:** 1 in 2. **No cause shown:** 1 in 4.

## Rules
Own branch `claude/r24-07b2f25` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first (your own told lines; each reading's rule before you look). Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000.** Report: the measure first; MLB's years beside every number; the spread; what cancels; told and got; what was chosen after rows were seen.
