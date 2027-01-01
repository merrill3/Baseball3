# 7b2f34 (703): plan, written before MLB's part 0 or any season's row is read
Checksums on `c34` with the new levers left out: none `7aa3cff8`, `t7b` `8ab20ae1`, `t9` `8ecad8d6`. Read whole on `c33`: `groundBall`, `errorPlay`, `cover`, `toBase`, `safeBy`, `spread`, `clockRun`, `pickWords`.

## Part 0: MLB's readings, each with its rule
First only taken, under two outs, launch under 10, no bunts, no Coors, the man the search file names first (`end` 1 or 2), 2024 to 2026, as 696 to 702.
- **Went to second**: a double play, a force out, or a fielder's choice, of all balls he has. An error is NOT in "went" (696's rule). **Out at second**: a double play or a force out, of went. So "went, no out" here is only the scorer's fielder's choice: the errors are already out of the 90.5.
- **Turned**: double plays of (double plays + force outs).
- **Errors on his balls**, by the words, flags only: his throwing error; his fielding error; a catching error by second or short (the feed was missed at second); by first (at first). The words don't say which base a wild throw was meant for: I give the two ends (none of his throwing errors were feeds; all were).
- **By speed**: under 75, 75 to 90, 90 up; a row under 40 balls is marked few and not read. **By the runner**: thirds at 702's cuts (26.7 and 28.0 ft/s).
- Errors: binomial or the seasons' spread, the larger (`pc`).
- 🚩 The brief's 26.3 and 63.2 come from 699, whose rows are **every state with first taken**; 45.3 and 90.5 (696) are **first only**. I read both sets in both states, and pin all three rows in first only, the states the bar and the failure are pinned in.
- 🚩 **In first only, double plays = went x out x turned, by arithmetic** (a feed is his only way to two; ours also). So once the three rows are pinned, double plays in first only are no test. The tests are: by exit speed, the other states, and first only or nobody out.

## Part 1: the lever table
| Lever | The one measure that pins it | Where it acts (read in the code) |
|---|---|---|
| `BALL.two.pick.at.P[0]`, the middle of his bar (1.0 s; spread .4 kept) | went of 100 balls he has | In the choice, under two outs: he throws to second when the runner's seconds less the ball's pass a draw from this bar. Every state (a force at third he never takes unless he can carry it; home has its own bar). Two outs: no bar |
| `BALL.two.failP` (new; off: no draw) | 1 less out at second of went | After the race says out, on his fed ball, under two outs: no out, no relay, scored a fielder's choice. `BALL.two.fail` asks for first to short by name, so he has none today |
| `BALL.two.lateP` (new) | turned of 100 with the lead out made | Added to the pivot's release after his feed, past the turn's .2 s floor, in every state. The batter's out is then the usual race (`playSd` .07) |
| `BALL.two.barC` (new) | the catcher's went | The catcher's ask at second. Today he has the .12 s of whoever isn't named; `pick.at` refuses a third name, so it is its own word |
| Not levers | | the four's numbers; first's bar; the runner; his misplay and reach; who has the ball; the bat; `know` (neither man has it) |

**The code and the table agree on every "acts in", so no question to the architect.** Two things the code already does:
1. **A wild feed is there already**: after the choice, with chance `ERR.throw` x hands x feet / 100 (.00864 for 100 ft), everyone is safe and it is scored an error, outside "went" as in MLB's rows. No error exists for a feed the cover man misses. Neither is `failP`'s.
2. **The ball already waits for the cover man**: its time at second is the later of the throw and the man. `lateP` is what that wait doesn't hold: he comes across the bag and must stop and turn. I print how often the man is the later one.

**Order of the fit**: bar, then `failP`, then `lateP` on the balls the new bar sends, all by sums over each draw, not by drawing. The relay of a ball not thrown there in `t9` is worked out by the same formulas (recorder S34); first checked against the played relays. The spread stays .4 unless part 0's went by speed differs between bands by more than two errors AND ours on paper misses that difference by more than two; then I say so before fitting.

## Part 2
`t10` = `t9` + the four numbers, once on 631 to 634, beside `t9` and its null pair `t9n` (`BALL.nil`). A second round only if a pinned row is past two errors on **`t9`'s, `t9n`'s and `t10`'s balls together**, replayed at `t10`'s numbers (chosen now: in 702 it was chosen after).

## Part 3: rules
\* past two errors from MLB; MOVED past two errors from `t9` and past the null's shift. Rows by exit speed and by state are read, none fitted. Proof line first in every reader.

## Told beforehand (mine; each with what would overturn it)
1. MLB's turned in first only is within 3 of 63.2. *Over: the states differ.*
2. The pitcher in `t9` already goes 38 to 48 of 100, so his bar moves less than .2 s. *Over: 699's "as often as MLB's" was the mix.*
3. `failP` is .08 to .10: the race itself is never lost at a bar near 1 s.
4. `lateP` is .12 to .25 s.
5. Went by speed: ours leans on speed more steeply than MLB (90 up less under 75 off by 10 or more), since a hard ball is early and the bar reads only time.
6. Double plays he starts, every state with first taken: within 3 of 26.3; the miss is over, not under.
7. `barC` is .5 to 1.0 s, and the catcher's double plays fall under MLB's.
8. The four: no guard row MOVED.

## Part 0, what came back (MLB only; before any season's row was read)
| first only, his balls (MLB, its years, error) | all | under 75 | 75 to 90 | 90 up |
|---|---|---|---|---|
| went of 100 | 45.3 (49 43 44) 1.8; 1,118 balls | 37.2 (2.5) | 62.8 (3.5) | 53.4 (3.2) |
| out at second of went | 90.5 (90 89 92) 1.3; 506 | 90.4 | 88.6 | 92.4 |
| turned of lead out made | **65.9** (70 61 66) 2.4; 458 | 55.9 | 74.3 | 77.0 |
| double plays of balls had | 27.0 (2.1) | 18.8 | 41.3 | 38.1 |

Every state with first taken: 49.1, 84.6, **63.2**, 26.3. Catcher, first only: went 15.8 (3.4) of 114 balls; 18 gone, 14 outs, 5 double plays: too few for anything but the went.
- 🚩 **The "fielder's choice, nobody out" IS an error, nearly always.** Of his 48, 42 have an error in the words (36 his throw, 2 his glove, 4 second's or short's glove) and the runner went on to third in 21; 6 have none. By the event column they are fielder's choices, so 696's "went" holds them and its error rows don't. **Of 100 gone: 8.3 (7.8 10.8 6.2) an error, 1.2 none.** My rule above ("the errors are already out of the 90.5") was wrong.
- **The four's too** (looked at because their `fail` .0448 was pinned the same way): 357 of 388 have an error, 3.7 of 100 gone; .3 have none.
- The code has two things for this: a wild feed (.00864 x hands for 100 ft; scored E, everyone up a base, outside "went") and `fail` (no out, no error, the runner stops at second).
- **So the brief's pin, "out at second of 100 gone, less the errors", is .012 read strictly and .095 read as its 90.5 is counted. Asked the architect before any season is read.**
- The runner's sprint, slow, middle, fast: went 48.3, 45.8, 42.1 (2.5 to 3.3): fast less slow -6.2 (3.7).
- Added before any season's row was read: the paper fits on `t9`'s and `t9n`'s balls together (the same engine, one draw apart: twice the balls).
- **The architect's answer (before any season's row was read):** `failP` at the 90.5 as 696 counts it, scored as the four's (a fielder's choice, no error, no extra base); the relay pinned on first only's 65.9; told line 2 scored on every state; the errors counted here for a later step, nothing of them fitted.
