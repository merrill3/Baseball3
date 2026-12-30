# Step 7b2f19: two things outside the infield that its fourth try waits on (paper only; no lever, no season with a new lever, no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 683 and 683a, 648a, 652a (the rulings; open 648 and 652 themselves only for a table you need); `docs/overhaul/r24/gemini/weak-chop-who-and-how-fast.md` and `chop-first-bounce.md` (the short forms and tests at the end of each); `tools/lib/audit/r24-07b2f18/HANDOFF.md`. Report as `state.md` section **685**. Nothing in `js/` or `tools/tests`. Ours: the spent seasons 631 to 634 on arm `t3e`, already played (7b2f17's and 7b2f18's rows); play nothing new unless a row you need was never recorded, and then only those four seasons. Seeds 687 to 690 and 561 to 566 are NOT played.

## Part 1. Are there too many hard low balls up the middle? A second, independent reading
683 read 24.7 of 100 low balls within 10 degrees of the middle for MLB's 20.0, with the ruler chosen after rows were seen, and three readings that disagree (1.47, 1.30, 1.12). Read it again in ways that **don't use where an infielder's ball is written**:
1. **By who touched it first, no places at all:** of 100 low balls, by exit-speed band, the share first touched by the pitcher, second, short or the center fielder, against third or left, against first or right. MLB each year beside ours.
2. **Balls no infielder touched,** by direction in 5-degree bins and exit-speed band, MLB beside ours, with the share of all low balls they are (so a hole that is too wide or too narrow isn't read as direction).
3. **By the batter's side and the pitch's place (inside, middle, away),** the share to each third of the field, by reading 1's groups: if ours is too far to the middle, where does it come from?
Say plainly: is it real, how large (with an error from MLB's years), in which exit speeds, and which readings agree. If two of the three don't show it, it isn't a finding.

## Part 2. How far does a slow ball go?
1. **MLB, low balls under 70 mph, no bunts:** feet from home where it is picked up, by exit-speed band (30, 40, 50, 60) and launch (under -20, -20 to -5, -5 to 10), at five percentiles, by who has it; and the same for balls no infielder touched (where the outfielder has it). Each year.
2. **Ours, the same,** and besides: where an untouched ball would stop, and its speed at 30, 60 and 90 ft.
3. **How many there are:** low balls by exit-speed band of 1,000, MLB beside ours (683: under 50 mph, 27.8 for 16.6 among chops). Check MLB's side for filled-in exit speeds (untracked balls given a stock value) and say how many of the weak ones are such.
4. **The ball or the men?** MLB's catcher picks up at a median of 14 ft. From the seconds a catcher needs to get there and the batter's time to first, say what speed the ball must have at 14 ft for that play to exist, and what ours has there. Lay 648's finding beside it (the ground's push under 60 mph) and outside answers 15 and 23 as tested.

## Part 3. What it means (one short section)
For each of the two: real or not; how large; what in the engine it belongs to (the bat's direction; the bat's weak contact; the ground's push at the first bounce; the roll; the men), with the lever's name if one exists, **read from the code, not from a comment**; and what would have to be measured before a build. No fit, no candidate.

## Told beforehand (the architect; each with what would overturn it)
1. **Up the middle is real but smaller than 1.3: 1.05 to 1.20 by the reading with no places:** 1 in 2. *Under 1.05 in two readings: dropped.*
2. **It is largest at 95 mph and up:** 1 in 2.
3. **Ours has 1.4 times or more MLB's low balls under 50 mph, and under a tenth of MLB's weak ones are filled-in:** 3 in 5.
4. **Ours at 14 ft is moving twice as fast or more as the play needs:** 3 in 5. **So it is the ball before the men:** 7 in 10.
5. **The slow ball's fault is at the first bounce (the push), not the roll after:** 1 in 2.

## Rules
Own branch `claude/r24-07b2f19` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first with your own told lines and each reading's rule written **before** you look at it; say in the report anything chosen after rows were seen. Long jobs in the background. Commit and push after each part. Report: the measure first; MLB's own years beside every number; the spread, not only the middle; what cancels; told and got.
