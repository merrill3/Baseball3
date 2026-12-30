# 7b2f30 (699): plan, written before any season's rows were read (Dec 30, 2026)
Read whole in the copy (`t7`, `/root/w/c29`): `groundBall`; in `inPlay` the catch and its three `lost: true` ways.

## What the code does with a ball he knocks down
1. **The cost is one thing.** `lost` is one exponential draw, mean `P.time` 2.1 s, added to `up` (when he is ready with the ball). It also ends the infield's hurry. Everything after (the throw, the choice of base, the runners' plans) reads `up`.
2. **Whose:** always the man who knocked it down. No other man may pick it up. (`P.time` when he is the pitcher.)
3. **Three ways lead there:** `air` (his only; `t7`'s lever); `BALL.quick`'s knocked-down ball (shared men); a ball lost after a bounce (`by`). They share the draw. `air`'s call can be told apart from the other two by one flag, so **no conflict with the brief.**
4. An out that is lost turns into an error 8.63 times of 100 (`err`, not a lever here). So the new number also makes a few errors, and his level hits have a ceiling: if every ball `air` knocks down were lost, 91 of 100 are hits.

## The lever
| Lever | The one measure that pins it | Where it acts |
|---|---|---|
| `BALL.misplay.P.airLost`: seconds added to that one draw, flat | his hits of 1,000 low balls on launch 0 to 10, by the bat (MLB 1.9) | `groundBall`, only for the ball `air` knocked down. Not `BALL.quick`'s, not a ball lost after a bounce |

**Why seconds and not a share more** (from the form alone, no rows): a longer mean on an exponential draw still leaves many knock-downs costing almost nothing, so the mean would have to be many times 2.1 s to lose 8 of 10 outs. Flat seconds read as a time to go and get the ball.

**Off when left out; no draw more.** `airLost` 0 or absent plays `t7`.

## Each reading's rule
- **Paper:** `t7` replayed on 631 to 634 on the new copy, whose recorder shows each of these balls' clock. Each such ball gets its chance of an out with `airLost` added, by the code's own rule (`logistic(margin / playSd)`), at the base he chose if the margin there still clears .12 s, else at first. Solved for 1.9 by the bat. Checked at 0 against the played rows. Capped at 6 s; at the cap I say so and don't stretch it.
- One round. `t7b` played once; if the pin is past two errors I say so and stop.
- **Told apart:** past two errors. **A guard "moved":** past two errors AND past the null pair's shift (`t5n` less `t5`) on the same row. Both numbers shown. Arms are compared with `t6`.
- Line drives: caught by anyone, launch 0 to 10 and 10 to 25, 70 mph up, of 100 such balls; no bunts, MLB's high park out.
- Hits through the middle: launch 0 to 10, direction within 7 degrees of second base (697's `spr`), by who ends with it.
- Items in order: 1 (without the speed table if room is short), 2 whole, 3.

## Told beforehand (mine; what would overturn it)
1. `airLost` lands between 1.5 and 3 s: 3 in 5.
2. Played level hits by the bat come within two errors of 1.9: 7 in 10.
3. Outs of 100 uncaught land 40 to 55: 3 in 5. *Overturned by over 55: the ones he drops after a bounce or holds clean don't change.*
4. His balls had don't move from `t7` (under .5 of 1,000): 9 in 10. His outs fall by .8 to 1.4: 3 in 5, so most of +4.8 stays.
5. The four's by-the-bat rows, line drives caught by all, and runs don't move past the null pair in either arm: 7 in 10. All hits on low balls fall in both arms against `t6` by 3 to 6 of 1,000 (it is his own hits, meant to): 7 in 10.
6. His started double plays go up in `t7` against `t6` (fewer misplays) and come back a little in `t7b`: 3 in 5.
