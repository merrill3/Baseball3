# 7b2c: paper first (Dec 27, 2026). MLB 2024 and 2025 for the fit, 2026 read apart
**1. Whose fast chops are they?** (written before any fit; `fast.py`, `turn.py`, `out/`; fair balls below -25 degrees at 80 mph and up, MLB 2024 to 2026: 2.7 of 100 fair balls, ours 1.6)
| | MLB | Ours (base) |
|---|---|---|
| Bat speed; pitch height; pitch speed | 71; 2.3 ft; 91 | 71; 2.3; 90.5 |
| Attack angle, 10, 50, 90 % (80 to 90 mph) | -9, 4, 14 | -8, 0, 6 |
| **How far the ball was turned from the bat's path** | **-51, -37, -23** | **-36, -29, -21** |
| Below -40 at 80 up: attack below -5; above 5 | 29 %; 31 % | **76 %; 0 %** |
| Met, inches out front (every fair ball 30) | 24 | 24 |
| Sinkers and four-seamers, of 100 (90 mph up) | 66 (sinkers 43) | 72 (sinkers 35) |

1. **It is a small loss at a big miss.** Not a steep bat on a high pitch (their pitches are as high as anyone's), nor mainly a bat going down: MLB's bat is on its usual way, a little late, on a sinker, and the ball is turned by 37 degrees and still keeps its speed.
2. **Ours get there another way,** with a bat going down, because a big turn costs us too much. The best 5 % keep this share of the most a swing can give:

| Turned by | -45 | -35 | -25 | -5 | 25 | 35 | 45 | 55 |
|---|---|---|---|---|---|---|---|---|
| MLB | **.91** | .96 | .98 | 1.01 | .97 | .94 | **.91** | .88 |
| Ours | **.72** | .85 | .94 | 1.01 | .96 | .93 | **.89** | .85 |

3. 🚩 **MLB's top is the same up and down;** ours isn't, and we have a term of our own for it: `hit.edge.over`, a further loss (up to 34 %) on topped balls only (512). It was fitted on the middle of the curve. *MLB's topped balls do lose more in the middle and at the slow end (at -45 the slowest 5 % keep .53, at +45 .60), so what is lost there comes from somewhere else than the miss itself: along the bat, by the brief's hint.*
4. Not the reading: with our attack angle read 3 degrees off at random, -45 gives .75.

**2. The mends, alone and together** (`ladder.py`: every ball our bats touched on 201 and 202 is hit again under the rule, with its own swing and place; fitted on 2024-25. "Out": quantiles of 42 past their gate. "Misfit": all rows, launch, the hard balls and the top together)
| | Below -40, less MLB, at 5 20 40 60 80 95 % | Out | Top at attack 8; a degree | Misfit |
|---|---|---|---|---|
| Base | -2 -8 -10 -13 -16 -14 | 16 | 9.8; 1.47 | |
| `qs` by the whole closing speed | -3 -9 -12 -14 -17 -16 | 24 | 9.3; 1.39 | 138 |
| Grip .35, no cap | -5 -11 -13 -15 -18 -17 | 25 | 9.3; 1.38 | 173 |
| Both | -6 -12 -14 -17 -20 -19 | 34 | 8.8; 1.31 | 294 |
| The speed lost along the bat, refitted | -2 -7 -9 -12 -15 -12 | 9 | 9.7; 1.48 | 49 |
| Climb raised by 2, launch held | -2 -9 -11 -14 -18 -16 | 17 | 12.5; 1.46 | 111 |
| One loss for topped and undercut | +13 +12 +13 +14 +12 +10 | 21 | 7.1; 1.71 | 134 |
| ... that *varies*, the same on both sides | +12 +12 +13 +14 +13 +10 | 19 | 7.0; 1.34 | 122 |
| **Topped balls slip, by an amount that varies** | -2 -2 -1 +1 +1 +1 | 1 | 9.7; 1.51 | 15 |
| **... and `qs` by the whole** | -2 -2 -1 +1 +1 +1 | 1 | 9.6; 1.40 | 12 |
| ... and grip .35 too | -1 -1 0 +2 +1 +1 | 1 | 9.3; 1.31 | 13, *but launch 3.05 wrong (base 2.17)* |

(The eight rows above "Topped balls slip", but for the base's, read MLB's launch in whole degrees as it stands, where ours has decimals. From there on it is spread over its degree. It moves a row by a mph at most.)

1. 🚩 **The brief's 6.9 and 1.71 is the bare collision; the played base reads 9.9 and 1.46** (`top.py`). `edge.over` holds the top up: without it our fair balls read 6.8 and 1.74. So the term that softens chops also hid 521c's fault, and taking it out alone would have shown it. *The gate is read here on played balls.*
2. 🚩 **The brief's two mends go the wrong way on their own.** MLB's best 2 to 5 % keep as much as our bare collision gives, or more: .87 to .91 at 50 degrees off the line, today's .87, both mends' .81 (`share.py`). Once the slip is in, `qs` by the whole lowers the slope and moves no launch: in. Grip moves launch: out. The climb isn't needed: out.
3. 🚩 **Do MLB's swings ask for topped balls' own part? Yes** (`onmlb.py`, none of our balls in it; misfit on 2024-25, and on 2026 unseen; MLB's own years differ by 43): today's topped loss 5,795 and 5,618 · one rule 737 and 841 · the same varying loss on both sides 738 and 847 · **topped balls alone 68 and 91**. Undercut balls want none (.000). With the brief's mends in, the same (75 and 91).
   - *What it may be (not shown):* the body of MLB's topped balls lies lowest when they are met far out front (median .58, .70 otherwise, 50 degrees off the line), so the bat's end is part of it.
4. **MLB's sizes don't fit our rows as they stand** (slip .055 there, .10 on ours; with theirs our chops are 6 to 9 mph fast). By turn the rule keeps what MLB keeps (`out/share-new.txt`), but MLB's chops come off slower bats (67.4 mph, the slowest tenth 59; ours 69.8 and 62). *So part of our slip stands in for slow bats that top the ball, which we lack.* A debt.
5. **The pick:** `whole`, slip .1014 x inches^1.924 (a gamma of shape 2), `off` .59, `lose` .733, `top` 1.032, `over` 0. Fitted on seed 201 alone it reads the same on 202 (`out/pick.txt`).

**3. Homers: a warning before the build** (`hrdir.py`): MLB's *own* fair balls (2024-26) at our rates by speed, launch and direction give 4.62 homers of 100, with speed and launch alone 4.72; MLB hit 4.45. Our field is generous at 20 to 30 degrees and 98 to 107 mph (`hrcheck.py`). `value.py` read -.03 because its bins sit half a degree off. *So the nearer our balls come to MLB's, the more homers go over. I don't tune for it.*

# Told, for every row, before the build (base: 535's eight seasons; the change is the replay's)
| Measure | Told | Passes? |
|---|---|---|
| Exit speed, wrong (three years) | 1.1 to 1.4 | yes |
| Below -40, less MLB | -4 -3 -2 0 0 +1 | yes |
| -40 to -25 | **+6** 0 -1 -1 -2 -3 | **no, just**: the slowest 5 % (51, MLB 45; gate 5) |
| -25 to -10; -10 to 20; 20 to 40; 40 to 50 | within 1 | yes |
| Above 50 | -2 -2 -1 0 0 +1 | yes |
| 98 mph up at 15 to 40, of 100 | 11.6 to 11.9 (MLB 12.0; base 10.8) | yes, just |
| Top at attack 8; a degree, on played balls | 9.9; 1.37 | yes; yes |
| Homers | 1.18 | **on the line** (1.185) |
| Runs | 4.50 | *read* |
| Strikeouts; walks; fouls | 22.3; 8.2; 51.1 | yes |
| Fair launch; grounders by direction, wrong | 2.6; 4.4 | yes |
| Bat speed curve | 2.3 | yes |
| `whole.py` | 1.5 | yes |
| `hitspread.py` | homers 1.30 (MLB 1.17, today 1.23) | **at risk** |
| ... strikeouts 5.20; wOBA 2.5; on contact 4.5 | 535's miss; yes; yes | |
| Misses a swing | as the base | yes |

# Part 2: the levers, each read alone (201; f on both. Wiring runs, never judged on)
`SWING.hit.whole` and `SWING.hit.slip` (with `off`, `edge.lose`, `edge.over`, `top` at their new sizes). Off by default, `gametest.js 1000 7` still `7aa3cff8`. Both start after the ball is touched and sorted into fair and glanced.
| | Speed wrong | Quantiles out | Below -40, less MLB | 98 up at 15 to 40 | Top; a degree | Not fair | Glanced; place, middle and spread | Misses | Fair launch wrong |
|---|---|---|---|---|---|---|---|---|---|
| Base e | 3.6 | 15 | -2 -7 -10 -12 -15 -12 | 10.55 | 9.9; 1.45 | 50.7 | 37.5; .528, 1.287 | 25.35 | 2.6 |
| + whole (a probe: no sizes refitted) | 5.6 | 25 | -2 -8 -11 -14 -17 -14 | 9.52 | 9.4; 1.36 | 51.0 | 37.9; .522, 1.289 | 25.55 | 2.6 |
| + slip (its own fit) | 1.1 | 1 | -3 -2 -1 +1 +2 +2 | 11.54 | 10.0; 1.49 | 51.3 | 37.7; .528, 1.287 | 25.42 | 2.3 |
| **f, both** | 1.3 | 1 | -3 -2 -1 +1 +1 +1 | 11.49 | 9.9; 1.37 | 51.1 | 37.6; .523, 1.288 | 25.39 | 2.4 |

1. The game plays what the paper told, row by row. Runs 4.30 to 4.5, homers 1.077 to 1.18 on 201 and 202.
2. **The one quantile told to miss, misses** (-40 to -25, the slowest 5 %: +6). A plain exponential in place of the shape 2 gives +4 there and -5 below -40: the same miss in another row (`out/shape.txt`). MLB's swings like shape 2 better (91, 121 on 2026), so it stays.
3. The told numbers above stand for try 1 (f as built).

# Part 3: try 1 on 104 to 107 (told in brackets; written before 397 to 400 were played)
Speed 1.0 % wrong (1.1 to 1.4); below -40 -4 -3 -2 0 +1 +1; the slowest 5 % at -40 to -25 +6.1 (+6, the only one of 42 out); 98 up at 15 to 40 11.93, MLB 11.98 (11.6 to 11.9); top 9.9 and 1.38 (9.9; 1.37); fouls 51.4 (51.1); strikeouts 22.65, walks 8.3 (22.3; 8.2); fair launch 2.5 (2.6); grounders 4.0 (4.4); bat speed 1.8; `whole.py` 1.4 (1.5); runs 4.53 (4.50); **homers 1.219 (1.18): fails.** `hitspread`: homers 1.22 (1.30 told at risk; passes), strikeouts 4.89 (5.20): *to be read again on eight seasons.*

**Why homers go over** (`homers.py`, `out/homers-104.txt`; homers of 100 fair balls, MLB 4.45, f 4.74, base 4.35):
| | Launch | Speed at each launch | Direction | The field | |
|---|---|---|---|---|---|
| Base | -.07 | **-.29** | +.16 | +.09 | 4.35: *two faults that cancel* |
| f | -.04 | +.11 | +.10 | +.12 | 4.74 |

With MLB's speeds exactly, f would read 4.63, 1.19 a team-game: still over. **So there is no second try:** a softer collision could buy the row only by being wrong on speed, and 7b2c isn't to tune for homers. What gives them: balls at 20 to 26 degrees carry out too often (+.21 between 18 and 30; 33 up gives .14 back), and too many hard flies go to the lines, not to center.

# Part 4: judged once, 397 to 400 (told in brackets)
Speed 1.4 % wrong (1.1 to 1.4); one quantile of 42 out, the told one (+5.9); 98 up at 15 to 40 11.71 (11.6 to 11.9); top 9.8 and 1.37 (9.9; 1.37); strikeouts 22.8, walks 8.3, fouls 51.4 (22.3; 8.2; 51.1); launch 2.5, grounders 3.9 (2.6; 4.4); bat speed 1.9 (2.3); `whole.py` 1.4 (1.5); runs 4.49 (4.50); **homers 1.204 (1.18): fails.** On all eight seasons: homers' true spread 1.22 (1.30), strikeouts' **5.03 (5.20)**, on contact 4.35 (4.5). The full table, beside the base and today's game, is in `state.md` 536. Files: `out/*-397.txt`, `out/*-all8.txt`, `out/price.txt`, `out/powermix.txt`, `out/worth-power.txt`.
