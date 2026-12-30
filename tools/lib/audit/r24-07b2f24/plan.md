# 7b2f24 (693): plan, written before any reading (paper only; no lever, no arm, nothing fitted)
Ours: `t5` (`a75a19bb`, came back before this was written) on spent 631 to 634. MLB 2024 to 2026. Low balls: launch under 10, no bunts, Denver out; ours cut at 9.5 (MLB's launch is in whole degrees). Errors: the spread of MLB's three years and our four seasons, together, or the count's own error if larger.
**Read in the code before this was written (not a result):** 667's rows "hit, second" sort balls by the man whose usual SPOT is nearest the ball's line, whoever had it, and hold the pitcher's and catcher's balls; a hit that went off a glove to the outfield counts as through. 692 sorts by who had it. So the two may not be the same balls at all.

## Part 1. Rule
Walk from 692 to 690, one change a step, hits by man, ours less MLB: (0) 692 as it was; (1) our launch cut at 9.5; (2) MLB's balls written to an infielder that an outfielder ended with counted as in ours (through); (3) sorted by the nearest spot in place of who had it, the four only; (4) the pitcher's and catcher's balls let in; (5) ours on MLB's mix (667's weights: side, first held, speed, launch, inside man and feet); (6) 690's number (667's printed row moved by `t5` less `hb3`). **The step that parts them is the one that moves second and short together most.** They agree if step 5 is within 1.5 of step 6 at every man.
**The fair ruler for the men, set now:** a ball belongs to the man who ended with it; a ball off a glove that an outfielder ended with is through on both sides; ours on MLB's mix of speed, launch, side, first held, and of where the ball goes (nearest man and feet). On it, by man: outs, hits, errors. And outs within 10 ft of the spots, split by who had the ball: is it the four or the pitcher?
MLB's direction: tracked places, spread over their 15 ft square, for the plays joined; a play not joined borrows the place of a joined one with the same man, result, side and speed band; pitcher, catcher and outfield at the written place.

## Part 2. Rule
First only taken, under two outs, out made at second. Turned of 100 by the batter's season seconds to first (ours: his own seconds, no mishit loss), bands of .1 s; a logistic curve through the plays, its midpoint and width (10 to 90). **Lateness A = our midpoint less MLB's** (a slower batter needed). **Lateness B = the seconds taken off our own throws' arrival, play by play through the game's own chance, that give MLB's turned of 100 on the same batters.** B is what I trust if A's midpoint falls outside the 10th to 90th of batters. By man and three speeds (under 75, 75 to 90, 90 up).
Legs from the code (`groundBall`, read whole): stop; stop to feed (transfer less `two.feed`, run, `two.run`); feed's flight; the turn (`two.pivot`, `wide`, `sd`, less his release); the throw; or the wait for the man at a bag. A recorder line in a scratch copy shows them; the checksum must stay `a75a19bb`. A leg "could hold" the lateness if its median less a floor I name is at least that long.

## Part 3. Rule
Balls each of the four had (the fair ruler's "had"). Time = seconds from bat to where he met it. MLB: tracked distance from home turned to seconds by OUR ball's own map (speed, launch, distance to seconds, from `t5`), checked on ours. Five bands with MLB's four men together cut into fifths; exit speed under 70, 70, 80, 90, 100 up. **The brief's rule, made exact:** a band agrees if all four men are within two errors of the four's mean there; "with time" needs four of five by time and fewer than four of five by speed. Read on errors alone (the cleaner mark of a misplay) and on hits and errors; the verdict needs errors alone, and I say if the two differ. Then hits of 100 by the batter's thirds inside time bands.

## Told beforehand (mine)
1. The parting step is who the ball is counted for (steps 2 to 4), not the scatter's weights (step 5 moves each man under 1.5). 4 in 5.
2. On the fair ruler hits: second +1 to +3, short +3 to +6, third -5 to -2. 1 in 2.
3. Outs within 10 ft: at least half of the -9 stays with the four. 1 in 2.
4. The relay is .2 to .35 s late by B, later at third than at short. 3 in 5.
5. The turn (pivot) is the leg that could hold it. 1 in 2.
6. MLB's misplays don't pass the rule: third stands above the others at the same time. 3 in 5.
