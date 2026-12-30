# 7b2f16 (679): told before any row was read (Dec 30, 2026)
Brief: `docs/overhaul/r24/07b2f16-adapt-refit.md`. A part on 7b2f15's scratch copy; nothing in `js/` or `tools/tests`; seasons 631 to 634, spent. Seeds 687 to 690 are not played. One round, `t1c`. *Seen before this was written: the brief, 677 and 677a, 7b2f15's printed paper fits at `adapt` .7, .35 and 0 (misfit 145, 132, 123), and the code. So the direction of line 1 is not blind.*

## The levers that move
`BALL.misplay` `at`, `ev`, `time`, `err`, and `BALL.adapt` (0 to .7). Nothing else. The rule "no hurry after a misplay" stays.

## 🚩 Found in the code before any row
**The pivot man doesn't use `BALL.adapt` on this copy (nor in today's `js/`).** `hurry` is taken off the infielder's own throw to first only (`ball.js`, `ballAt(1)`); the relay's `turn` (`BALL.two`) is the same for every batter, by its own comment. The brief, and DESIGN.md's line ("the pivot man hurries too"), describe an older engine. So `adapt` can't move double plays by speed, but through who is left for the throw to first; read 2 tests the turn's own rule instead.

## The fit
- 7b2f15's paper (`fit15.py`: a drawn time laid on every ball of `shut`), with `adapt` a fifth free number, on the same 64 cells (hits and errors by the batter's time, four infielders, hard and soft, no chops), all five at once; `err` on errors in all.
- **Corrected by what was played:** for each cell, played less paper in `t1a` (`adapt` .7) and `t1b` (0), a straight line between the two by `adapt`; their own draw's error goes into the weights. The uncorrected fit is printed beside it.
- **`adapt`'s error** from the misfit's rise, scaled by the misfit over its degrees of freedom, the other numbers refitted at each value. Values under 0 are looked at on paper only, to see if the bound hides a pull; they are never played.
- **Beside it, not the fit:** `adapt` asked by hard and by soft balls apart, and by each man.
- **If it lands on 0,** `t1c` is `t1b`'s form with corrected numbers. A second round is allowed there by the brief; it can't help, since past 0 there is no lever. It isn't played.

## The three reads
- **1.** Infield hits of 100 balls in play (bunts and home runs out, high parks out) by the batter's sprint speed, a line through the balls, players of 250 balls or more over the season not required; said beside it: the line over player-seasons of 200 balls or more (nearest to Session 20's .34, which was FanGraphs' 250 PA and up). MLB two ways: first touched by an infielder, and ended with one. Ours: the same two, first touch in reading (c).
- **2.** Low balls (launch under 10) first touched by an infielder, man on first, under two out: double plays on the ground of 100, by the eight bins, and a line. Ours the same balls, relay or carried.
- **3.** Hits of 100 low balls, all, eight bins and a line.
- Errors: the larger of the count's and the years' (seasons').

## Told by me
1. `adapt` lands on 0, or under .1: 8 in 10. Its error (one) .1 to .25: 6 in 10. The paper's best without the bound is under 0: 6 in 10.
2. Hard and soft ask for the same within two errors: 7 in 10.
3. `t1c` within 1.0 of 100 of `t1b` in every bin of the hard curve: 8 in 10. The four's fall on hard balls (hits and errors) 4.0 to 5.5 a second: 7 in 10.
4. Read 1, MLB on 2024 to 2026: .28 to .42 a ft/s, first touch: 7 in 10. Today under .15; `t1b` within .08 of MLB's: 1 in 2.
5. Read 2: MLB's double plays rise 8 to 16 of 100 for each second slower: 6 in 10. Ours are within two errors or steeper, in every arm alike (the three within two errors of each other), since the turn has no hurry in it: 6 in 10. *The architect says flatter.*
6. Read 3: MLB's fall 4 to 8 of 100 a second; ours short by 1 to 3 in `t1c`, as fast runners' through balls don't differ by speed: 1 in 2.
7. Errors by the runner's time: `t1c` flat or the wrong way, past two errors of MLB's -.7: 6 in 10.
8. Soft chops at third past two errors: 9 in 10.
9. Who ended with it: outs and hits within 5 of MLB: 6 in 10; through over 5: 6 in 10.
10. Runs within .05 of `t1b`'s 4.33: 8 in 10.

## Added after the reads of today, `t1a` and `t1b` and the paper fit, before `t1c` was played
- **The correction as I planned it was wrong and isn't used.** Cell by cell, played less paper is luck (misfit 58 and 43 over 64), and a line between two lucky ends has least luck in its middle, so it pulls `adapt` to the middle: it said +.23. With that luck taken off it says -.05. A smooth correction (a level by man and hardness, a tilt by seconds: 12.3 and 6.9 over 10, luck too) says +.02. The paper alone says -.05 (.22). All three: 0, the bound.
- **`t1c` is the paper's fit: at .1098, ev .327, time 1.329, err .311, `adapt` 0.** That is `t1b` to the third digit: the same form, a new draw of luck on the same seasons. It is played because the brief orders the round; where the two differ, that is the size of luck.
- **No second round, though a lever is on its bound:** past 0 the infield would hurry less for a fast runner than for a slow one, the paper's gain there is 1.5 of 123, and there is no lever left.
- **Told:** `t1c` within two errors of `t1b` in every row of part 3: 8 in 10. Its who-ended hits within 3 of `t1b`'s -4.9: 8 in 10.
