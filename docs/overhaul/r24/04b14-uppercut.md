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

**Ruled (`state.md` 496s): one SD of Swing Path stands for one SD of attack angle, 3.4 degrees.** For it MLB's hitters show +2.2 to 2.5 points of misses, +2.1 to 2.4 of strikeouts, +.22 homers and +.05 runs (.04) a team-game; the same hitter a year apart +2.8 misses and +.12 to .16 runs (.09). On `p2c` ours is worth about +.21 an SD (Lift +.13, Ground-ball -.30), four times MLB's, because the misses are missing. Check the ruling: our Swing Path moves mean launch about 4.3 degrees an SD, MLB's angle only 2.4. Say if that breaks a gate.

## Do (branch `claude/r24-04b14-1`, report **500**)
1. **Ours today, on `p2c`:** the same table for our Swing Path, by the same code: misses by the six places, fouls, homers, launch, pull, exit speed, runs.
2. **The lever:** the bat's spread by Swing Path (`SWING.pathSd`), around the average swing so the league's misses stay. A flat swing misses less. If one number can't give MLB's places, one more (by height or by pitch speed), with its physical reason in a line.
3. **Fit to places, not to the average:** the six places above, a steep, a middle and a flat hitter (10th, 50th, 90th). Expected numbers written down before play.
4. **Play it on 104 to 106 first,** paired with `p2c`. Two settings at most, the last one tried there before fresh seeds; then 116 to 123.

## Gates
| | |
|---|---|
| Misses for one SD of Swing Path, all pitches | +2.5, from +2.1 to +2.9 |
| By place | the order of MLB's six, high fastballs and low slow pitches the most; none off by more than half |
| Swing Path's homers, one SD | +.19 to +.27. **Its runs are recorded, not a gate** (496t); expected 0 to +.05, MLB +.05 (.04) |
| Every gate of 4b13's point | still in; flies .239 or more and no lower than `p2c` by more than noise |
| The league's strikeouts, walks, homers, runs | inside 498's limits |
| Ten points of Contact, Velocity, Raw Power and Barrel | recorded, not a gate (496t); wrong sign, under half or over twice MLB's: message the architect |

**If the cost makes a steep swing a bad deal** (flies still fall too seldom, 496p), don't shrink MLB's cost to hide it: report the size, what flies would have to do, and stop.

**Never:** tie Contact harder to power (495j). Montreal's park isn't used. Seeds 353 to 400 and 425 to 472 stay unplayed.

**Report also:** all 114 checkpoints before and after, spot the fake (0.715 on `p2c`), balls at 35 to 50 degrees, and what a hitter who changes Swing Path by one SD gets and loses, in plain words (step 10 builds on it).
