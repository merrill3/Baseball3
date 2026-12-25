# 4b15d: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 510.*

## Before part 1 (written before any reading but the architect's own table, which my download gives back to the last digit)
| | Expected | Odds |
|---|---|---|
| 2024 and 2026 give 2025's centres (bat straight) within 2 degrees between -40 and 40 | yes | 80 % |
| By exit speed, launch less the bat's angle held: soft balls (under 60) go less to the pull side | by 5 to 10 degrees | 65 % |
| Right and left the same within 3 degrees | yes | 70 % |
| Free test: the lines' share told from fair balls alone against MLB's share in play, -25 to 25 | within .05 | 55 %; lower past 25, where balls also go straight back |
| So 509's chance keeps nearly all balls near the centre (.95 or more) once direction is right | yes | 60 % |

## After part 1's table, before the next reading
Found: fouls and fair balls together give c, the chance of staying in front whatever the direction: 1.00 for every ball at 85+ mph, .98 to 1.00 for every topped one (launch 5 or more under the bat), but .45 for balls at 60 to 85 mph met 5 to 40 degrees under. *Guess:* those went straight back: a glancing ball keeps most of the pitch's speed, and Savant gives only its height above the ground, so a ball at 150 degrees reads as 30.
| | Expected | Odds |
|---|---|---|
| Exit speed of the fouls the lines don't explain lies where the collision puts balls past 90 degrees (.75 to .95 of the pitch's speed at the plate), hardly any over it | yes | 70 % |
| Bat direction, once depth is held: place matters under 3 degrees a foot | yes | 55 % |
| Our contact's depth has MLB's middle within 1.5 in and spread within 1 | yes | 50 % |
| Spread of direction grows with the exit speed lost at the same launch; the centre moves under 3 degrees | yes | 75 % |

