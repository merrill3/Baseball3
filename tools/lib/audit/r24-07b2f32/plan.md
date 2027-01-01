# 7b2f32 (701): plan, written before any row was seen
**Measuring only.** Ours: seasons 631 to 634 (spent), on 7b2f30's scratch copy, arms `none`, `hbfw2`, `t7b`; checksums first. MLB: the search lists 2024 to 2026, Denver out; ours without the two high parks. Bunts out on both sides; fouls out on both (a caught foul is out of the count: MLB's lists hold some, so they are counted apart if they can be told).

## My own told lines
1. **The 10 in 699's row is at least half the reader's** (MLB's or ours' ball type or event names, not the play): 3 in 5. Reason: 699's reader leans on `bb_type` and `events`, which our files write by our own rule.
2. **On the second count outs of 100 at launch 10 to 25 differ by less than 4:** 1 in 2.
3. **Where they differ, MLB has more outs on infield catches (an infielder in the air) than ours:** 3 in 5.
4. **Of launch 25 to 40, outs of 100 within 3 of MLB's:** 3 in 5.
5. **The gap of `t7b` less none is under 2 of 100:** 4 in 5 (the ground ball's parts work under 10 degrees).

## Rules, set now
- **Count A (699's):** re-run its reader's own line as it is, then say what each side lets in (events by ball type, counts only). A difference in what is let in, of 1 of 100 or more, is named.
- **Count B (no ball type):** every fair ball in play with speed and launch read, launch 10 to 25 and 25 to 40, home runs out. Four speed bands: under 80, 80 to 90, 90 to 100, 100 up (ends: none). **Out** = at least one out made on the batter's ball and the batter not credited with a hit, nor safe on an error: from the event. Errors and fielder's choices with no out are their own row. Ours weighted to MLB's mix of speed (5 mph), launch (5-degree steps) and the batter's side. A second row with home runs left in beside it, because taking them out changes the mix; the weights are made after home runs are out, on each side.
- **Real** (the brief's): outs of 100, launch 10 to 25, all speeds together, differ by 4 or more and past two errors. 25 to 40 and the speed bands are read, not ruled. Errors: the larger of the binomial's and the spread of the years (ours: of the seasons), joined in squares.
- **Part 2, who ended with it:** MLB's `hit_location` and ball type are the only marks of a catch, so a catch in MLB is told from the play's own words (flag kept, no text): an out "lines out", "flies out", "pops out" and the like is in the air; "grounds out", "forced out" is on a bounce. Ours from the engine's own catch mark. Rows: infielder in the air, infielder on a bounce (hit, out or error), left, center, right in the air, outfield on the ground. A row differs if 2 of 100 or more and past two errors.
- **Where it came down:** MLB's written place is where the ball was picked up, not where it landed. So the landing feet are read two ways: (a) written feet of both (ours: where the man had it), and (b) the file's `hit_distance_sc` against our ball's first landing feet. Both are shown; (b) is the one scored, unless it is missing from over 10 of 100 MLB balls or is plainly another thing in our files. Six bands: under 100, 100 to 160, 160 to 220, 220 to 280, 280 to 340, 340 up.
- **The architect's line 2** is scored on (b): the surplus of hits over MLB's, of 100 balls, summed over bands; true if over half of the sum (net) comes down at 120 to 220 ft (a band edge row is added for it).
- **Part 3:** in today's game if `none` passes the same rule as Part 1. A part "brought it" if an arm differs from `none` by 2 of 100 or more and past two errors.
