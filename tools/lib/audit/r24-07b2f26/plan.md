# 7b2f26 (695): plan, written before any season is read
Base `t5` (`a75a19bb`). Part `t6`. Seasons 631 to 634 only, two rounds at most. Read whole first: `groundBall` (the misplay, the feed, the relay, the scoring), `hot()`'s two callers.

## The levers
| Lever | The one measure that pins it | Where it acts (from the code) |
|---|---|---|
| `BALL.misplay.four.at` = {1B, 2B, 3B, SS} | his hits and errors of 100 balls he had at 80 mph up (fair ruler, ours on MLB's mix) | the draw as he has the ball: chance = at x e^(ev x (mph - 90) / 10) x his Hands (x 2 on a dive), .9 at most. A misplay costs seconds (exponential, mean `time` 1.33) and drops his hurry; the race then says hit or out |
| `BALL.misplay.four.ev` | the four together, hits and errors of 100 had at 80, 90, 100 up: the shape only (each less the three's mean) | the same draw |
| `BALL.misplay.four.err` | the four together, errors of 100 had, all speeds | after the race, only if all are safe, he misplayed it, and he'd have had the batter at first clean |
| `BALL.two.pivot` | the relay's seconds by man (693's B) | seconds from the feed's arrival to the release, on every relay (also one the pitcher or catcher feeds, or through third or home) |
| `BALL.two.back` (takes `wide`'s place) | the same | the same line: seconds a foot of the feed x (1 + cos A) / 2, A the angle at the bag between the feeder and first |

**Read in the code, and handled:** `misplay.ev` is also the pitcher's and the catcher's slope, and `at`, `err` and `time` the catcher's. So the four get their own three keys under `four`; P and C keep theirs to the digit.
**Not touched by any level:** a liner that `hot()` drops (`stop.lost`, always a misplay) and wild throws (`ERR.throw`, by feet). Both are in the hits and errors.

**Why the long feed goes by feet and side.** `wide` is by feet only, so it charges third's 71 ft as much as first's; 693's seconds ask for about .2 s more than now's base at first, 0 at third, -.1 at short. The relay goes to first: a feed from third or short comes across the pivot man's body, already on its way; one from first or second comes from the side he must throw to, and he turns back. Feet x (1 + cos A) / 2 is the part of the feed that must be undone. *Chosen on 693's four known seconds, before any new row. On paper it is set beside the two plainer forms (feet only; a flat extra from the right side); the form stays this one unless another's misfit is less than half of it.*

## The paper
`t5` replayed on the copy; the recorder keeps each ball's own chance, seconds lost and what was at stake. A new chance p' reweights the same balls: misplayed ones by p'/p, the rest by (1 - p')/(1 - p). `err` splits the plays that could be scored. The relay's seconds are recomputed play by play. Fitted once, all levers together; not corrected from played arms. Round 2 only if a pinned row is past two errors (the seasons' and MLB years' joined).

## Each reading's rule
- By the bat: exit speed (5 bands) x launch, ours on MLB's mix, as 694. Under 80 mph: hits and errors of 100 by man, on MLB's mix.
- "Within" lines are read on the printed number, no rounding toward a pass. Errors: larger of the seasons' or the count's.
- Null pair: `t5n` less `t5`; a guard's move under it is no move.

## Told beforehand (mine; what would overturn it)
1. Levels: third .13 to .19, short .07 to .10, second .05 to .08, first .10 to .18 (now .11 for all): 3 in 5.
2. Slope under .15 (now .327): 3 in 4.
3. By the bat within 1.5 of 1,000: first and second yes, third yes, short no: 1 in 2 for all four calls.
4. Under 80 mph third goes past MLB in hits (slow balls were even): 3 in 5.
5. Relay within .04 s at all four as played: 3 in 5.
6. Runs move under .06 a team a game: 3 in 4.
