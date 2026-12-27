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

1. **Most of the old 16 to 24 was the reading, not the cut.** A glanced ball was read as if it had been hit square. Two things mend it: its speed is the collision's own (no further loss), and *the bat is tilted*, so a ball sent up and back leaves at a lower angle (launch = asin(sin(turned launch) x cos(tilt)), with 15 degrees of scatter). That alone puts MLB's soft fouls at 10 to 50 degrees and 70 to 80 mph. Without the tilt's scatter 14.3; with .7 or .4 of the tilt 12.1 to 16.2 (`out/tilt.txt`).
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
- **Survivors** (`out/who.txt`): the rule reads hitters under 100 balls touched about as well as regulars.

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
