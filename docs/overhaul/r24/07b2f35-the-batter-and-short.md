# Step 7b2f35: second or first: why ours goes more for a fast batter; short near the bag; the balls with no race (measuring only; no lever, no arm)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 702 (its "Unfitted" list and "What cancels") and 702a, 700; `tools/lib/audit/r24-07b2f33/` (HANDOFF, `lib33.py`, `read33.py`, `after33.py`). Report as `state.md` section **704**. Nothing in `js/` or `tools/tests`. Spent seasons 631 to 634, arm `t9` (`8ecad8d6`) and its base `t8`; no unplayed seed. **Nothing is fitted.** First only taken, under two outs, launch under 10, as 702.

## Part 1. The batter's speed
702: under 75 mph, runner in the middle half, ours goes to second 56.2, 54.9, 63.3 of 100 for a slow, middle, fast batter (seconds to first); MLB 62.7, 60.9, 56.9. Fast less slow, three arms pooled: ours +5.0 (1.6), MLB -5.8 (3.1). The choice doesn't look at the batter.
1. **Is MLB's own slope real?** By its three years apart, and by sprint speed instead of seconds to first. **Rule, set now: MLB's slope counts as not zero only past two errors on both cuts.**
2. **Which balls are they?** For slow and fast batters, ours and MLB: the batter's side; who fields the ball; feet from second where he has it; the ball's direction (five bands); exit speed inside the band; the runner's sprint (is the man on first different ahead of a fast batter). Then the slope again with ours weighted to MLB's mix of each of those, one at a time and together: **which weighting takes the gap away, and how much is left.**
3. Say whether it is our players (who bats fast, and how those batters hit) or our fielders.

## Part 2. Short
Short under 75 mph goes 64.5 of 100 for 71.9 (three arms pooled 67.4), and near the bag 75.3 for 81.1. On those balls, ours and MLB: does he take it to the bag himself (and is that counted as gone on both sides); feet from second and the ball's direction; the race's seconds as he sees them against his bar; what ours does instead (first, or holds). **No row sorted by what a man did is judged: sort by the ball (speed, direction, launch).**

## Part 3. The balls with no race at 90 mph up
702: 7.4 of 100 of our balls at 90 up are caught in the air and have no race; "MLB's stay in". Make both sides count the same thing and give went to second at 90 up again by man, MLB and ours, with those balls out of both. Say what MLB's share of such balls is.

## Told beforehand (the architect)
1. **MLB's slope by the batter is not past two errors on both cuts:** 3 in 5. 2. **Weighting ours to MLB's mix of who fields and the ball's direction takes away half or more of ours' +5.0:** 1 in 2. 3. **With the no-race balls out of both sides, went at 90 up for second, third and short is within two errors of MLB's:** 1 in 2.

## Rules
Own branch `claude/r24-07b2f35` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first (your own told lines; each reading's rule before you look). Show that the checksums come back (`7aa3cff8`, `f9ba6827`, `8ecad8d6`). Every reader prints its balls in play a game beside MLB's before any row is read. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order if the room runs short: part 1, part 3, part 2.** Report: the measure first; MLB's years beside every number; the spread; what cancels; told and got; what was chosen after rows were seen.
