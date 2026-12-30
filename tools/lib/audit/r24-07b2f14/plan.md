# 7b2f14 (675): told before any row was read (Dec 30, 2026)
Brief: `docs/overhaul/r24/07b2f14-floor-and-race.md`. A measure step: nothing in `js/` or `tools/tests`; seasons 631 to 634, spent, replayed on a scratch copy (`../r24-07b2f13/copy13.sh`). No candidate. MLB's side is `../r24arch/out/test27.txt` as printed (not fetched again), so MLB's errors are the count's own (root of p(1-p)/n), without a share for games or years.

## The arms
| Name | What |
|---|---|
| `hb3` | `hbfw2` on scatter `mlb3`: today's game, as 667 |
| `shut` | `hb3` with `BALL.way.one`: a ball past the infield's stop is reached only by the legs that failed to stop it. A part, not a candidate |

**Proof of the replay:** 667's 197,001 low balls for `hb3`, and its row of the door as the balls fall (`../r24-07b2f13/out/rows-hb3.txt`, first line).

## The same cuts on ours
- Launch under 9.5 (MLB's are whole degrees, so "under 10" is 9 or less); chop under -15.5, down to -5.5, flat to 4.5, liner to 9.5. No bunts, the two high parks out. Slow is under 26.05 ft/s, fast is 28.45 or more, by the runner's own ft/s in the game (MLB: the season's sprint speed, which has a little noise in it).
- **First touched by an infielder** (pitcher and catcher too): the man who fielded it, caught it, knocked it down, fumbled it. **Two readings of a ball that "got by the glove"** (`BALL.quick.past`): (a) not touched, goes to whoever had it next; (b) touched, his. (a) is the main one, (b) is printed beside it, because MLB's list can't say which a clean miss is. For cut 4, (b) is the only way ours can have a ball knocked on into the outfield.
- Hit: 1B, 2B, 3B. Error: E. "Fielder's choice" and outs are neither, as test27.
- **A cell's gap:** ours less MLB, hits of 100; error is both counts'. Of 1,000 low balls: MLB's share of balls in the cell times the gap (the rate), and beside it what our different share of balls does (the mix). By season for the main rows.

## Part 2: how a hit is made (exclusive, in this order)
door (kind 4, an infielder had it past the stop) | knocked down | race, by how long he had | no out at another base and the batter safe. Errors apart: fumble, wild throw. "Got there": set (ran under 8 ft, the game's own `onRunFree`), on the run (8 ft up), dive. "Reached standing" is set.

## Part 3
On paper from parts 1 and 2: floor gap = slow runners' row; race gap = (fast less slow) ours less MLB's; by exit speed (not chops) and by man (hard, not a chop), where MLB's table has the cell.

## Told by me
1. `hb3`, hard, not a chop, slow runners, reading (a): in all under 5 of 100, and with the door's balls taken off under 3, all of them knock-downs: 7 in 10.
2. Our floor without the door rises with exit speed more steeply than MLB's (105 and up at least twice 85 to 95): 7 in 10.
3. Our race (fast less slow) on hard balls without the door is under 1 of 100: 7 in 10. With the door it is 1 to 3: 1 in 2.
4. Under 75 mph ours has too much race: fast less slow over MLB's 3.9: 3 in 5.
5. No hit at all with a slow runner on a hard ball reached set and picked up cleanly, or under 1 in 1,000 of them: 4 in 5.
6. Soft chops at third under 14 of 100: 3 in 5; at short nearer (within 3 of 11.0): 1 in 2.
7. The pitcher on hard balls under 10 of 100: 7 in 10.
8. `shut`: balls through up 14 to 20 of 1,000, ordinary infield hits up under 3: 7 in 10.
9. The floor missing (slow runners' gap spread to all runners, hard, not a chop) with the door shut is 15 to 25 of 1,000 low balls: 1 in 2.
