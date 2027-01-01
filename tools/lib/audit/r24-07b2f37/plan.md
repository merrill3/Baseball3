# 7b2f37 (706): plan, written before any season row or MLB row of this step is read
**Count:** first only taken, under two outs, launch under 10, no bunts, no fouls, high parks out; balls caught in the air out of both sides (704's flag). MLB 2024 to 2026, ours 631 to 634. An error is the larger of the binomial one and the years' (seasons') spread. "Past two errors" joins both sides' errors. A ball is the man's who had it. Place: ours put on MLB's 15 ft squares, as 705 (same scatter, same seed).

## Part 0: each reading's rule
**Double plays of 100 chances:** two outs on the play, first only taken, of ALL balls he had in the band (gone or not, out or not). By man (second, short), under 75 and 75 mph up; under 30 ft of second (pins) and 30 to 45 ft (beside, not fitted). Sorted by the ball's place and speed, not by what he did. Counts, years, errors.

## Part 1: the levers, where each acts (read whole: `groundBall`, `cover`, `safeBy`, `throwTime`)
| Lever | The one measure that pins it | Where it acts |
|---|---|---|
| `near.two` (the rule, no number): when the out at second passes his bar carried AND fed, he takes the way whose relay he believes reaches first sooner; each turn without its luck; a tie goes to the sooner at second | nothing | second and short, ball exactly inside 22 ft, a force at second, under two outs: carry or feed only |
| `two.own`: seconds from touching the bag himself to letting the relay go, one number or one a man; in place of .594 + .0047 a foot turned back. The luck (.3035 s) and the floor (.2 s) stay as they are | double plays of 100 chances on balls inside 30 ft, by man (and the two speeds: four rows) | his relay after his own carry to second; and, through the rule, his choice |

**The table agrees with the code, so no message. Two things follow from the code, before any row:**
1. **The rule cannot change who is "gone".** He goes if the sooner way passes the bar; with the rule he goes if either passes: the same balls. So 705's four "gone" rows can move only by luck (other games are played). They are a check of the part, not a test of the idea. What can fall is the out at second (a later arrival, or a fed ball's 4.5 of 100 that fail).
2. **A shorter carrier's turn can only move balls toward "himself", for either man.** On today's turn the two ways' turns are near equal, so the rule alone should move little. Second needs fewer carries and short more: one shorter turn can't give both.

The carrier's relay also holds: his own arm, his own `release`, the cover man at first (second baseman may be that man only when he isn't the thrower). None is touched.

## Forms and the choice
Each ball inside 22 ft of `t11` and its null twin `t11n` (one more draw a ground ball), eight seasons, is replayed both ways with its expected chance: race at second (.07 s), the feed's failure and wild throw, the relay (the turn's luck at 200 points, the cover man, the relay gone astray). Balls of the band outside 22 ft stay as played. Proof first: the replay with the levers off beside the same balls as played.
- Range -.2 to 1.2 s by .01. Below about .2 the floor does the work; if the best number sits there or at an end, I say so.
- **One number or two:** the sum of squared misses, in errors, over the four rows. Two numbers only if they lower it by more than 4 (two errors' worth for one more number); otherwise one for both.
- Not looked at in the choice, printed after it: the share he takes himself; the turned rows sorted by what he did.
- `t12` = `t11` + the rule + the number(s), played once on 631 to 634. A second round only if a pinned row is past two errors on pooled balls (`t11`, `t11n`, `t12` all replayed at `t12`'s numbers).

## Told beforehand (mine)
1. The rule alone (no number) moves the share himself by under 5 of 100 gone for both men: 3 in 5.
2. One number serves (the misfit rule above): 3 in 5.
3. The number is between .2 and .45 s: 3 in 5.
4. All four pinned rows within two errors after one round: 3 in 5.
5. Second's share himself goes UP, away from MLB's 31, and short's up, toward 48 (so the architect's second line fails by second): 7 in 10.
6. Out at second of 100 gone under 30 ft moves by less than 1.5: 3 in 5.
7. Short's double plays in all rise by 1 to 3 of 100, second's by less than short's: 1 in 2.
8. Runs move by less than .03 a team a game: 7 in 10.
