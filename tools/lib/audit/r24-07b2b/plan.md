# 7b2b: paper first (Dec 27, 2026). MLB 2024 and 2025 for the fit, 2026 read apart
"Wrong" is `foulcut.py`'s measure: fair and foul slices by launch, summed gaps, points of 100 balls touched. Three readings of MLB's 6.1 fouls with no angle: *as foulcut* (they may be our surplus at the ends), *left out*, *hurting most* (put in the one slice where they hurt the rule most; **MLB's own two years against the third score 13 on that one**).

**1. On MLB's own swings** (`ladder.py`, `out/ladder.txt`: the game's collision at every place off center, 7b2a's direction rule, launch *and* speed of 7,000 swings, then the slices)
| 2026 | As foulcut | Left out | Hurting most | Fair and read fouls, wrong |
|---|---|---|---|---|
| Today's cut (1.43 in), middles and spread free | 12.8 | 10.6 | 19.6 | 10.4 |
| **One cut set free (1.72 in)** | 12.6 | 13.2 | 19.3 | 9.7 |
| A cut for each side (1.73 under, 1.58 over) | 13.0 | 13.7 | 19.8 | 9.7 |
| One cut + spread by type | 12.4 | 12.9 | 19.1 | 9.7 |
| ... + spread by how early | 12.6 | 13.1 | 19.3 | 9.7 |
| ... + fat tails | 12.4 | 12.8 | 19.0 | 9.6 |
| ... + the pitch's speed; the bat's speed | 10.1; 11.3 | 9.3; 11.6 | 18.0; 18.6 | 8.9; 8.4 |
| **... + the line bat and ball close on (steeper: a later cut)** | 11.8 | 12.2 | 19.3 | 8.8 |
| Every curve free | 9.1 | 9.8 | 17.0 | 7.0 |

1. **Most of the old 16 to 24 was the reading, not the cut.** A glanced ball was read as if it had been hit square. Two things mend it: its speed is the collision's own (no further loss), and *the bat is tilted*, so a ball sent up and back leaves at a lower angle (launch = asin(sin(turned launch) x cos(tilt)), with 15 degrees of scatter). That alone puts MLB's soft fouls at 10 to 50 degrees and 70 to 80 mph. Without the tilt's scatter 14.2; with .7 or .4 of the tilt 12.1 to 16.2 (`out/tilt.txt`).
2. **Launch alone misleads.** Fitted on launch only, a gentle cut scores 7.7, but it calls nearly square balls foul: its fouls at 25 to 50 degrees come out at 90 mph and up 43 % of the time, MLB 10 %. *Read a foul rule by speed as well.*
3. **A cut for each side isn't needed**, and the topped one "not settled" in 520l was the reading: 1.58 and 1.73.
4. **The brief's three parts (type, how early, tails) add .1 or nothing.** The spread by type is real in launch less climb, but the collision makes most of it: with the place off center as the unit, every type is 1.31 to 1.35 in wide, four-seamers 1.11.
5. The pitch's and the bat's speed lower the slices but make single swings *less* likely (loss 5.296 and 5.269, 5.245 without): not taken.

**2. 🚩 What is off is ours: our bats meet the ball too much alike** (`g2.py`, `out/place.txt`). The middles agree by type (four-seamers 1.15 and 1.17 in, curves -.43 and -.37), but MLB's spread is 1.38 in, ours 1.26, on every type alike. With MLB's cut and our spread, 57 of 100 touched balls stay fair. So the cut and the spread go together.

**3. Told on the game's own balls** (`g4.py`, `out/ours.txt`; 201 and 202 with the base on)
| | Fair below -25; 50 up | Fouls | Fouls below -25; 50 up | Fair launch wrong | As foulcut, 2026 |
|---|---|---|---|---|---|
| MLB | 4.4; 5.1 | 50.8 | 6.6; 11.7 + 6.1 unplaced | .7 | |
| Base | 3.6; 3.9 | 48.5 | 7.5; 11.3 (new reading) | 4.8 | 16.6 |
| **The rule: spread x 1.14, .13 in more under, one cut at 1.51 in, slope 2.73** | 3.9; 5.2 | 50.8 | 7.8; 12.1 | 2.9 | **11.5** |

- The closing line's part is **left out**: it helps on MLB's swings by .9 and on our balls by nothing (its sign even turns).
- 🚩 *The slope is gentler than MLB's swings ask (2.7, not 4.6).* Sharp slopes score 13.8 on our balls, because fewer of our kept balls go past the lines (21 %, MLB as read 25 %) and more are hit at 40 to 50 degrees. So part of this slope makes up for something else (*not shown what*).
- **Which reading it needs:** it holds as foulcut and left out (under 14); put where they hurt most, no rule can hold (MLB's own 13).
- **Survivors** (`out/who.txt`): hitters under 100 balls touched read a little worse (14.1, regulars 11.4 to 11.6): they keep 46.7 of 100 fair, regulars 48.9, and the rule gives both about 51. They are 3 % of the balls.

**Under 14 % on 2026, so part 2 goes on.**

**4. Told before any season with it** (base c on 389 to 392 in brackets)
| Measure | Told | Passes? |
|---|---|---|
| Fouls a ball touched | 50.8 (48.6) | yes |
| Fair below -25; 50 up | 3.9; 5.2 | just; yes |
| Fouls below -25; 50 up | 7.8; 12.1 | yes; yes |
| Fair launch wrong | 2.9 (4.6) | just |
| Strikeouts; walks | 22.5; 8.3 (21.4; 7.9), from 7b2a's probe | yes |
| Homers | 1.12 (1.21): fair balls at 25 to 50 fall by 8 % | yes |
| Runs | 4.50 (4.71): the probe's -.05, homers -.12, a little from more pop-ups and chops | yes, just |
| Misses a swing | unchanged: the rule starts after the ball is touched | yes |
| Grounders by direction | 4.1 | yes |

# Part 2: the levers, each read alone (seeds 201 and 202: wiring runs, never judged on)
`SWING.hit.broad` (the bell's spread, and its middle under), `SWING.hit.keep` (the cut; two more numbers give topped balls their own), `SWING.hit.graze` (how a glanced ball is read; no play hangs on it). Off by default, `gametest.js 1000 7` still `7aa3cff8`. All start after the ball is touched, so a miss can't move.
| Seed 201 | Fouls | Fair below -25; 50 up | Fouls below -25; 50 up | Fair launch wrong | Fouls' launch and speed wrong | Runs | Homers | Strikeouts | Walks |
|---|---|---|---|---|---|---|---|---|---|
| MLB | 50.8 | 4.2; 5.1 | 6.6; 11.7 | | | 4.45 | 1.144 | 22.3 | 8.2 |
| Base c | 48.6 | 3.7; 3.9 | 9.1; 18.9 | 4.9 | 32.8 | 4.68 | 1.139 | 21.4 | 8.0 |
| + broad | 50.3 | 3.7; 4.1 | 9.4; 20.6 | 4.5 | 33.7 | 4.41 | 1.083 | 22.2 | 8.1 |
| + keep | 48.4 | 3.8; 4.9 | 8.8; 18.1 | 3.3 | 31.7 | 4.57 | 1.100 | 21.3 | 7.9 |
| + graze | 48.5 | 3.8; 3.9 | 7.9; 10.8 | 4.8 | 26.3 | 4.73 | 1.157 | 21.2 | 8.1 |
| all three (d, part 1's sizes) | 49.9 | 4.0; 5.2 | 7.9; 11.2 | 3.2 | 25.6 | 4.27 | 1.080 | 22.0 | 8.2 |

1. **d played .9 fouls under what part 1 told:** my stand-in for `place()` was rough. Told again with `place()`'s own numbers (`g5.py`), d tells 49.9, as played.
2. **With the exact tell, a gentler cut for topped balls does earn its place** (on our balls, not on MLB's swings): fair chops 4.0 and fair launch 2.3 wrong (2026: 2.4), one cut 3.8 and 2.8. **Arm e:** broad [1.138, .137], keep [-.0317, 1.469, 2.675, 1.61, 1.835], graze 15.
3. On 201 and 202 e gives fouls 50.8, chops 4.0, pop-ups 5.2, fair launch 2.4, strikeouts 22.6, walks 8.2, misses within .05 (base 25.60). 🚩 **Runs 4.30 and homers 1.077** (base 4.69 and 1.175): both now too low.

# Part 3: told for arm e, before 104 to 107 were played with it (try 1)
| Measure | Told | Passes? |
|---|---|---|
| Fouls | 50.8 | yes |
| Fair below -25; 50 up | 4.0; 5.2 | yes; yes |
| Fouls below -25; 50 up | 7.7; 11.3 | yes; yes |
| Fair launch wrong | 2.4 | yes |
| Runs | 4.32 | **no, just** |
| Homers | 1.11 (these two seeds run low on homers) | yes, just |
| Strikeouts; walks | 22.6; 8.2 | yes; yes |
| Misses | as the base | yes |
| Grounders by direction | 4.2 | yes |
| `whole.py` | 1.5 | yes |

**Got on 104 to 107:** fouls 51.0; 4.0 and 5.1; 7.8 and 11.3; 2.7 (`whole.py` 2.6); runs 4.37; homers 1.114; 22.6; 8.35; misses 25.36 (base 25.39); grounders 4.2; `whole.py` 1.6. **All pass but one, not told: the exit speed of fair balls, 3.4 % wrong (today 1.7, gate 2.0).** Shown (`evwhy.py`, `out/evwhy-104.txt`): with MLB's speeds at each launch it is .2. The chops and pop-ups that now stay fair leave too softly (64 and 79 mph, MLB 71 and 82); today hides it by throwing them away (with MLB's launch shares today reads 2.7). That is the collision's loss on steep mishits, 7b2c's by the brief. *No second try: no rule for which balls stay in front can mend their speed.*

# Part 4: judged once, 393 to 396 (now / base c / arm e)
Fouls 50.7 / 48.5 / 50.8; fair chops 3.4 / 3.7 / 4.1; fair pop-ups 4.2 / 3.9 / 5.1; fouls below -25 9.3 / 9.0 / 7.8; fouls 50 up 18.8 / 19.2 / 11.2; fair launch wrong 4.9 / 4.8 / 2.6; strikeouts 22.3 / 21.2 / 22.2; walks 8.2 / 7.9 / 8.2; grounders by direction 10.1 / 4.3 / 4.4; `whole.py` 1.7 / 1.7 / 1.6: **pass**. Runs 4.35 / 4.63 / **4.25**, homers 1.075 / 1.162 / **1.053**, exit speed 1.9 / 1.6 / **3.5**, strikeouts' true spread 5.37 / 5.06 / **5.20** (MLB 5.57), cutters' misses .4 under the base: **fail**. All eight seasons: runs 4.39 / 4.68 / 4.31, homers 1.096 / 1.193 / 1.084. Why: `state.md` 535, parts 4 and 5 (`out/value.txt`, `out/evwhy-393.txt`).
