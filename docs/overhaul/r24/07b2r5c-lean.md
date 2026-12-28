# Step 7b2r5c: where the lean at home comes from (paper; nothing in `js/`)

**For:** the runner session (`claude/r24-07b2r4`). **Report:** `state.md` section 577. **Based on:** docs version 528; 575, 575a.

## Why
Part A of the runner's clock is built (`BALL.clock`, off; merged). On six fresh seasons (549 to 554) every gate passed but A2 in left: our runner on third tags for home 3 to 7 of 100 too often in every row (none out +3.8, one out +4.8, left +6.6, center +4.4, right +3.3), with outs right (2.5 against 2.3). The clock was sized on MLB's plays, so on MLB's flies it reads MLB's tries. Something between MLB's flies and our seasons makes the difference. **Find what, by measuring; change no number.**

## Do (tell your numbers first in `plan.md`, pushed)
Fetch and merge the work branch first (the built lever is in `js/`). Play seeds 549 to 554 again with `arms/a5.json` from the built game (they are spent as a verdict; here they are read).
1. **The mix.** Caught flies with a man on third under two out, ours against MLB's, by field: how many a team-game; where caught (feet from home, and the angle), hang time, the throw's length, the seconds the runner has to spare on our clock. **The whole spread (10 25 50 75 90), not the middle,** by field and by outs.
2. **The choice at the same seconds.** Tries of 100 by seconds to spare (bins of .2 s), ours beside MLB's, by field and outs, with errors. Is the curve the same and the mix different, or the curve different?
3. **Our seasons weighted to MLB's mix** (by field, depth and seconds): what do tries read then? And MLB's flies through the built game's own parts (its arms, exchange, turn, the runner's legs) in place of the paper's: what do tries read?
4. **Which flies make the surplus.** The plays where ours goes and MLB's runner (same seconds, same field) mostly doesn't: shallow or deep, liners or high flies, caught on the run or standing, toward the line or the gap. Liners apart: an MLB runner off the bag must come back before he tags; ours?
5. **Outs.** The same cut for outs of tries, so a pair that cancels shows (tries high and throws too good, or tries high on easy flies).
6. Sacrifice flies read .247 a team-game against MLB's .26 while tries are high: are our flies with a man on third fewer?

## Rules
- Nothing is fitted, nothing in `js/` changes, no arm is made. Each cause is called measured or a guess. 2026 beside 2024-25 where MLB's plays allow. Survivors: say which plays the tables can't show.
- If no cause shows: say so plainly, and write the fact sheet for an outside question instead of a candidate.
- Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request.

## Report (section 577)
The measure first (the two curves and the mix's spread); what carries the lean, in tries of 100; pairs that cancel; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer.
