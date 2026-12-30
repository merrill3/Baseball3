# Step 7b2f14: the infield's floor and its race, ours beside MLB's (a measure step; nothing built)
*The architect's brief, Dec 30, 2026. Opus, medium. The report's section number is given at dispatch. **Nothing in `js/` or `tools/tests`; no candidate; no judged seed. Spent seasons 631 to 634 only, replayed.** Three parts; commit and push after each; `plan.md` first with your own told lines.*

## Read only this
`CLAUDE.md`; this brief; `state.md` sections 667, 667a and 673b only (grep); `docs/overhaul/r24/gemini/infield-hit-with-the-ball.md` from "## The answer, in short" down; `tools/lib/audit/r24arch/test27.py` and `out/test27.txt` (MLB's table: reuse the code, don't refetch); `tools/lib/audit/r24-07b2f13/` (its hand-off or `plan.md`, how `mlb3` is set and how seasons are played and read; the lever word `one` that shuts the back door). In `js/core/ball.js`: `firstStop`, `firstToBall` and what follows a stop up to the out or the hit (the pickup, `BALL.quick`, `BALL.after`, the throw, the race at first), **each whole before saying what it does**.

## Part 1. Ours, on MLB's table (today's game `hbfw2` on scatter `mlb3`, seasons 631 to 634; then the same with the door shut, a part and not a candidate)
Low balls (launch under 10 degrees, no bunt) first touched by an infielder; of 100: hits, errors, the two together; and hits of 1,000 low balls. The same cuts as `out/test27.txt`:
1. By exit speed (under 75, 75, 85, 95, 105 and up) and the runner's speed (slow 26.0 ft/s or less, fast 28.5 or more, by our runners' own ft/s; give our share of runners in each, beside MLB's).
2. By launch (chop under -15, down, flat, liners at 5 to 10) for hard and soft.
3. By the man, hard and not a chop, all runners and slow ones; soft chops at third and short; the pitcher.
4. First touch against who ended with it (balls knocked on into the outfield), ours and MLB's (70.8 and 61.3 of 1,000).
**For each cell: ours less MLB's with its error; where the gaps are, of 1,000 low balls.**

## Part 2. What makes a hit in ours once he has reached it
From the code and the played seasons: of our infield hits, how many are (a) a race the runner won after a clean pickup, by how long he had; (b) a ball not picked up cleanly (`BALL.quick`) or knocked down; (c) the back door; (d) a dive or a stretch and what time it costs; (e) an error. The seconds from the stop to the release by how he got there, and the throw's flight by its length, 10th 50th 90th. **Does ours have any hit with a slow runner on a hard ball he reached standing? How often?**

## Part 3. The size of what is missing (on paper; nothing fitted)
MLB's floor (slow runners) less ours, and MLB's race (fast less slow) less ours, by exit speed and by the man, of 1,000 low balls. With the door shut, what remains. **Name no mend as decided: say what a floor that goes with exit speed and the throw's length would have to be, in hits of 100 reached, to close each gap, and what it would do to outs and to balls through.**

## Told by the architect (each with what would overturn it)
1. Ours with slow runners, hard and not a chop: under 3 hits of 100 (MLB 5.9 to 8.6): 7 in 10. *If ours is at MLB's floor already, the missing play is in the race and 673b's reading falls.*
2. Ours' race part (fast less slow) on hard balls is within 2 of MLB's 3 to 5 of 100: 1 in 2.
3. Soft chops at third: ours under 14 hits of 100 (MLB 20.4): 3 in 5.
4. With the door shut, balls through rise by 12 to 20 of 1,000 and ordinary infield hits rise by under 4: 7 in 10.
5. The pitcher on hard balls: ours under 15 hits of 100 (MLB 25.9): 3 in 5.

## Report
Lead with part 1's gaps (ours, MLB, error), then part 2's split, then part 3's sizes. Percentiles with every spread. What cancels. Told and got. What was chosen after rows were seen. Counts only: no names, no play's words. Your context at the end (**count generously; at 150,000 close the part you are on and write HANDOFF.md**). Never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
