# R2.4 step 4b21, first half: each pitch type at the bat, measured (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3; Claude's default. It measures and plans; nothing is fitted for good and nothing goes into `js/`. It may run beside 4b19's build.*

**The question:** why are our pitch types hit too much alike, and what has to move, in what order?

**Starts from:** `u1` (500, part 9). **Read:** 493 to 495 (why exit speed by type was taken as far as it was, and what stopped it), 498 part 3, 500, 500a, 501, 501a, `rule2-read.md`, the debt list.

## What is off (501; exit speed is less the average)
| | MLB | `p2c` |
|---|---|---|
| Exit speed: four-seamers, sinkers, cutters | +2.3, +0.7, -0.7 | +1.2, -0.1, +0.5 |
| Exit speed: changeups, splitters, sliders | -2.7, -2.1, -1.0 | -0.4, -0.9, -0.4 |
| Best contact's launch: four-seamers, sinkers, changeups | 13.6, 6.9, 11.8 | 16.1, 5.1, 8.5 |
| Four-seamers missed just inside the bottom | 9.8 % | 17.4 % |
| Off-speed / breaking balls missed high | 18.9 / 26.1 % | 37.1 / 33.3 % (`u1`) |
| Misses inside / far low; fouls inside, outside, low, by place | | signed gaps of 3 to 8 points |
| Curves' run value; homers by type; pop-ups by type | | 501's list |
| Barrel's worth (10 points) | +.17 to +.25 | +.12 (`u1`): a point of squared-up balls pays half of MLB's |

## Do (branch `claude/r24-04b21m-1`, report **503**)
1. **Sort every line** into causes, each a thing at the bat: how much of the pitch's speed comes back, how the ball meets the bat's path, being early or late, where the bat's middle is, what squaring up pays. Test each on MLB: hold bat speed, place, count, launch.
2. **Whole shapes by type,** not averages: exit speed and launch at the 10th, 50th and 90th.
3. **A reach check in loose games:** which levers reach which lines, and what they push out elsewhere. Name any two that can't both hold.
4. **Plan the build:** one step or two, their order, at most eight gates each with the three columns of `gap-scan.md`, the levers, and the odds.
Play no season; 353 to 400 and 425 to 488 stay unplayed.
