# R2.4 step 4b14 with 4b17: the swing by height (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3. Rewritten after the plan review (`plan-review.md`), before it was sent. The owner's asks: "lets try to apply the cost of an uppercut" (496c), "ratings should model mlb". The rest is Claude's default. Fit and play on the joint point; nothing goes into `js/`.*

**Two questions, one fit, judged apart:**
- **A, the uppercut's cost:** does a hitter with a steeper swing miss more, by as much and in the same places as MLB's?
- **B, high-ball and low-ball hitters:** does one hidden number a hitter give MLB's gap between misses up and down?

They share a step because A needs a number by height and B is a number by height for each hitter.

**Starts from:** 4b13's point (`p2c`; 498, part 12 has the commands). **Read:** 496b, 496c, 496s to 498a, 499, 499a, `plan-review.md`, `gap-scan.md` ("Checkpoints"), `r24arch/uppercut.py`, `swingpath.py`, `highlow.py`.

## MLB's numbers (2024 to 2026; re-derive them first)
| Misses for a degree of attack angle, bat speed held, points | |
|---|---|
| Between hitters / the same hitter a year apart | +0.69 (.05) / +0.75 (.08) |
| Fastballs high, middle, low | +0.81, +0.33, +0.40 |
| Slow pitches high, middle, low | +0.64, +0.53, +1.06 |

**One SD of Swing Path stands for one SD of attack angle, 3.4 degrees (496s):** misses +2.2 to 2.5, strikeouts +2.1 to 2.4, homers +.22 (.015), exit speed about +0.3 mph, runs +.05 (.04) a team-game. **B:** misses up less misses down, 9 to 10 points for one SD of hitters by `highlow.py` (ours 1.9 to 3.5).

## What the review already measured on `p2c`
| One SD of Swing Path | Misses | Homers | Runs | Exit speed |
|---|---|---|---|---|
| `p2c` | +0.1 | +.26 | +.19 | 0.0 |
| `SWING.pathSd` .11 | +2.5 | +.16 | -.15 | -0.2 |
| **The same, contact quality kept out of it** (`path` divided out of `sd50` in `pitch.js`) | +2.5 | +.23 | -.02 | 0.0 |

**So use the third row's lever.** The second spoils the contact a steep swing makes, and MLB's steep swingers hit slightly harder. With one number, low fastballs cost more than high ones, against MLB's order: a second lever, by height or pitch speed, is needed. Give its physical reason in a line.

## Do (branch `claude/r24-04b14-1`, report **500**)
1. **A reach check first** (charter 5.9), loose games: can the levers give A's six places, homers and B's gap together? If not, stop and write to the architect.
2. **Fit A and B together, to places:** the six places at a steep, a middle and a flat hitter (10th, 50th, 90th), and B's gap at the same three. Around the average hitter, so the league's misses stay. Write the expected number at each before play.
3. **Play it on 104 to 106,** paired with `p2c`. Two settings at most, the last one tried there first.
4. **Then once on 473 to 480.** (116 to 123 aren't fresh: `k4` was played on them.) 353 to 400 and 425 to 472 stay unplayed.

## Gates
| | MLB's | Gate | What it trades against |
|---|---|---|---|
| **A** misses, one SD of Swing Path | +2.2 to 2.5 (.2) | +2.1 to +2.9 | homers |
| **A** by place | the table | high fastballs over low and middle ones; low slow pitches the most among slow ones; none off by more than half | |
| **A** homers, one SD | +.22 (.015) | +.17 to +.27 | misses |
| **B** the gap up and down | 9 to 10 | 8 to 11 | the league's misses by height |
| Flies' hits | .254 | .239 on (the named gap; 4b15 and 4b19 move it) | doubles, runs |
| Strikeouts, walks, homers, runs, BABIP, doubles | 498's table | 498's gates | |
| Pitch lines (`rulej.json`) | | at most 8 of 490 out (`p2c` 5), none by more than half its band | |

**Recorded, not gates:** Swing Path's runs, and the worth of Contact, Velocity, Raw Power and Barrel with their parts (homers, strikeouts, the rest) beside MLB's, errors .03 or less. Outside MLB's bracket by more than two errors: name the cause, don't tune (496v). Also the spread of misses between hitters (`k4` 6.63, MLB 5.38, and it will rise: step 11's).

**If a gate of A and one of B can't both hold,** ship the one that does and say so. **If a gate can't be met with these levers,** say what is missing in the engine; don't shrink MLB's number.

**Never:** tie Contact harder to power (495j). Montreal's park isn't used.

**Report also:** all 114 checkpoints before and after, spot the fake (0.715 on `p2c`), and what a hitter who changes Swing Path by one SD gets and loses, in plain words. Say what our 4 degrees of launch an SD (MLB's angle 2.5) means for that trade: step 10 will offer it to the player.