## After `back15d.py` and `slide15d.py`
Balls that glance back: yes, and at .86 to .91 of the pitch's speed, .3 of friction in the collision (one number; it was gripping without limit) gives .85 to .92. **To try: no chance of fair at all.** A ball is foul if it goes back past the bat (true angle over 90) or crosses a line. That would drop 509's six numbers for one.
*Doubt, by arithmetic:* a ball at 5 to 45 degrees going back is met in the last .05 in of the reach, and MLB has about 10 % of its hit balls there. A smooth bell can't give that, so the place where balls start going back may need a number of its own.
The rule, one formula: where the ball goes = A + slope x (launch less the bat's angle, one slope under it, one over) + (B0 + B1 x that) x the bat's direction; spread s0 + s2 x its square, times 1 + kk x (share of the collision's speed lost) squared.
| | Expected | Odds |
|---|---|---|
| Eight numbers tell the other half's fair balls by launch (eight bands, five percentiles) within 2.5 on average | 1.2 to 2 | 75 % |
| And by exit speed (four bands) and type without a number for either | within 2.5 | 60 % |

## The contact, refitted once with the new fouls (before the fit)
Without a chance at all the bell gives 28 to 35 % fouls (MLB 45 to 55): the chance stays, for balls met under the centre only. The direction rule is eight numbers (one slope and one curve for the turn; the bat's share doesn't change with launch).
Homers told by our own field: MLB's balls 4.56 in 100 balls in play, the fit with MLB's directions 3.7. The rest is contact's: exit speed peaks 10 degrees too low (topped balls lose too little), and balls met deep or far in front aren't topped as MLB's are. Two numbers to try: `over` (a topped ball loses more) and `bow` (the bat's arc: off 30 in out front it passes over the ball, by the square).
| | Expected | Odds |
|---|---|---|
| 95+ at 20 to 40 pulled 15+ | 35 to 38 % | 65 % |
| Homers told | 4.1 to 4.4 in 100 | 55 % |
| Launch by depth within 3 degrees of MLB at all eight depths (deep: 13 off now) | yes | 60 % |

## Before arm `e0` is played (fit j0, 901 to 904), from the arithmetic
| | Expected | Odds |
|---|---|---|
| Lever off (`d0` on the new copy): 901 the same, ball for ball | yes | 97 % |
| Homers a team a game (gate 1.104) | .98 to 1.06: **fails** | 85 % |
| 95+ at 20 to 40 pulled 15+ (gate 35 to 39) | 32.5 to 35 % | 75 % |
| Direction by launch, average gap (gate 2.5) | 2.5 to 3.1 | 70 % |
| Fouls by type within 2.5 points on average; side fouled under 8 | yes | 85 % |
| 50+ degrees 9.8 to 10.8 %; under 60 mph under 5 % | yes | 70 % |
| Hits on grounders (gate .2633) | .245 to .258: fails | 75 % |
| Doubles (gate 1.516) | 1.30 to 1.45: fails | 70 % |

## Arm `e1` (before it is played): `e0` with the bat's direction's constant at 28.8 inches, not 30
The fits read 30 from an older saved file, so the bats pointed about 1.4 degrees less to the pull side than MLB's do at the same depth. Expected against `e0`: hard flies pulled +2.4 points (inside the gate), direction gap under 2.5, homers within .02 of `e0`'s.

## What `e0` showed (901 to 903), and two errors in the arithmetic (before the refit)
`e0` gave .860 homers, under my .98 to 1.06. `match15d.py` puts the played season beside the arithmetic, factor by factor: place, launch, attack, depth and the loss off centre match; the loss along the bat doesn't.
1. The engine takes 1.35 times the loss on a jammed ball (`bar.jam`); the arithmetic (509's too) left that out: exit speed 1.4 mph too high.
2. The arithmetic counts fair balls; MLB's launch shares counted caught fouls with them. Fair balls alone are at 50+ degrees 8.4 % of the time, not 10.4: the fit made two pop-ups in a hundred too many, out of the flies. Now caught fouls are fouls on both sides (`fairset.py`).
| Refit with both right, the bat's constant at 28.8 | Expected | Odds |
|---|---|---|
| Homers told, for 100 fair balls (MLB 4.56, the gate about 4.4) | 4.1 to 4.4 | 60 % |
| Balls at 20 to 40 degrees | 24.5 to 26 % (MLB 26.7) | 65 % |
| Direction gates | both in | 80 % |
| Played homers within .04 a team-game of what is told | yes | 65 % |

## Before arm `e2` is played (fit m0)
The fits stop at 4.0 to 4.13 homers told, with both direction gates in. `short15d.py`: with launch on MLB's shares the same balls give 4.45 to 4.5; exit speed and direction cost nothing. Short: balls at 20 to 40 degrees (23.7 %, MLB 25.2), too many from -20 to 0.
| 901 to 904, no level refitted | Expected | Odds |
|---|---|---|
| Homers | 1.00 to 1.07: fails | 70 % |
| Doubles | 1.33 to 1.43: fails | 70 % |
| Hits on grounders | .243 to .255: fails (infield next) | 80 % |
| Strikeouts against `r11` | -1.0 to +.3 | 60 % |
| Direction gap, hard flies pulled | in, in | 75 % |

## After `e2` and `roll15d.py` (before the refit): the arc is one-sided
Every ball hit, not fair ones only: MLB's are topped more the farther out front they are met (launch less the bat's angle +22 at under 16 in, -16 past 44; -.70 to -1.17 an inch in every type). `bow` topped the deep ones too: it was fitted on fair balls, where the lines hide the rest. Same two numbers, from one side: `bow` x (inches out front past `bowat`) squared.
| | Expected | Odds |
|---|---|---|
| Launch less the bat's angle by depth within 3 degrees at all eight depths | yes | 70 % |
| Topped balls at -40 to -20 in play 45 % or less (53 now, MLB 39) | yes | 65 % |
| Balls at 20 to 40 up by 1 point or more; homers told 4.25 or more | yes | 50 % |
| Hard flies pulled falls (balls met deep are the ones under) | by 1 to 4 points | 60 % |

**Read:** the arc fits to nothing (.011, -.003): with it gone our swings already give MLB's slope through timing (+28 to -18 by depth, MLB +23 to -16). `bow` and `bowat` go: two numbers fewer. Homers told stay at 4.03 to 4.10 in every shape tried, so I was wrong on homers.

## Before arm `e3` is played (fit r0: no arc)
| 901 to 904 | Expected | Odds |
|---|---|---|
| Homers | .97 to 1.04: fails | 75 % |
| Doubles | 1.38 to 1.48: fails | 70 % |
| Hits on grounders | .240 to .252: fails | 80 % |
| Strikeouts against `r11` | -1.4 to -.4 | 60 % |
| Direction gates | both in | 80 % |
