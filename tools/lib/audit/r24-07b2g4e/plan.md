# Plan, 7b2g4e (report 749): where the ball is met, ours beside MLB's, on ALL TOUCHED balls
Written and pushed BEFORE any count, MLB's or ours. Measuring only: no verdict, no fit, no build. The brief: `docs/overhaul/r24/07b2g4e-where-the-ball-is-met-all-touched.md`.

**Balls.** MLB 2024 to 2026: balls in play (bunts out) and fouls (Savant's label "foul"), with bat tracking and an exit speed, Colorado out: 734's `touched()`. Ours: `joined3`, seasons 631 to 634 (spent), 737's recorder, high parks out, every ball touched whatever became of it; launch rounded to a degree. "Fair" means in play on both sides (a caught foul fly is in it). A glanced ball of ours has the losses a ball in play pays put in (737's bench, `PAID=1`; `joined`'s and `joined3`'s swing levers are the same: only `ERR.onHit`, `ERR.catch`, `ERR.drop` differ). As written is shown only where the two differ and it matters.
**Depth** is inches out front as 737 has it (`dep`). Six bands: cuts 17.8, 24.0, 28.4, 32.9, 39.6. **Pitch side:** feet toward the batter, cut at -.304 and +.168 for both (outside, middle, inside). **All launches together.** Speed lost is 1 - exit speed / (1.23 bat + .2116 pitch), cut to 0 and .7; hard is 95 mph up.

## The judging form (the same code for both)
1. For each pitch side, twelve 3-inch steps from 12 to 48. The step's effect on (a) hard share and (b) speed lost, with bat speed (3 mph cells) and pitch speed (4 mph cells) held: 737's `held(turn=False)`, each step a dummy. The turn is NOT held: it holds the launch, which a foul's depth moves.
2. The twelve effects are smoothed once (a quarter, a half, a quarter; the two ends as they are). **Best depth** = the step where the smoothed curve is best, moved by the parabola through it and its two neighbours (none at an end step).
3. **Loss against the side's OWN best:** the smoothed curve at the best step less the smoothed curve 2 and 4 steps deeper (6 and 12 inches) and 2 and 4 steps farther out. A step past 12 or 48 is "na", not guessed. Loss is written as a positive number: points of hard share, and points of speed lost.
4. **(a), the hard share, on all touched balls, judges. (b) stands beside it. The same on fair balls only stands beside both.**
5. **Errors.** MLB: 200 draws of batters, the best step found anew in every draw; and each year by itself. Ours: the four seasons' spread over 2, the best step found anew in each. A step under 30 balls is THIN and its season or year judges nothing.
6. What the fair-only view hides: for each side and system, all-touched less fair-only, in best depth and in the four losses.

## The other rows
- **0. Proof:** balls in play a game; 737's Table 1, under 10, fair; MLB's 356,391 and 372,109; checksums. Nothing further is read until these are back.
- **2. Fouls by band:** foul of 100 touched by six bands, for all balls and the three sides; hard share of the band's fouls and of its fair balls. MLB also with its fouls that lack a speed counted in by band and side (a foul with a depth but no exit speed), since ours lacks none.
- **3. The place along the bat** (`spot`), by band, on fair low balls (under 10) and on all touched, then by side: mean, SD, 10th 50th 90th; share past 43 and 46 inches; tip's loss = sq x lose x `end` and hands' loss = sq x size x (inches short of `from` / 10)^pow, each alone, mean 50th 90th, of 100, with `sq` as `pitch.js` has it. They add up to `lossBar` (checked against the engine's own on every ball). Spread inside a band: each part's covariance with the place over the place's variance (the parts add to 100): depth, side (`along.foot`), height (`along.up`), draw (`along.sd`). The reach of an inside pitch out front (`reach.inside`) is in depth's part.
- **4. The shift:** best depth, inside less outside, all touched, in inches and for each foot between the two thirds' mean pitch, beside `along.foot`/`along.per`.

## How the architect's five are scored
1: inside, all touched, hard share: MLB's loss less ours, 4 or more at BOTH 6 and 12 deeper (one of two is "half"). 2: ours more than MLB at 6 farther out, on two sides or more (an "na" counts as no). 3: our shift smaller than MLB's (part 4). 4: fair low balls, mean tip's loss; all touched said beside it. 5: part 2, all balls, tracked.

## Told beforehand (mine)
1. MLB's inside loss 12 inches deeper than its own best is 10 points or more: 7 in 10.
2. MLB's best depth is farther out on inside pitches than outside ones by 6 inches or more, all touched: 7 in 10.
3. **Against the architect's 3:** our shift is as large as MLB's or larger, because one foot inside moves our place as much as 28 inches of depth does: 3 in 5.
4. Inside bands 2 to 5 the pitch's side is 35 to 55 of 100 of our place's variance and the draw under 60: 3 in 5.
5. Our band 6 fouls are hard less often than MLB's 21.1, with the losses paid: 3 in 5.
6. Fair balls only put the outside third's best depth deeper than all touched do, in both, by 2 inches or more: 3 in 5.
