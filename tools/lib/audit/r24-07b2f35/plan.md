# 7b2f35 (704): plan, written before any row was looked at
Measuring only. `t9` (`8ecad8d6`), base `t8`, null pair `t8n`; seasons 631 to 634 (spent). Balls: first only taken, under two outs, launch under 10, no bunts, fouls out, high parks out, as 702. Checksums came back before this was written: none `7aa3cff8`, `t8` `f9ba6827`, `t9` `8ecad8d6`.

**Read in the code, before rows** (`ball.js` of the scratch copy, whole `groundBall`, `offense`, `mishitLate`, `boxTime`, `inPlay`):
- The choice under two outs never reads the batter. `tb` only makes `hurry`, which shortens the throw to FIRST, and first's margin is compared with nothing unless two are out. Where the fielders stand doesn't read the batter's legs.
- **Our batter's seconds to first (`tbat`, 702's cut) hold `late`: a mishit on THIS ball makes the batter leave the box later** (`BALL.mishitBox` x (the ball's mishit loss less the middle)). MLB's `hp_to_1b` is a season's average. So our "fast batter" third is partly "ball struck better", a sort by the ball; MLB's isn't. That may be the whole +5.0.
- So `rec35.js` records, drawing nothing, the batter's own speed, `late`, his side and his slot, in the recorders' row order.

## Three cuts (ours), each side's own thirds, runner in the middle half of MLB's sprint
(a) 702's: `tbat`. (b) the season's clock: `tbat` less `late` (his legs and his side only), the like of MLB's `hp_to_1b`. (c) his sprint alone, beside MLB's `sprint_speed`. Three arms pooled is the number judged; each arm beside it. Error: the larger of the binomial and the seasons' spread, slow and fast joined.

## Rules, set now
1. **MLB's slope** (under 75 mph, fast less slow): not zero only past two errors on BOTH its clock and its sprint (the brief's rule). Its three years printed. A wider cut (every runner, weighted so each runner third counts the same) is printed beside it and judged by nobody.
2. **Ours:** real if past two errors on cut (b) AND cut (c). If it is past two on (a) only, the finding is "the reader's clock", and 702's row is struck.
3. **Weights:** each of side, man, feet from second (under 30, 30 to 50, 50 to 70, 70 to 90, 90 up), direction (five bands of 18 degrees), exit speed inside the band (under 50, 50 to 60, 60 to 65, 65 to 70, 70 to 75), the runner's sprint (thirds of the middle half), one at a time and all by raking. Each of ours' batter thirds to the same third of MLB. A weighting "takes the gap away" if ours less MLB ends within one error; "half" if ours' slope ends at half or less. Run on cut (a), the one that showed the gap, and on (b). Beside them ours' fast third to ours' slow third's mix: which one makes ours' own slope.
4. **Players or fielders:** fielders if a slope past two errors is left on (b) with everything raked; players if it goes with the mix; the reader if (b) never had it.
5. **Part 3:** a ball with no race is an out on the batter caught in the air by the man who has it: MLB's by the play's words (lines, flies or pops out or into a double play; only the flag kept), ours by the result code of a ball caught before the ground. Both out of both sides, then went at 90 up by man. "Level" = within two errors. MLB's share of them by speed and man beside ours. `went` in 702 counted MLB's line-drive double plays as gone to second: the count is given.
6. **Part 2, short:** judged only on sorts by the ball: direction, exit speed and launch. Feet from second is printed (the brief asks for it) but not judged, as it depends on where he got to. A cell is judged only with 100 balls on each side; real = past two errors on `t9` AND on the three arms pooled. To the bag himself: MLB by the words (one fielder named on a force at second), ours by `car2` (he runs it there inside 22 ft); both counted as gone. What ours does instead and the race against the bar are ours only: description.

## Told beforehand (mine)
1. On (b) ours' slope under 75, pooled, is half or less of (a)'s: 3 in 5.
2. MLB's by sprint is smaller than by its clock and not past two errors: 4 in 5.
3. On (b), ours less MLB's is within two errors: 7 in 10.
4. On (a) exit speed inside the band takes more away than any other single weight: 1 in 2.
5. MLB's share of no-race balls at 90 up is 5 to 9 of 100: 3 in 5.
6. Near the bag MLB's short takes it himself more often than ours: 1 in 2.
