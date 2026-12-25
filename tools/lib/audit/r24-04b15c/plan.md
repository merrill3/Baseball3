# 4b15c: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 509.*

## Read before any fit
- **MLB's files give the launch angle and exit speed of 88 % of fouls** (4b9b used this for the side of the ball). So the chance of fair can be read by where the ball was met, not inferred. The other 12 % have no launch, and are probably the most glancing (*a guess*).
- **The collision, nothing fitted** (`coll.py`, `evcheck.py`): exit speed as a share of the best, by launch less the bat's angle, is .025 off MLB's 90th percentile with 2/7 of the sliding taken away; .021 if a slower meeting bounces better. `offset.py`'s "-14.5 mph" was a fault in the reader: at glancing hits the angle wraps round, and everything over the ball read as the farthest over (`offs.py` says how).
- **The chance of fair has a floor.** About .8 to .95 near the centre, a drop at 35 to 45 degrees off the bat's path, then flat at .15 to .35 out to the edge. Neither a hard window nor a bell. A floor can make pop-ups without steepening the slope.
- **Ours are met too evenly across the bat** (`g7`, 901 and 902, distance off the centre as a share of the reach): spread .40 to .48, MLB .28 to .39; and our middle moves with height 1.5 to 2 times too fast *on balls hit* though the drift over all swings is near MLB's. MLB's far misses are far off, its hits are close in.

## The rule to try
1. A swing misses exactly as before (the same draw, the same reach).
2. If it hits, its place inside the reach is turned, quantile for quantile, onto a narrower bell: middle = `c0` + `c1` x the swing's own steady miss, spread `s` (three numbers, all types). `quality()` does the same today for Contact.
3. The collision gives launch, exit speed and spin from that place (no fitted number).
4. The chance of staying fair fades to a floor (over and under apart, speed of the pitch as today).
5. The bat's own angle by type is MLB's measured attack angle.

## Expected of the arithmetic (written before the fit)
| | `g7` | Expected | Odds |
|---|---|---|---|
| Launch by height, worst type off MLB, degrees a foot | 26 (curves) | under 3 | 60 % |
| Balls at 50+ degrees, % of balls in play | 10.5 | 9.8 to 10.8 | 55 % |
| Under 60 mph, % | 6.6 | 4.5 | 60 % |
| Side fouled, off MLB | 8.0 | 5 | 60 % |
| One set of numbers for all types does it (fouls by type within 2 points) | | yes | 40 % |
| Exit speed by type inside its guards without `near.loss` | in | not all | 65 % that one or more is out |
