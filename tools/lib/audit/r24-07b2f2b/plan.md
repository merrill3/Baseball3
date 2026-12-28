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

# 544b: the angle against the distance, what I expect, written before any of it is run (Dec 27, 2026)

*Seen already, so no guesses:* 544's tables, the architect's fit in 544a, that Savant's page has its estimate for 2021 to 2023, and what kinds of play the page holds. **It holds more than 544 used:** a runner on first going to third on a single, a runner on second going home on a single, and tag-ups from third on caught flies. In most of those the outfielder runs *at* the base he throws to, from far and near, which is where the angle and the distance come apart.

**For second base the throw's length and the pick-up's distance from second are the same number,** so only one goes in the fit there. At third and at home they differ, and both go in.

| Question | If it's the turn | If it's the long throw | What I expect |
|---|---|---|---|
| **1. 2021 to 2023** | | | The same excess by angle within its error; about twice the plays |
| **2. Both in one fit, second base** | the angle keeps its weight | the angle goes to nothing | Both stay, each at about half: angle +.4 to +.7 (a step of 60 degrees), distance +.5 (50 ft) |
| 2b. One distance, different angles | grows down every column | flat | Grows at 200 ft and more, flat nearer |
| 2c. One angle, different distances | flat | grows along every row | Grows, less than the angle does |
| 2d. How far apart they can be told | | | They go together at r .7 or so; no plays at all with a big angle and a short throw, few with a small angle and a long one |
| **3. Savant's estimate by distance alone** (small angle, long throw) | even | over it more, the longer the throw | Even within 5 of 100 to 250 ft, then a little over |
| 3b. The same on first to third, second to home, tag-ups (he runs at the base) | even | grows with the length | Even: Savant fits its estimate to results, distance is in it, so a fault of distance alone should have been fitted away. *If it isn't even, Savant's estimate can't carry either cause* |
| **4. Third and home with distance in** | angle + | length + | Neither clear: angle within 1.5 errors of nothing |
| **5. The long throw** | ours right | MLB's slower than ours from 250 ft | Relays rare under 220 ft, half of the throws by 300. Ours within .15 s to 250 ft and too quick at 300 by .2 s or more, since a ball at 87 mph can't get there on the fly. A better arm should stop helping where the relays start |
| **6. Left over right** | | | The throwing hand: nothing. The park: nothing that repeats. The batter's side: part of it (a right-hander starts .1 s farther from first; if Savant's clock starts at the pick-up that is in it already). I don't expect to find it |

**Verdict I expect:** both, the turn the larger by the lines, or not told apart. **What could fool this:** the angle is ours (a plain ball, an average spot) and noisier than the distance; the noisier of two that go together loses its weight to the other. So I'll measure how noisy each is, and give the fit mended for it beside the plain one.
