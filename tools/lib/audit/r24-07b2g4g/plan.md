# 7b2g4g (report 752): the plan, written before any count
Measuring only. Working set `joined3`, spent seasons 631 to 634. No verdict, no fit, no build.

## What I read in the engine before writing this (`js/core/pitch.js`, `resolve`)
- A swing misses for one of two reasons: its timing is past 80 ms, or the bat passes farther from the ball (`off`) than its `reach`. Both are settled BEFORE the depth, the place along the bat and the collision, so a missed swing of ours has no place along the bat; where the bat would have been on its timing (`meets`) can be worked out with no draw.
- Bat speed enters the miss in one place, `SWING.push`: the speed over usual, with the two-strike and reaching losses left out, capped at +3.11, raises what bad TIMING costs the reach (.242 a mph on fastballs, .062 on slow pitches). A well-timed fast swing misses no more than a slow one. What is late or early is also slower, so timing ties slow swings to misses too.
- Two strikes: the swing is slower (`slow.two`) and the spread is its own.

## The recording
`copy.sh` = 749's, then `see752.sh`: one recorder line at the miss (B3.miss752: no draw). `rec752.js`: `OUT.f32`, 737's 41 columns for touched balls, byte for byte as before (so 749's own readers run on it: the proof); `OUT.sw.f32`, 46 a row for EVERY swing: the 41 (route 0 = missed; what a miss doesn't have is NaN), then balls, strikes (before the pitch), missed for timing alone (1) or for place (0), the push's own mph, and the touched row's number. Proof: the 1,000 games' checksums `7aa3cff8` and `98465d0a`; 749's part 0 to the digit; swings, misses and fouls equal to the game's own log.

## MLB
Balls in play and fouls: 737's `fetch.sh` (728's and 734's). Misses: my `misses.sh`, the same search, ten days a file, the labels swinging strike, swinging strike (blocked), foul tip, one request at a time, curl's own User-Agent, stop at a refusal. Dropped: bunts (by label or words), Colorado, doubles by game, batter and pitch. **A missed swing has a bat speed and no place of contact: nothing is read by depth for misses.** Foul tips: a miss in the main rows (the rule book's strike); every headline also with them as fouls, since our game has no foul tip.
- First, how many swings of each kind lack a bat speed (a checked swing often does). If misses lack it more than touched balls, each step's shares are also given with each kind weighted back to its full count.

## The hitter's own mean and the steps
A unit = a batter on one side of the plate (ours also by season), 50 swings or more, bat speed 50 up, within 10 mph of the mean: 750a's rules. Own mean over ALL tracked swings (main) and over touched balls only (beside it). Steps of 1 mph centered on -8 to +8.

## Counts
1. Miss share of all swings; its error; by pitch kind, speed class (fastballs under 93, 93 to 96, 96 up; slow pitches under 80, 80 to 86, 86 up), side and height thirds (MLB's own thirds of all swings, used for both), strikes.
2. Miss share by step: all; by each of those cuts; under two strikes and two. A second form "held": within cells of kind, speed class, side, height and two strikes (fixed effects), set to each side's own level. Then of 100 swings missed, foul, fair by the same step. Rise from the mean to +6 with its error.
3. Two-strike share of swings by step, all swings and touched. Bat speed less own mean by 3-inch depth step on TOUCHED fastballs (own mean over touched, as 750's -1.24), all and in the zone (within .83 ft of the middle, 1.5 to 3.5 ft), pooled, under two strikes, two strikes; the fall from 33-36 to 45-48 and its error. Ours also by `meets` with the misses in: does the fall go away when the swings that missed are put back? (ours only).
4. Exit speed by launch step, touched and fair apart (fair = the balls in play, caught foul flies in for the distribution; the "95 up a game" row as 750a counted it, ours without caught foul flies): a game, mean, SD, 10, 25, 50, 75, 90, 95-up share. Glanced balls both ways.
5. Bat speed of misses and touched: mean, SD, 10, 50, 90 within the same cells (misses' mix).
Also: of 100 SWINGS at each step, how many are hit 95 up, all launches (misses in the base).

Errors: MLB, the larger of batter-clustered and the three years' spread; ours, the four seasons' spread. Cells under 30 THIN.

## Told beforehand, mine
a. MLB's misses lack a bat speed more often than its touched balls do (checked swings): 7 in 10.
b. Ours rises from the mean to +6 on fastballs but under 1.5 points on slow pitches: 7 in 10.
c. Missed swings are slower than touched ones at the same pitch on BOTH sides (by 0 to 2 mph): 6 in 10.
d. With our misses put back by `meets`, our fall past 35 inches on fastballs shrinks by less than a third: 6 in 10.
e. Our median exit speed on all touched balls is over MLB's mostly on fouls, not fair balls: 6 in 10.
