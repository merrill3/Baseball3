# Step 7b2r6b: left field (paper and scratch copy; nothing in `js/`)

**For:** the runner session (`claude/r24-07b2r6`). **Report:** `state.md` section 634 (two hashes). **Based on:** docs version 584; 632, 632a.

## Why
632: first to third on a hit in the air under two out, outs of 100 tries: left field MLB 9.2 (1.9), ours 2.3; center and right match. Tries match in left (14.5, 13.8), so the fault isn't how much he asks. It is the runner (he misjudges there) or the throw (shorter and quicker than ours), or what the batter does behind him.

## Tell first (pushed before reading).

## Parts
1. **By counts, no reader:** in left, by depth (220 to 260, 260 to 300, 300 up) and by side (line, straight, gap): tries and outs apart, each year; the same for second to home on balls to left (the second leg) and for first to third on the ground to left. Liners against flies. The runner's speed in fifths. Whether the batter took second on the throw (the out bought a base), and whether the throw was cut. The same table for center and right as the control that they match in every cell, not only in total.
2. **The throw itself.** From Savant's throws (`r24-07b2r/fetcharm.sh`) and MLB's play words where they help: for balls to left with a runner going first to third, the seconds from the ball had to the ball at third, against ours for like balls (same depth, side and how the ball was had: on the run in, standing, going away). **A control first: our own throws read by the same reader give our own seconds back.** Our throw's parts by name (the pick-up, the turn, the release, the flight, the tag): which of them is long on a short throw from left.
3. **The runner.** At the same seconds to spare as the game sees them, does MLB's runner try as often in left as ours (the pair in 632: MLB goes more with .8 s or more, ours more between 0 and .8)? His lead, his start, whether he sees the ball (it is in front of him going to third from left; behind him from right). **Tries and outs stay apart: no mend to outs through his ask.**
4. **Say which it is, with what speaks against,** or that it isn't told apart and what an outside question would ask.
5. **Only if a cause is sized with its control met:** one candidate on the scratch copy: left field's mend, second to third with one out +.17 s, a tag-up for home +.05 s for each ft/s over 27.5; `hbf` beside it; build on seeds 623 to 626, read once on 627 to 630 (hashes first). Every A gate, every B gate, the choice's gates (628a), the row in the air, by field; each with its room in errors at six seasons, pooled with the sixteen `hbf` seasons where the arm allows. A sheet only if all are reached at once. **If no cause is sized: no seasons.**

## What could cancel
Tries against outs; left against center and right; depth against side; the batter's base against the runner's out; fast against slow runners; the throw's seconds against its luck.

## Rules
As 7b2r6's brief. Never play 585 to 590. One named mend to a failed reader, then stop. If your context won't carry part 5, stop after part 4 with a hand-off note (`tools/lib/audit/r24-07b2r6/HANDOFF.md`: what the old one lacked, your readers and their controls, the traps) and say so.

## After this step (don't start it): 7b2r7, the runner behind the lead tags up (632a).

## Report (section 634)
The answer first; told and got; tables (whole shapes, each year); decisions; what isn't verified. Message the architect in eight lines or fewer.
