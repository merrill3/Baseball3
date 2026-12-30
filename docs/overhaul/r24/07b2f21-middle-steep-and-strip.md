# Step 7b2f21: the middle-steep chop and the bounce's spread; the four's outs on the new base; short's hole or the bat (paper only; no lever, no arm)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 688 and 688a, 685 (parts 1 and 3) and 685a, 681a; `tools/lib/audit/r24-07b2f20/HANDOFF.md` and `plan.md` (its lever table); in the copy's `js/core/ball.js` the whole of `hop()` and of the infielders' reach (`infieldStop` and what it calls). Report as `state.md` section **690**. Nothing in `js/` or `tools/tests`. Ours is arm `t5` (`a75a19bb`) on spent seasons 631 to 634, replayed with a recorder. **Seeds 687 to 690 and 561 to 566 are NOT played. Nothing is fitted.**

## Part 1. Why is a chop at -65 to -51 degrees picked up 15 to 20 ft too far out?
MLB's median 54 and 61 ft (50 and 60 mph bands); `t5` 70 and 83; with no push at all 57 and 70. The steepest band is right at those speeds.
1. **The ball alone** (replayed flights, no men): after the first bounce, its forward speed, its height and when it next lands, by steepness (four bands) and exit speed; where it would be at .8, 1.2, 1.6 and 2.0 s. With the push as in `t5`, and with none.
2. **The loss at the bounce** (`loss`, `circle`, the cap at half the forward speed), read from the code: what share of forward speed a ball keeps at each steepness, and what share MLB's pick-up feet would ask for if the men are right. *Say plainly that this second number leans on the men.*
3. **The men:** who has these balls (MLB and ours), and seconds from contact to the pick-up where MLB's lists give them; ours beside.
4. **The spread:** in each cell, MLB's 10th to 90th beside ours, and how much of ours comes from the ball (launch and speed inside the cell) and how much from the men. What would a bounce that varies have to be (a spread on what, how large) to give MLB's width? *A width is a measure; a cause needs a second reading.*

## Part 2. The four's outs by feet, on `t5`
681's table again on `t5` beside `t3e` and MLB: outs of 1,000 low balls by feet from each man's spot (five bands), by man; double plays of 100 chances. **Are the four still about 9 outs of 1,000 and 3 double plays of 100 short within 10 ft, now that they see fewer soft chops?**

## Part 3. Short's hole or the bat (685's named test)
1. Hard balls no infielder can reach: launch 10 to 16 degrees, 95 mph and up, right-handed batters alone, by 5 degrees of direction from -25 to +15, of 1,000 such balls, MLB (by year) and ours. **Rule, set now: if the strip -10 to -5 is 1.3 times MLB's or more there too (and past two errors), it is the bat; if it is within 1.15, it is short's hole; between, not settled.**
2. Where short stands against right-handers, MLB and ours, if Savant's public positioning tables or the lists on this machine give it (degrees and depth); if they don't, say so and don't fetch what isn't openly published.
3. Low balls short touched, by 5 degrees and exit-speed band, right-handers: MLB and ours.

## Told beforehand (the architect; each with what would overturn it)
1. **The middle-steep ball keeps too much forward speed at the bounce even with no push (the loss, not the men):** 1 in 2.
2. **More than half of MLB's spread in a cell is not the ball's launch and speed (so a bounce that varies, or the men, is needed):** 7 in 10.
3. **The four are still 6 to 12 outs of 1,000 short within 10 ft:** 3 in 5.
4. **The strip is within 1.15 at launch 10 to 16 (short's hole):** 3 in 5.

## Rules
Own branch `claude/r24-07b2f21` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first (your own told lines; each reading's rule before you look). Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate**; part 3 comes before part 1.4 if the room runs short. Report: the measure first; MLB's years beside every number; the spread; what cancels; told and got; what was chosen after rows were seen.
