# R2.4 step 4b14: the uppercut's cost (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3. The owner's ask: "lets try to apply the cost of an uppercut" (`state.md` 496c), and "ratings should model mlb" (Dec 25). The rest is Claude's default. Measure and fit on the joint point; nothing goes into `js/`.*

**The question:** does a hitter with a steeper swing miss more, by as much and in the same places as MLB's, and is Swing Path still worth what MLB's is?

**Starts from:** 4b13's point (`p2c`, report 498), its copy and hooks. **Read:** 496b, 496c, 498, `r24arch/uppercut.py`, R2.2e's notes on `SWING.pathSd` and `pathPull` in `tune.js`, `gap-scan.md` ("Checkpoints").

## MLB's numbers (2024 to 2026; re-derive them yourself first)
| Misses, points for each degree of attack angle, bat speed held | |
|---|---|
| Between hitters / the same hitter a year apart | +0.69 (.05) / +0.75 (.08) |
| Fastballs high, middle, low | +0.81, +0.33, +0.40 |
| Slow pitches high, middle, low | +0.64, +0.53, +1.06 |
| Homers a game / runs a game | +0.062 (.004) / +0.014 (.011) |

One SD of attack angle is 3.35 degrees. **The first problem:** our Swing Path isn't attack angle (r 0.53 between MLB's attack angle and mean launch). Settle in words and numbers what one SD of ours stands for, before anything is fitted: which MLB trait, how many degrees, and so how many points of misses.

## Do (branch `claude/r24-04b14-1`, report **500**)
1. **Ours today, on `p2c`:** the same table for our Swing Path, by the same code: misses by the six places, fouls, homers, launch, pull, exit speed, runs.
2. **The lever:** the bat's spread by Swing Path (`SWING.pathSd`), around the average swing so the league's misses stay. A flat swing misses less. If one number can't give MLB's places, one more (by height or by pitch speed), with its physical reason in a line.
3. **Fit to places, not to the average:** the six places above, a steep, a middle and a flat hitter (10th, 50th, 90th). Expected numbers written down before play.
4. **Play it on 104 to 106 first,** paired with `p2c`. Two settings at most, the last one tried there before fresh seeds; then 116 to 123.

## Gates
| | |
|---|---|
| Misses for one SD of Swing Path, all pitches | MLB's for what that SD stands for, within its error of two |
| By place | the order of MLB's six, high fastballs and low slow pitches the most; none off by more than half |
| Swing Path's worth in runs, one SD | MLB's, within its error of two; never below zero by more than its error |
| Every gate of 4b13's point | still in; flies .239 or more and no lower than `p2c` by more than noise |
| The league's strikeouts, walks, homers, runs | inside 498's limits |
| Contact's worth | not above `p2c`'s by more than noise |

**If the cost makes a steep swing a bad deal** (flies still fall too seldom, 496p), don't shrink MLB's cost to hide it: report the size, what flies would have to do, and stop.

**Never:** tie Contact harder to power (495j). Montreal's park isn't used. Seeds 353 to 400 and 425 to 472 stay unplayed.

**Report also:** all 114 checkpoints before and after, spot the fake (0.715 on `p2c`), balls at 35 to 50 degrees, and what a hitter who changes Swing Path by one SD gets and loses, in plain words (step 10 builds on it).
