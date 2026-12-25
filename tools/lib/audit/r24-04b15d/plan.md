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
