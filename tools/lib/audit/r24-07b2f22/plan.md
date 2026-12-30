# 7b2f22 (691): plan, written before any season's row was read
A part (`t6`) on the scratch copy `/root/w/c22` (`copy22.sh`), base `t5`. Seasons 631 to 634 only.

## 1. The lever table (read from `firstStop()`, `infieldStop()`, `after()`, `reachT()`, `skip()`, `hot()`, `groundBall()` to the throw, `playOut()`'s calls)
| lever (`BALL.reach.P`, at most two of the four) | in baseball | pinned by | where it acts |
|---|---|---|---|
| `take` (seconds) | a chop near the mound is the pitcher's: he takes it if he can be there no more than this long after a corner man could | his share of low balls by steepness (three bands) and exit speed (40, 50, 60, 70 to 85), MLB by year, and by direction (within 8 degrees of the middle, 8 to 20, wider) | who has a ball that two men can get to. Not whether he can get there. The ball is then had later, so the out is closer |
| `wide` (feet) | he leaves a ball too far to the side to the corner man | the same | which points of the ball's path he may take it at: nothing past this many feet off the line from the plate through his spot |
| `late` (seconds, a mean, drawn each ball) | how he lands after the delivery varies | the same | when he starts, both in "can he" and "when". Every ball, the hard ones most |
| `early` (seconds) | off the mound sooner | the same | as `late`, the same for every ball |
| `BALL.misplay.P.at`, `.fall` | the less time a ball gives him, the more often he only knocks it down | hits and errors of 100 of the balls he has, 681's four kinds | after he has it: the chance he loses time, at x e^(-fall x seconds since contact), all speeds. **In place of `slow` and the slope; 681's 2.1 s and "no errors" stay as they are (not refitted, so not counted as new)** |

**What the code does today.** The first man there has the ball; the pitcher gets no preference and no order (`way.yield` is unset). His rule for "can he" is .05 s later than his own legs; his "when" is by his own legs, so a negative `after.P` alone can't make him sooner. His spot varies by 7.5 ft each way, his first step doesn't vary. `hot()` can still take a quick ball off him after this (`quick`, by seconds).
**Against the brief:** its three kinds of number (when he starts, how far to the side, who yields) each have a place in the code, and each acts where it supposes. No question to the architect.
**What I expect of the forms:** a level share needs more of the fast chops and fewer of the slow. `take` gives the first, hardly touches hard balls (683's paper), and can't give the second, as he is first to nearly all slow ones. `wide` can.

## 2. Rules
1. Paper: `t5` replayed on 631 to 634, every low ball asked again under each set. Score: the sum over his cells (3 steepness by 40, 50, 60, 70 to 85, and the 3 directions for chops under 75 mph) of ((ours - MLB) / e) squared, e from both errors and 2 of 100. An error is the larger of counting and the years' spread over root n. Hard balls near him are a guard: a set is out if his hard no-chop count moves by over 5 of 100.
2. Singles first, then pairs. A second number only if it cuts the best single's score by a fifth. Ties within 5 of 100 go to the simpler story: `take`, `wide`, `early`, `late`.
3. Then `at` and `fall` on that set's own balls: a hit if the seconds lost (exponential, mean 2.1) and the close play's luck pass his margin at first; least squares on the four kinds in errors. The paper's level is checked first against `t5` as played, and if they differ by kind that difference is shown, not corrected.
4. Play `t6` once. A second round only if a pinned row is past two errors, and says what moved.
5. The null pair: `t5` with `BALL.nil` (one more draw a ground ball), the same four seasons. A guard has moved only if it passes both one joint error and the null pair's shift.
**What each reading can't say:** MLB's written places for corner men are drawn toward their spots, so feet and direction lean on the pitcher's own balls; the paper asks only who is first, not what `hot()` takes off him.

## 3. My told lines
1. `take` is the best single: 3 in 4. The second number passes my fifth and is `wide`: 3 in 5.
2. `take` lands at .4 to 1.2 s: 3 in 5.
3. Seven of the nine steep cells within 6 of 100: 2 in 5 (the catcher, who takes none at -65 to -51, leaves the 40 mph cell too high).
4. Third's soft chops under 37.5: 3 in 4.
5. The catcher's share under 50 mph falls by under a tenth: 7 in 10.
6. Hits and errors on his soft chops rise (he takes later balls), and all four kinds aren't within two errors: 3 in 5.
7. Infield hits rise by 1 or more of 1,000 low balls: 1 in 2.
