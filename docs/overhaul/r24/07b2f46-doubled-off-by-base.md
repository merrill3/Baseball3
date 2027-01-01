# Step 7b2f46: the doubled-off race by the runner's base, by whether he is forced, by who caught it; the covering man's start (measuring and paper only; nothing played)
**Base: arm `t14` (`6b9d2de7`). Start from `tools/lib/audit/r24-07b2f44/HANDOFF.md` (its copy, its paper replay "B", its readers; they are made). Your branch: `claude/r24-07b2f46`.**
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 713 and 713a, 710 (parts 1 and 2), 644 (section 2, MLB by counts); `tools/lib/audit/r24-07b2f44/` (`HANDOFF.md`, `plan.md`, the paper's script); in the copy's `js/core/ball.js`, whole: `caughtBall`, `cover`, `toBase`, `backTime`. Report as `state.md` section **715**. Nothing in `js/` or `tools/tests`. Spent seasons 631 to 634; no unplayed seed; **nothing is played.**

## What is known
With the way back set from Savant's splits (1.46, 1.63, 1.50 s off first, second, third), the start back that fits MLB's pooled bands is .08 s before the catch: a stop. By base, under 10 degrees, the paper doubles off the man on second 65.5 of 100 for MLB's 23.1, the man on first 19.0 for 32.9, third 7.6 for 15.0. Our ball is at second 1.29 s after the catch, at first 1.70 s. MLB, 644, per 1,000 liners at an infielder: off second by who caught it: pitcher 308, first 123, second 229, short 250, third 108; off first: pitcher 489, first 624, second 182, short 82, third 104.

## Part 1. MLB: is it the force? (rules and your told lines in `plan.md` before any row)
Catches by the pitcher and infielders under 25 degrees, under two outs. The man on **second** doubled off of 100, by first base taken or empty; the man on **third** by bases full or not; each by launch (under 10; 10 to 25), and by who caught it where the counts allow (give the counts, the years, the errors). **The architect's told line: second's man is doubled off clearly more often when first is taken (3 in 5); overturned if the two rates are within two errors.**

## Part 2. Ours, on the paper "B" of 713
The same table. Then our ball's seconds at each bag after the catch, by their parts and by who caught it: the fielder's own foot; the throw (release, flight); the covering man (how often he is what the ball waits for). **Read `cover` whole first:** as the architect reads it, the covering man starts for the bag at contact less half his reaction on every play. Is that so? On a caught liner, how often is he at the bag before the catch, by bag?

## Part 3. One paper fit, only if part 1 shows the split by force past two errors
A start back for a forced runner and one for a runner who isn't, each "a reaction after the catch, or so long after contact if sooner", sharing the "so long" number: **three numbers at most.** With it, set and not fitted: the tag's .12 s not added where the ball only has to touch the bag; the covering man starting no sooner than the catch. Pins: the three bands of seconds in the air, for forced and for unforced runners (pooled as the counts need; written first). Unfitted test: by base; by who caught it. **The stop rule: a reaction under 0 or over .6 s means stop and say so.**

## Part 4. If part 1 does NOT show the split
Part 2 only; then say what MLB's rows by who caught it ask of our seconds at second (the middle infielders about twice the corners), and what a question to an outside reader should ask.

## Told beforehand (the architect)
1. Part 1's line above: 3 in 5. 2. **In ours the covering man is at second before the catch on more than half of caught liners with a man on second:** 1 in 2. 3. **Part 3's fit, if run, passes the stop rule with both reactions between 0 and .6 s:** 2 in 5. 4. **By who caught it at second, the paper's order matches MLB's (middle infielders and pitcher high, corners low):** 3 in 5.

## Rules
Own branch only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen. **No MLB row built on the hand-entered "going" mark is fitted or judged.** `plan.md` first, pushed before any new row is read. Show the checksums (`7aa3cff8`, `07d2c0cf`, `6b9d2de7`). Every reader prints its balls in play a game beside MLB's first. A paper fit isn't corrected cell by cell. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order: parts 1, 2, then 3 or 4.** Report: the measure first; MLB's years and errors beside every number; what cancels; told and got; what was chosen after rows were seen.
