# 7b2f20 (688): plan, written before any season's row was read
A part (`t5`) on the scratch copy `/root/w/c20` (`copy20.sh`), base `t3e`. Seasons 631 to 634 only. Levers off: `7aa3cff8`, `cfa2be74`, `d967b5d0`, `39096a04` all came back (`out/checksums.txt`).

## 1. The lever table (read from the code: `hop()`, `flight()`, `infieldStop()`/`firstStop()`, `groundBall()` to the throw)
| lever | pinned by | where it acts |
|---|---|---|
| `BALL.push`, at most two of: `rim` (the topspin the ground feels at most, ft/s at the skin), `grip` (friction against topspin, times the blow), `fwd` (at most a share of the forward speed coming in), `share` (part of the push kept) | feet from home where a ball is picked up: steepness -66 and under, -65 to -51, -50 to -36, by exit speed under 40, 40, 50, 60; 10th, 50th, 90th (MLB, 685) | in `hop()`, only when the skin turns faster than the ball travels. **In practice the first bounce only:** `rim: true` cuts the spin to the ball's own speed after it, so later bounces have only what the air took. By the spin rule (a line in launch, bat climb and exit speed) the skin of a ball at -35 or flatter is slower than the ball (about 40 to 50 ft/s for 60 or more), so **the ground holds it back and the lever never sees it**: the guard should hold by construction, not by luck |
| `BALL.misplay.C.slow`: the catcher's own flat chance of a misplay on a ball under 60 mph | hits and errors of 100 of his balls under 60 (MLB 9 to 12, by year in 648) | after he has the ball (`groundBall`): seconds lost, drawn with the infielders' mean (1.329) and scorer's share (.311). Not whether or where he gets it. A hit comes only if the loss passes his margin. Today he has the infielders' slope by speed: about .02 at 40 mph |
| `BALL.misplay.P.slow`: the same for the pitcher (his 2.1 s, no errors, 681a's rule) | hits and errors of 100 of his balls under 60 (MLB 11 to 14) | as above. **Today his slope, fitted on hard balls (681), already gives .17 to .30 here with 2.1 s lost.** 648's "7 of 100" was read before he had any misplay, so he may need no new number: it is used only if his row is past two errors with the push mended |

*Checked against the brief:* the push acts where it supposes. The one thing that differs is the pitcher's level today (above); the brief's "at most one" allows none, so no question is needed.
**What each push form is.** `rim`: a ball hit far off the bat's middle slides on the bat and takes less spin (answer 15, point 3). `grip`: loose dirt shears, so friction has a limit (point 2). `fwd`: the mirror of the loss's cap at half the forward speed; no physics behind it beyond symmetry. `share`: no physics; there to show if the shape is wrong. Worked by hand before any fit: the push as it is hardly depends on exit speed for steep balls; MLB's table wants some push on the slowest and none on the fastest, which `rim` gives (2/7 of what the skin has over the ball, and the ball's speed rises) and `grip` doesn't (it grows with the blow).

## 2. Fitting rules
1. Paper: `t3e` replayed on 631 to 634; every fair ball under -35 and 70 mph asked again under each `push` (flight and `infieldStop`, `rec20.js`). Score: the sum over the cells' three percentiles of ((ours - MLB) / e) squared, e from both counting errors and 3 ft. Cells under 30 MLB or our balls are left out.
2. The four single forms first, then the pairs rim+share, rim+grip, rim+fwd, grip+fwd. Two numbers only if they cut the best single form's score by a fifth or more. Near ties (within 5 of 100) go to the form with physics.
3. Then the men on their own rows at that push: hits = the chance the seconds lost (exponential) pass the margin at first, worked on paper; `slow` set so the row is MLB's three-year mean. Not corrected cell by cell from the played arm.
4. Play `t5` once. A second round only if a pinned row (all pick-up cells pooled by band at the median; the catcher's; the pitcher's) is past two errors.
5. **The covers check:** also played, if room, is `t5` without the men (`t5b`), to see whether push or men carry the hits. If not played, it is given from paper and said so.
**Errors:** ours and MLB's the larger of counting and the years' (seasons') spread over root n. The guard moves if `t5` less `t3e` passes one joint error, on balls from -35 up: feet where had (median, under 70 mph), hits of 100, and each man's share.

## 3. The reads
Pick-up feet; untouched end; who under 60 mph; soft chops by man of 1,000 low balls (chop: under -15 and under 75 mph in 683; the brief's 30 ft count: pitcher and catcher within 30 ft); hits and errors of 100 by man under 60, and hits by the batter's seconds to first on the pitcher's, catcher's and corner men's balls (slope a second, line by least squares); the guards; runs.

## 4. My told lines
1. `rim` is the best single form: 3 in 5. Two numbers pass my fifth rule: 1 in 2.
2. Best `rim` is 40 to 65 ft/s: 1 in 2.
3. The pitcher needs no new number: 11 in 20.
4. The catcher's `slow` comes out .15 to .35: 3 in 5.
5. The catcher has under 8 of 100 balls under 50 mph (he starts late and the pitcher and third get there), against the architect's 8 to 14: 1 in 2.
6. Third's soft chops fall by less than half the gap: 3 in 5.
7. The guard holds on all three: 4 in 5.
8. Infield hits rise by under .15 of 100 balls in play: 3 in 5.

## 5. Chosen on paper, before `t5` was played
- Push: `share` .2 scores 310, `grip` .05 317 (within 5 of 100: the one with physics), as it is 1,950, no push 480. The best pair (`rim` 50, `fwd` .3) scores 261: 16 of 100 better, under my fifth. **So one number: `grip` .05.**
- Men, matched on launches under -35 (paper only replays those): catcher `slow` .236. Pitcher: with the push mended his row on paper is 20.5 for MLB's 15.8, past two errors, so he gets his number: `slow` .126, *down* from the .17 to .30 his hard-ball slope gave.
- `t5b` is `t5` without the two men's numbers.
