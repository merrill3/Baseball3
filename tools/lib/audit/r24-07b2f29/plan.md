# 7b2f29 (698): plan, written before any season's rows were read (Dec 30, 2026)
Read whole in the copy (`/root/w/c26`, `t6`): the misplay in `groundBall`, `inPlay`'s two ways to a ball, `bestCatch`, `catchable`, `hot`, `firstStop`, `firstToBall`, and `hit`'s opening.

## What the code does with a level ball at the pitcher
1. **The gate.** It can be caught in the air only if it lands more than 40 ft out (or launch is 10 up). Otherwise it is a ground ball from the start.
2. **The margin.** `bestCatch` gives his seconds to spare. The chance is `logistic((margin - catchAt) / catchSd)` (.045, .09, shared by all nine), and 1 from .35 s.
3. **The quick ball.** `hot` (`BALL.quick`, by seconds of flight, at most .17, shared with 1B 2B 3B SS, and used on ground balls too): 34 of 100 of those are knocked down (a ground ball he lost time on), 66 get by him.
4. **A ball that isn't caught by 2, or gets by him by 3, carries a penalty for him.** `infieldStop` still names him if he is the first who could have it, and a named man with a penalty can't play it. `firstToBall` then starts at 125 ft. **So it is always a ball through the infield: no other infielder may play it, and no out is possible at first by him.** Only the knocked-down kind leaves him a play.

**So no single thing decides his catch, and the shared numbers that do (2 and 3) send what he misses to the outfield.** MLB: of 60.8 not caught, 24.6 outs and 35.3 hits. A catch lever on margin or quickness would pin 39.2 and turn nearly every other ball into a hit. That conflicts with the brief's table (one number on whatever decides it): **the architect is asked before fitting.**

## The lever table
| Lever | The one measure that pins it | Where it acts (read from the code) |
|---|---|---|
| `BALL.misplay.P.by` = { at, v, h }: his misplay's level, `at x exp(v x ball's speed term + h x how it comes)`, in place of `at`, `ev` and `slow` for him alone; three numbers | hits and errors of 100 he had, launch under -35, -35 to -15, -15 to 0, at under 70 and 70 up mph (six rows) | the one draw in `groundBall` that says if he loses time (x Hands, cap .9). Not the seconds lost (2.1) |
| its "how it comes": candidates the code has at the stop (`path.pts[stop.k]`): the ball's height; its speed there; on a hop or before any bounce; seconds of flight. Against launch bands, same count of numbers | the same six rows; the physical one is taken if its misfit is no worse than launch's | as above |
| `BALL.misplay.P.err` (there today, 0) | his fielding errors of 1,000 low balls (.58) | only a ball he lost time on that would have been an out: hit or error. No time, no out |
| **proposed:** `BALL.misplay.P.air`: the chance that a ball he would catch in the air is knocked down instead; one number, flat | caught in the air of 100 he touched first, launch 0 to 10, 70 up (39.2) | `inPlay`, at the catch, launch under 10 only: goes the knocked-down way of 3 (`lost: true`), so he still has a play |
| held fixed | none | the four's levels, the turn, `catchAt`, `catchSd`, `BALL.quick`, the 40 ft gate, 2.1 s |

**Trade:** `air` and `by` meet on launch 0 to 10 (a level ball that bounces first uses `by`). Both feed errors through `err`, so `err` is fitted last, on the other two.

## Each reading's rule
- Told apart: a difference past two errors. Paper: the same played balls reweighted (`t6`, 631 to 634), one fit, on MLB's mix by the bat alone (697's weights). Never corrected cell by cell from the played arm.
- Physical or launch: least summed squared misfit over error on the six rows, three numbers each.
- Ours "touched first" = he ended with it (caught, or a ground ball he had). A ball that got by him (3) is counted apart and told beside it: MLB's touch may hold some of those.
- A second round only if a pinned row is past two errors, and it refits on `t7`'s own balls.
- Moved: more than the null pair's shift (`t5` against `t5n`) and two errors.

## Told beforehand (mine; what would overturn it)
1. The physical form (height, or before a bounce) sorts the six rows no worse than launch: 2 in 5. *Overturned by a larger misfit.*
2. Six pinned rows all within two errors on paper: 1 in 2.
3. With `air`, 0 to 5 degrees is still caught too often against 5 to 10 (the flat chance can't split them; only the gate can): 3 in 5. *Overturned by both within 8 of 100.*
4. Of level balls not caught, ours gets more outs than MLB's 40 of 100: 3 in 5. *Overturned by 40 or less.*
5. His outs of 1,000 end 2 to 5 above MLB's: 7 in 10.
6. The four's rows don't move past the null pair: 8 in 10.

## The architect's answer (before any season was read)
Both levers as proposed. One round only; if a pinned row is past two errors, say so and stop. Part 3: items 1 and 2 only. Because `slow` goes, one more guard: his balls under 60 mph, hits and errors of 100 (688: MLB 14.5, `t5` 14.1).

## Corrected after rows were seen
Point 4 above is wrong in size. A ball he misses goes to the outfield only if he is still the first who could stop it as a ground ball. He seldom is, so another infielder often plays it: `probe29.sh`, 43 of 100 are outs. "Always" and "nearly every other ball into a hit" don't hold.
