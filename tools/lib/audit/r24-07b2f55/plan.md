# Plan, step 7b2f55 (report 724). Written and pushed before any row, MLB's or ours, was read by this step

**What each piece is in the code (`ball.js`, `groundBall`, `throwTime`, `arrive`, `boxTime`, `clockRun`, `firstStop`, `keepAt`, `fieldAt` read whole at the copy).**
1. *The ball to the pick-up:* `T0`, the time of the path point where he has it (`flight`'s roll, `BALL.ground`; `firstStop` and `keepAt` choose the point).
2. *The hands, one number, not two:* `up = T0 + dive (.6) + fumble (BALL.misplay, a drawn time)`, then `ready(1) = up + xfer + ran`, less `hurry`. `xfer` is his position's constant (1B .65, 2B .60, SS .67, 3B .75 s, less his quick release, never under .2). `ran` is .0165 s a foot he ran past 8 ft. `hurry` is .7 of how much sooner this batter runs than an average one, but `t16f` and k75 set `BALL.adapt` to 0, so it is 0. Turn and release aren't apart in the game: nothing separate to read.
3. *The throw:* `.05 s + feet / (mph x 1.467 x .90)` up to 100 ft, the .90 sliding to .68 at 300 ft. The mph is his own constant, the same on every throw (no throw-to-throw spread).
4. *The first baseman's catch:* no seconds. The ball can't be there before he covers the bag (`cover`). Within 22 ft of first he runs it there himself.
5. *The batter:* box (.525 s, less .0345 a ft/s over 27.5, less .12 left-handed), plus a late start on a mishit, plus 90 ft by the speed curve (tau .74).
6. *The race:* safe by a logistic of the margin, .07 s wide. The even point of a clean race is 0.
**No conflict with the brief:** the hands are one number in both.

**How MLB's numbers are defined (their own pages, read first).**
- *`hp_to_1b`* (sprint page): **the page doesn't say from what moment to what moment.** It says only that a "competitive run" includes "home to first on topped or weakly hit balls". It gives left and right apart (`_lhh`, `_rhh`). MLB's glossary (mlb.com) isn't reachable from here; not routed round. Check set for it: the running-splits page's seconds at 90 ft, whose column says "since hit", by the same batter.
- *Arm strength:* the page averages **only the hardest throws: second, short and third the top 5% of throws (75 to qualify), first the top 1% (100).** So it is a man's best arm, not his usual throw. Ours throws one speed every time, so ours on the same cut is the same number.

**Ours:** `rec55.js` (draws nothing), `t16f` and k75, 631 to 634. **MLB:** low balls (launch under 10, no bunts, not Denver), 2024 to 2026, joined to the tracked place (`lib52`'s `nback`), had by that man.
**Bands:** exit speed under 75, 75 to 95, 95 up. Sprint under 26.5, 26.5 to 28, 28 up. In front or to the side by 723's rule (80 degrees), on both sides. Throw lengths 45, 90, 120, 135 ft. Depth cells: man x speed x launch (under -10, -10 up).
**1c:** `roll55.js`: our average ball's seconds to each depth by speed and launch, at each arm's levers; used the same way on MLB's balls and ours.
**1d, the even point.** Nobody on, second, short and third (first base mostly runs it there himself; given apart), errors left out both sides. Seconds left for the hands: m = batter's page seconds - roll seconds to the depth - throw seconds from the square's middle to first. Out = top x logistic((m - h) / s): h the even point, s the width, top the share of outs with all the time in the world (balls knocked down, dives). The throw: the page's mph at that position through the game's own throw formula.
- **Ours is read the same way with the same blurs** (the batter's seconds without this ball's late start, the position's mean mph, the same squares, the same roll table): h (blurred) of ours beside h of MLB's is the fair pair. Then ours with its true clocks, which shows what the blur does.
- Error: the larger of the fit's own (resampled) and the spread of the three years (four seasons).
- **What outs can tell apart:** a second fit adds a cost per foot of throw. A wrong constant (hands, release, the batter's start) moves h alike at every length; a wrong mph moves the cost a foot. So hands and batter's start can't be told apart by outs at all, whatever the error; only the batter's page number can do it.
**Part 2.** k75, nobody on, second, short and third, pick-up between MLB's 10th and 90th of its depth cell, a hit, and not knocked down. Margin lost = ball at first less batter at first. Against MLB's from part 1: batter (ours less the page's, same sprint and side), ball (ours less MLB's mean in the same cell, by the same roll), throw (ours less the page's mph at his length), hands (seconds spent less MLB's h; split into the constant, the run, the dive and the fumble). The same split on ALL such balls, since hits are picked for being late. On paper only: outs of 100 with each piece put at MLB's.

**Told beforehand (mine):**
1. MLB's typical batter on ground balls: 4.35 to 4.55 s: 3 in 4.
2. Ours is quicker than MLB's page in the middle by less than .10 s either way: 3 in 4.
3. Third's page mph is higher than ours by more than 1 mph: 1 in 2.
4. The k75 pick-up is later than `t16f`'s by .10 to .30 s in the middle: 3 in 5.
5. Ours' blurred even point is over MLB's by .05 s or more at k75 at all three men: 2 in 5.
6. In ours the blur moves h by more than .05 s from the true hands: 3 in 5.
7. The run's seconds (`ran`) are the largest part of the hands' excess in k75's hits: 1 in 2.
8. The cost a foot can't be told from 0 at two errors for at least two of the three men: 3 in 5.
