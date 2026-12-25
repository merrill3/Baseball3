# 4b23: out in front, and contact refitted: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 516.*

## Part 1, the cause on MLB's own swings (349,678 balls in play with bat tracking, 2024 to 2026)
**One thing: where along the bat the ball is met.** Turn Savant's meeting point (inches to the side and out front) by the bat's own direction and it reads as inches along the bat from the body.
- Early, the bat has turned past the ball, so the ball is met nearer its end: 41 in on fastballs met farthest out front (tenth), 49 on breaking and slow ones; 30 to 37 on the deepest fifth.
- **Past about 44 in a ball loses speed, on one curve for every type and every depth** (share of the collision's speed kept: .93 at 34 to 40, .92 at 42, .88 at 45, .82 at 48, .76 at 51, .72 past 55; the handle's side .90 at 30, .85 at 26, .76 under 24).
- **Past the same place the bat passes over the ball and varies more:** the miss's middle falls .1 to 1 in, its spread grows from .85 to 1.1 in, again alike for every type. That is the low launch.
- Not the cause: bat speed (as fast or faster), two strikes (fewer out front), height. The bat's angle goes on rising (15 to 19 degrees), as ours.
- **Fastballs differ only because the pitch is nearer the body and met less far out,** as the brief asks.
- The place: 36.3 + .63 x (depth - 30) - 9.5 x feet inside - .8 x feet above 2.4, left spread 6.0 in (`curve.py`). The same within .07 an inch for each kind.
- **Our depths are already MLB's in inches, type by type** (middles within 1 in, `depths.py`). So nothing about what hitters expect is needed.

## Part 2, what the build needed beyond the place (all measured on MLB's balls)
- **A low or inside pitch is met farther out front:** MLB 4 to 7 in for each foot lower, 2 to 5 for each foot farther inside (all swings); ours 0. So our far tenth held high pitches, which we loft, and MLB's holds low ones (`cells.py`).
- **At the bat's end the ball stops following the bat:** its direction keeps .96, .78, .49, .20, -.03 of what the bat tells at 40, 44, 48, 52 and 56 in. The same curve, middle and width as the exit speed lost there (`yield.py`).
- **Past about 42 in out front the bat has begun to climb over the ball,** at any place along it (`own.py`'s last lines).

## Arm a1 (fit h1), told before playing (`sim23.py`, on h2's swings of 901 and 902)
| | h2 told | h2 played | a1 told | I expect played |
|---|---|---|---|---|
| Depth gates out, of 90 | 27 | | 10 | 10 to 18 |
| MLB's hitters on our balls (MLB 32.44) | 30.67 | 31.04 | 31.96 | 32.2 |
| Homers | 4.42 in 100 | 1.159 a game | 4.54 | 1.15 |
| Doubles | 4.91 | 1.416 | 5.41 | 1.52 |
| Triples | .46 | .142 | .46 | .14 |
| Fouls, % of balls hit | 53.1 | | 54.6 | 54.5 |
| Hits on grounders | | .2634 | | .262 (not told) |
| Launch bands, most off | 1.2 | | 1.1 | 1.2: out |

**a1 played** (901 to 904): what the arithmetic told held (11 of 90 out, launch bands 1.0 off, fouls 54.24 %). Doubles 1.568, triples .142, hits on grounders .2673 and MLB's hitters on our balls 32.18 are in; **homers 1.243 are out**: balls.py reads .37 more homers and .66 more doubles in 100 on the same balls than the arithmetic tells, .83 fewer singles. The next fit aims past that.

## Arm a2 (fit j2, its top exit speed .25 % lower), told before playing
Depth gates out 11 of 90 (I expect 10 to 13); homers 1.155 (from a1's played, by what is told); doubles 1.54; triples .140; hits on grounders .267; MLB's hitters on our balls 32.0; fouls 53.3 %; launch bands 1.1 off (out); strikeouts 22.5.

**a2 played:** past the mark. Homers 1.115 (told 1.155), **doubles 1.497, triples .1513 and hits on grounders .2602 are out**, MLB's hitters on our balls 31.70 (out by .4), 13 of 90 out. a1 and a2 stand on either side; the last fit starts between them and aims at what the two played, not only at what is told.

## Arm a3 (fit n0, started 63 % of the way from a1's to a2's side), told before playing
Homers 1.165, doubles 1.53, triples .145, hits on grounders .265, MLB's hitters on our balls 32.0 to 32.1 (the edge of the gate), depth gates out 10 to 12 of 90, launch bands 1.0 off (out), fouls 54.2 %, strikeouts 22.6. **It is the last one:** if it is in on the totals it goes to the whole curves as it is.

**a3 played:** homers 1.165, doubles 1.537, triples .142, hits on grounders .2645, MLB's hitters on our balls 32.15: all in, as told. 13 of 90 out, launch bands .9 off. On to the whole curves (104 to 106) as it is. I expect: typical 2.1 to 2.3 x, 8 to 12 over 4 x, hitters' averages 3.5 to 5 x.

**a3's whole curves (104 to 106):** typical 2.1 x, 12 over 4 x, hitters' averages 3.4 x, hits on balls in play 1.9 x (pitchers' 1.2): all in.

## The one look: a3 on 329 to 332, told before playing
Full engine seasons, not loose leagues: the same totals within .02 homers, .02 doubles, .005 triples, .003 hits on grounders. So homers 1.165, doubles 1.54, triples .142, hits on grounders .2645, MLB's hitters on our balls 32.1 to 32.2, depth gates out 12 to 15 of 90, launch bands .9 off. Whatever it reads goes in the report; nothing is fitted after it.
