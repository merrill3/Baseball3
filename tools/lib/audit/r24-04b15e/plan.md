# 4b15e: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 511.*

## Part 1, the ruler (written before `ruler15e.py` was run)
MLB's misses (Savant's one-inch steps, all balls hit, by type) are taken as a true miss cut at the edge of ball and bat (2.7 in), read with one blur and one zero for all types. Each is sent through the collision with MLB's own bats and set beside MLB's launch of every ball hit.
| | Expected | Odds |
|---|---|---|
| Blur that fits launch best | .4 to .8 in | 65 % |
| One zero for all types, off by less than | .4 in | 65 % |
| Launch by 10-degree steps, average gap | under 1 point | 55 % |
| Ruler and launch disagree by more than blur explains (stop) | no | 75 % |

**Read:** the ruler holds, better than I expected. Savant's miss is square to the way bat and ball close on each other, not up and down: taken so, the fair balls' launch gives Savant's middle within .05 in for every type and its spread within .07, nothing fitted, blur 0 to .3 (a level miss reads .3 in too high, more for slow pitches). Forward, all balls hit: MLB has 6.7 points more than told where told is short, 6.7 % of hit balls have no launch, no 10-degree step is over 2.1 points. No stop.

## Part 2 and 3, the arithmetic (written before `sim15e.py` was run)
The place on the bat becomes: middle by type less c1 x what the swing says (`mean`), one spread, cut at 2.7 in, square to the closing path. The chance in play is one curve of that place, less what the lines take.
| | Expected | Odds |
|---|---|---|
| One spread for all types gives Savant's steps within 2 points each (its own 1.18 for four-seamers comes from the cut) | yes | 60 % |
| Homers told for 100 fair balls with nothing else fitted | 4.2 to 4.6 | 55 % |
| Balls at 20 to 40 degrees 25 % or more | yes | 60 % |
| The topped side's extra loss (`over`) can go, as the old zero was .35 in off | yes | 50 % |
| `near.loss` can go | no | 70 % |
