# R2.4 step 4b22: what a steep swing does to the ball (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3; Claude's default, serving the owner's choice "Lift slightly better, sized to MLB" (Dec 11). Fit on the joint point; nothing goes into `js/`.*

**The question:** does a steeper swing send the ball where MLB's does, as hard as MLB's does, so that the steepest hitters are again a little better than the flattest?

**Starts from:** 4b19's point `v2` (`tools/lib/audit/r24-04b19/arms/v2.json`; 502, part 8 has the commands). **Read:** 500, 500a, 502, 502a, 503 part 1 (Barrel), the debt list in `map.md`, `r24arch/uppershape.py` and `steep.py`.

## What is known (`uppershape.py`, one SD of a hitter's swing angle, bat speed held; MLB 2024-26, 1,009 hitter seasons; ours `u1`, 104 to 106)
| | MLB (error) | Ours |
|---|---|---|
| **Launch, best-met fifth of the hitter's balls** | **+3.5** (.1) | +3.7 |
| next fifths | +3.3, +2.7, +1.8 | +3.9, +4.0, +4.3 |
| **Launch, worst-met fifth** | **+0.7** (.3) | **+4.7** |
| Launch, all balls: mean; 10th, 90th in 100 | +2.5; +2.9, +2.2 | +4.1; +4.4, +4.0 |
| Grounders under 0; pop-ups at 50 on (points) | -3.3; +1.2 | -5.1; +2.5 |
| Exit speed at 20 to 40 degrees; under 0; at 50 on | +.95; -1.3; +1.6 | +.68; -1.1; +.8 |
| 95+ mph, balls at 8 to 40 degrees (points) | +2.7 | +1.1 |
| Homers a 100 balls in play | +1.05 (.07) | +.92 (.04) |

**The cause, as the architect reads it** (*measured* for the pattern, *hypothesis* for the why): a ball met square leaves along the bat's path, degree for degree (one SD of angle is 3.4 degrees). A ball met badly leaves by where on the bat it was struck, and the path hardly matters. **Ours tilts every ball the same, and the bad ones most.** So our steep hitters turn mishits into pop-ups, and their flies aren't the well-met ones.

🚩 **This changes the plan in 500a.** That one said: cut `SWING.pathLA` to 2.5 for every ball. It would have put the average right and the best-met balls wrong.

## Do (branch `claude/r24-04b22-1`, report **504**)
1. **Test the cause on MLB before building on it:** the same table by place and pitch type, and by hitter a year apart. Is harder contact in the air all from *which* balls go there, or is some left over? Say what share.
2. **The lever:** the path's tilt fades with how badly the ball is met (off-centre share; one number, off = `v2` to the byte). Refit `pathLA` for the best-met balls. Then see what comes out by itself: pop-ups, grounders, exit speed by launch. Add another lever only for what is left, with its cause.
3. **How far apart hitters are in launch** will shrink. Compare the spread between hitters' own mean launch with MLB's, chance taken out. Only if ours is short: a hidden trait of the hitter for the rest, never a bigger tilt.
4. **Expected numbers first,** then 104 to 106 (two settings at most), then once on **489 to 496.** 353 to 400 and 425 to 472 stay unplayed. Add seeds to the spent list only after they are played.

## Gates
| | MLB's | Gate | What it trades against | Later step |
|---|---|---|---|---|
| Launch per SD, by how well the ball is met (five fifths) | +0.7, 1.8, 2.7, 3.3, 3.5 | each within .6 | pop-ups, homers | |
| Grounders and pop-ups per SD | -3.3; +1.2 | within .7; .4 | doubles, hits | |
| Exit speed per SD at 20 to 40 degrees; 95+ in the air | +.95; +2.7 | +.75 to +1.15; +1.9 to +3.5 | homers | |
| Runs per SD (paired games, error .02 or less) | +.05 (.04) | 0 to +.10 | misses, homers | R2.5 |
| Misses and homers per SD | +2.2 to 2.5; +.22 | 2.1 to 2.9; .17 to .27 | runs | |
| Spread between hitters' mean launch, chance out | step 3 | within 15 % | spot the fake | |
| 4b19's gates and the league's (502, part 1) | | still hold; **doubles recorded, stop at 1.65** | | doubles: 4b15 |
| Pitch lines (`rulej.json`) | | at most 8 of 490 out | | 4b21 |

**Doubles** missed their ceiling (1.621 against 1.618) and the ceiling stays. Don't tune them here; say what this step adds.

**Recorded, not gates:** the fifths of `steep.py`, all of them (steepest less flattest, wOBA: MLB +17, `v2` -5); worths with their parts; soft grounders' share (502's new break); soft flies' hits.

**Report also:** all 114 checkpoints before and after on the older ruler, and spot the fake. If a gate can only be met without a cause, or two can't both hold, stop and write to the architect.

## Ruled after the first check (502b; these win over the text above)
1. **The tilt fades with the share of exit speed lost,** not with how far off centre the ball is met. It goes below zero only if MLB's worst-met tenth does; else it stops at zero. The result is also held to launch at the 10th, 50th and 90th in 100, which the lever isn't built on.
2. **No extra exit speed for steep swings.** 95+ mph in the air is recorded (about +1.3 expected); the rest comes with pulled flies, in 4b15, whose gate it is (+1.9 to +3.5). Exit speed at 20 to 40 degrees stays a gate here.
3. **A hidden launch trait,** from the player's id, growing with the exit speed lost; checked in the worst and best fifths.

## After the second stop (502c; the owner's yes, Dec 25; these win over all above)
1. **Launch gate:** the 10th, 25th, 50th, 75th and 90th in 100 a SD, each within .6 of MLB's (2.8, 2.6, 2.5, 2.5, 2.1), and the four better-met fifths. The worst-met fifth is recorded (stop at +2.0), 4b15's with the foul line.
2. **Exit speed at 20 to 40 degrees** is read with the side of the field held: +.64 within .20. The raw number is 4b15's.
3. **Rehearse every gate on stored seasons before building.** If the second setting fails on 104 to 106: stop, no patch.
