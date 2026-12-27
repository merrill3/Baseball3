# 7b2f2b, the outfield's clock by the lines: what I expect, written before Part 2's tests (Dec 27, 2026)

**How each ball's place is read** (540a, 541a): a hit an outfielder picks up as written, its direction only; an infielder's ball at Savant's tracked point (`r24-07b2a2/low.py`). Montreal's park stays out, Denver too (as in 541). Low: launch -25 to 14, no bunts, bases empty unless said. By the lines: 38 degrees or more from center. The base is arm i.

**The meter.** MLB's own low hits that an outfielder had go through our outfield with nobody in the infield (so our infield can't choose them), each batter at his own sprint speed. Each ball gives our seconds to spare: the ball back at second less the batter there. "Lateness" of any group: the seconds added to every ball in it that make our doubles as many as MLB's *on the same balls*. Read by group, never as one mean. Beside it a second number, the width: how much the time must vary from ball to ball for slow and fast batters to differ by as little as MLB's do.

**A source the brief didn't name, openly published:** Savant's extra-bases leaderboard (its page's own play lists): every chance to take a base, tried or held, safe or out, with the runs given to the runner and to the fielder. By its text its estimate knows the runner's speed and place, the arm, and the outfielder's distance from the ball and the bases. So it knows how things stood on the field but not the way he was turned. *If estimates by the lines are as high as what happened, the time is lost before or in the distances; if they are too low there and not in the gaps, it is lost after he has the ball.*

| Test | If the cause is true | What I expect |
|---|---|---|
| **1. Turning**: lateness by the angle between his run and his throw (0: he runs at second base; 180: straight away) | grows with the angle at the lines, in the gaps and in center alike; none under 60 | By the lines it grows; **in the gaps it doesn't at the same angle.** So it fails as a rule for everywhere, and carries .2 s at most. Hits above 14 as well: the same angles, no lateness (541), against it |
| **1b. Savant's estimate** | what happened is over the estimate by the lines, more for large angles | Even within 5 of 100 everywhere: the time is in the geometry, before the pick-up |
| **2a. The bend, measured** (tracked near the infield, written in the outfield) | + toward the line on both sides, more for soft and topped balls | Right side + 2 to 4, left side nothing clear by the cells' size; not the same for both batters' sides. It moves where he picks it up and carries .1 to .2 s |
| **2b. By the bat's direction** (only if 2a isn't enough) | hits farther toward the line than infielders' balls off the same bats | not needed |
| **2c. The side wall**: lateness by the foul room beside the line in each park | less room, more or less lateness, the same way at both lines | nothing over chance (541: parks differ by 1.3 times chance) |
| **3a. Feet from the line** | fair or foul: largest on the line, gone 30 ft inside | Not largest on the line: largest 10 to 30 ft inside it (541's rows: 31 points at 3 to 7 degrees, 19 on the line). Fails |
| **3b. Within a corner infielder's reach** | waiting on the infielder: late on balls close by any infielder, up the middle too | not up the middle; by the lines a little more close to him. Fails, or can't be told |
| **3c. By exit speed** | soft balls later (he waits longer) | even, as 541 found |
| **4a. Marks at the landing** | low balls by the lines marked at the landing more often than in the gaps | no: 5 of 100 against 14 (541's table is out already, so this is no guess) |
| **4b. Relays** | throws from the corner are past what an arm reaches on the fly | the throw to second from the corner is 200 to 260 ft; a big-league arm reaches that. Relays carry under .1 s for second, more for third and home |
| **5. `gather`** | the gaps alone ask for less than .5 | the gaps ask for .3 to .4, the lines for 1.2 or more: .5 is a middle |

**What I think it is** (a guess, before the tests): not one of the four alone. MLB's batters by the lines are safe at second whatever their speed, so the ball isn't .8 s late each time: some are cut off and some get by him to the wall. Our outfielder always takes the first point he can reach, perfectly. *What this says about the tests:* the width by the lines should come out much larger than in the gaps, over .6 s.

**What could make this wrong:** the direction as written is the only thing tying MLB's ball to ours. If a ball written at 40 was picked up at 40 but crossed the infield at 36, our outfielder and theirs ran different ways.

**Part 1, guesses:** first 2.55 s: 34 to 36 ft against 34 to 35. Top speed: 28.1 against 28 or so. Arms: ours within 1 mph (they were fitted to it). Home to first within .03 s; home to second .1 to .2 s quick in ours on slow runners (no turn published to second alone). The ball: nothing published by time; only the carry and where it is written.
