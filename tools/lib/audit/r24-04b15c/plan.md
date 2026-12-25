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

## What the arithmetic gave, and what I expect of the first play (written before it)
Fits kept in `out/fits/`. One set of numbers for all types, plus eight inches of aim by type (they put each type's mean launch at MLB's).

| | `g7` | Arithmetic (`q0`) | Expected in play (`a1`, 901 to 904) |
|---|---|---|---|
| Launch by height, worst type off MLB | 26 | 3.6 (curves) | curves 3 to 6 out; the rest under 3 |
| 50+ degrees, % | 10.5 | 9.65 | 9.2 to 10.3 |
| Under 60 mph, % | 6.6 | 3.7 | 3.3 to 4.3 (in) |
| Side fouled, off MLB, by my reading | | 9.6 | 7 to 11: likely out |
| Fouls of contact by type | | within 2 points for five of eight; curves +6.6 | the same; strikeouts move with it |
| Strikeouts, % in pairs with `r11` | -.02 | not in the sum | -.8 to +.4: likely out at first, more fouls raise them, fewer curve misses lower them |
| Homers, doubles | in | not in the sum | out at first; `top` and `bar` tune them |
| Lever off | | | the same season as `g7`, ball for ball |

## After the first play (`a1`, 901 to 903), before the second
- `a1` missed: 50+ degrees 12.3 %, side fouled 11.5, strikeouts -1.06 %, homers 1.036. Two causes, both the lever's: a tip past the bat's edge stayed a ball in play (the sum called it foul), and the depth by height was one number for all breaking balls (MLB's own by type is 8.7 inches a foot for curves, 5.2 for cutters).
- **Found: topped balls leave too far to the pull side.** At 20 to 30 degrees under the bat's path 70 % of ours pass the line (middle one 55 degrees to the pull side); MLB's fair ones centre on 25, and 64 to 79 % of all are in play. No chance-of-fair rule can put that back. It is the direction rule (`sprayTop`), 4b15d's. So two arms: `b0` leaves it (1.51), `b1` eases it (1.06, fitted).

| | `b0` expected | `b1` expected |
|---|---|---|
| Launch by height | all within 3 but cutters (+4) | the same |
| 50+, % | 9.6 to 10.8 | 10 to 11.2 |
| Under 60 mph, % | 4.5 to 5.2 | the same |
| Side fouled | 8 to 9.5 (out) | 4.5 to 6 (in) |
| Strikeouts against `r11` | -.8 to 0 (out; fewer curve misses) | the same or lower |
| Homers | 1.07 to 1.16 | the same |

## Third play: `c0` (direction rule as it is) and `c1` (eased), 901 and 902
Changed: loss by type put back (`near.loss`, eight numbers; exit speed by type can't be held without it), curves' reach .955 (their low misses fell to 33 % against 43), most exit speed .991, `bar.loss` .148. A free size for the off-centre loss fitted at .97 to 1.05, so it stays at the collision's own.
Expected: strikeouts `c0` +.3 to +.9, `c1` -.7 to -.1; homers 1.10 to 1.18 both; under 60 mph 4.8 to 5.2; exit by type within .5 of MLB; side fouled `c0` 7 to 9, `c1` 3 to 5; curves' misses 31 to 32.5 %.

## Item 6: one number for swings by height (written before it was played)
Measured on `g7` (`swingshift.py`): judged .191 ft higher for each degree a pitch falls steeper than 6.1 degrees, swings by height go from 6.4 points off MLB to 2.5 (a shift for each type: 2.4). `g7s` = `g7` with it; `c1s` = `c1` with it. 901 and 902.
Expected: swings at curves at 3.2 to 3.6 ft 46 % to 20 to 28; at 1.0 to 1.5 ft up from .42 to about .58; misses up .3 to 1 point (more low slow swings), strikeouts +.3 to +1.2, walks -.3 to +.3: likely OUT of the strikeout gate alone, so it needs its own small refit. 50+ balls off high curves about half.

## After the architect's ruling: `sprayTop` set on MLB's direction by launch (written before `d0` was played)
`top15c.py`, launch under 0, average and five percentiles: gap to MLB 9.6 at 1.28, 8.8 at 1.03, **3.7 at .04, 3.8 at 0**; the same from `c0`'s balls and from `c1`'s, and it tells `c0`'s played table from `c1` to .1. **So the value is 0, not 1.28:** a topped ball isn't turned at all. `d0` = one refit with it, `reach` of curves .955 and the scale `top` .995, `bar.loss` .17 (lifted a little from the fit for homers, as in `c1`).
| | Expected in play, 901 to 904 |
|---|---|
| Direction, launch under 0 | gap 3 to 5 |
| Side fouled | 4 to 6 (in) |
| 50+ % | 10.2 to 11.0 |
| Under 60 mph | 4.4 to 5.0 |
| Strikeouts | -.7 to +.2: 45 % in |
| Homers | 1.10 to 1.20 |
| Hits on grounders | .250 to .262: likely OUT (fewer pulled to the line, more to the infielders' spots, which were set for our old directions) |
| Doubles by line | pull side lower, other line higher: 50 % out |
| Launch by height | cutters +4 to +5 and four-seamers +3 to +4 out; the rest in |
