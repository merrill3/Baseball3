# 7b2e, hard contact and the bat's direction: the plan, with what I expect written before each measurement

# Part 1. The fork (written before anything was measured, Dec 27, 2026)
*Hard contact here: 98 mph up at 18 to 36 degrees, fair. "The bat's direction" is Savant's attack direction where the ball is met, plus toward the pull side. MLB 2024 and 2025 to fit, 2026 to read. Ours: the base arm g, seasons 104 to 107.*

**The question:** on hard flies the bat's direction (as the direction rule reads it) spreads 19.2 degrees in our game, 17.5 in MLB. Which of these is it?

| | What must be true in MLB and not in ours | How it is read |
|---|---|---|
| **A, the bat** | at the ends of the direction (met deep and late, or far out front) bats are slower, and ours lose less | bat speed's percentiles 5 20 50 80 95 in bands of direction and of depth, right- and left-handed apart, across and within hitters |
| **B, the meeting** | same bat speeds, but at the ends less of the best speed is kept | exit speed over the most the swing could give, same bands, at the same angle between ball and bat |
| **C, the place** | both agree; more of our touched balls start out at the ends | the direction's own spread on *all* touched and all fair balls, then what pitch place, type and timing give it |

**How the shares are taken.** The chance that a touched ball becomes a hard flie, by direction, is split in three: how many touched balls have that direction (C), how fast the bat is there (A), and what the meeting keeps and where it launches (B). MLB's own put in for ours one at a time, in both orders, and the spread of the direction on hard flies read again.

**One trap I name first:** our "direction" isn't measured, it is worked out from how far out front the ball is met and how far inside it is, with no noise of its own; MLB's is measured, with noise. If MLB's real bats spread *less* than its readings, our gap is larger than 1.7. And the rule reads 2.037 degrees an inch: if our depth spreads wider than MLB's, so does our direction, whatever the bats do. That is C, but in our depth map and not in the pitches' places.

**What I expect** (guesses)
1. A is real in MLB (late bats 3 to 5 mph slower at the opposite end), and ours has most of it already (`slow.late`, fitted in 4b19 on MLB's swings by timing). A's share .4 of the 1.7.
2. B is the largest, .8: our along-the-bat loss (`along.hand`) is fitted on all contact, and nothing ties it to the direction on *hard* balls.
3. C's share .5, from our depth's own spread on slow pitches.
4. Within the same hitter the curves are steeper than across, because hitters who meet the ball deep and still hit it hard are strong ones.
5. "Met under" is too strong on hard balls, but less than 537 read once the bats are right.

**Which hidden faults this could uncover:** fewer hard balls at the ends mean fewer hard balls in all, so homers and runs fall unless the middle gains them; exit speed's curve (1.4 wrong) was fitted with the ends too hard, so its middle may be too soft. Pulled homers (54, MLB 58) are short already and lose if the far-out-front end is cut as well.

## Part 1. What was measured (Dec 27, 2026)
*Hard flies here: 98 mph up at 20 to 40 degrees, fair, unless a row says 18 to 36. "Told" means worked out on paper on recorded balls, not played.*

**1.1 The 19.2 is a fault of 7b2c's recorder, not of our bats** (`check1.py`). It wrote the bat's direction with the old rule's slopes (`SWING.dir`: 2.302 degrees an inch, 3.1 a foot, +.2), while the rule in play reads its own (`SWING.steer`: 2.037, 2.744, -.023). As played, the middle's spread is 17.6 degrees; MLB 17.5 to 17.8 (2026 17.3 to 17.5). So the gate "18.3 or less" is met by the base, and 537's split (1.2 rule, 1.7 bats, .8 turn) has to be done again.

**1.2 The gap again** (past 30 the other way, of 100): MLB 4.8 (2026 4.2 to 4.3), base 8.4.
| Part | Size | From |
|---|---|---|
| The rule: a ball that leaves far from where the bat points should have lost speed | **1.4** | 1.4 below |
| The rule: the bat's tilt | .3 to .4 | 1.5 |
| The flight turns hard balls more than the rule takes out | **.6** | 1.6 |
| Fork A, the bat: ours lose less speed at the late end | .6 | `swap2.py` |
| Fork B by the bat's direction | -.1 to +.4 | `swap2.py` |
| Fork C, places and types | .1 | `swap2.py` |
| Left over | about .4 | |

**1.3 The fork.** *A is real and small:* within the same hitter MLB's bats lose 2.9 1.2 .1 mph in the three late bands and gain .8 1.2 1.2 in the three early ones; ours (across hitters) lose 2.7 .7, gain .1 .6 .8 .6. *B as I wrote it (by the bat's direction) is small. B in another form is the largest part:* it isn't which way the bat points, it is how far from there the ball leaves.

**1.4 The main cause** (`oblique.py`): a ball that leaves far from the bat's own line was met obliquely, and in MLB it has lost speed. Speed kept, % of the most the swing could give, at percentiles 5 20 50 80 95, balls that leave 30 to 40 degrees to the other side of the bat's direction, by the angle between ball and bat:
| Angle | MLB 24-25 | MLB 26 | Ours |
|---|---|---|---|
| 8 to 16 | 61 64 66 69 94 | too few | 66 76 91 97 99 |
| 16 to 24 | 63 70 85 91 95 | 61 67 84 89 94 | 67 77 90 95 97 |
| 24 to 32 | 66 77 85 90 93 | 66 77 84 89 93 | 66 79 89 93 95 |
| 32 to 45 | 66 75 83 87 91 | 64 74 82 86 90 | 65 77 86 90 93 |

Our rule draws the direction without asking how hard the ball was hit, so our hardest balls get there as easily as soft ones. Said the other way round, the map from the bat to the field opens with exit speed on the opposite side only: slopes x e^(.1 to .3) for each 10 mph, none on the pull side (`rule.py`, `mapev`).
- Told on MLB's own balls: 5.0 (old rule 6.3, seen 4.8); 2026, not fitted: 4.5 (5.7, 4.2). By speed 92 98 104: 16.3 7.2 1.4 (seen 15.5 6.8 1.4).
- Within hitters, by hand and for few balls (`who.py`): regulars 0, under 100 balls +.1 (error 1.1), right -.1, left -.2, a hitter's harder balls -.2, softer -.2.
- *Tested in its place:* bat speed, pitch speed and hang time do nothing (6.0 to 6.1); share kept 5.2, angle off center 5.1, launch 5.4. *So it goes with how squarely the ball is met.* **Not shown:** why only on the opposite side. *That is a fact about MLB's balls, not a law I can derive.*

**1.5 The tilt: real, and not built.** It explains more of where MLB's balls go than anything else (gain 6,557, 2026 3,167; speed 445). But told on hard flies it is only .3 to .4, and with it the rule sends more balls foul: ours 75.2 to 73.9 fair of 100 with a direction (fouls about 51.3 to 52.1 %, gate 51.5), and it puts MLB's own fouls by height further out (low pitches 48.5 fair told, 52.3 seen; high 46.6, 38.7). Which balls stay fair isn't this step's. (`fair.py`)

**1.6 The turn by speed** (`turnev.js`, `turnfit.py`): the rule takes out the flight's side turn from a table by launch, sized near 93 mph. In our own flight the turn grows as speed to the power 1.1 to 1.4 above 12 degrees. No size to choose: it is our flight read again.

**1.7 "Met under"** (`cause.py`, `terms.py`): on MLB's flies it does count less when the ball is hit hard (1.01 .99 .92 .83 .81 at 80 to 104 mph), as 537 read. Once 1.4 is in, hard flies by that angle are right within .2 but for the largest angles (-1.6). So it needs no change of its own.

**1.8 The stop line.** 🚩 *Close, and I say so.* Of the 2.9 it names (bats and rule), 1.4 by itself gives 1.3 to 1.4, just under half; with the tilt, 1.5 to 1.7; with fork A's share, 2.2 or more. Causes shown on MLB's swings pass half, one alone doesn't quite. I go on, with 1.4 and 1.6 (2.0 of the 3.6 in all), and leave the tilt and fork A as named remainders.

## Part 2. The build, and told numbers written before it
Two optional keys in `SWING.steer`, absent by default: `open` (ten numbers: how each stretch of the air map widens per 10 mph over 90) and `turn.pow` (the turn's power of speed, by launch). `steer`'s own numbers are refitted with `open` on MLB 2024-25. No new random numbers.

Told on the base's balls of 104 to 107 (`tell.py`; it tells the base 8.41, played 8.39):
| Row | MLB | Base | Told | Gate |
|---|---|---|---|---|
| Past 30 the other way | 4.8 | 8.4 | **6.4** (`open` alone 7.7, `turn` alone 7.8) | 6.3: **at the edge, likely a miss by .1** |
| Twelve steps | 1.7 3.2 5.5 7.3 9.1 10.2 11.2 10.6 10.8 11.1 10.5 8.9 | 3.7 4.4 6.2 7.5 8.6 9.8 9.3 9.5 10.1 10.5 10.6 9.9 | 2.1 3.9 6.1 8.0 9.4 10.6 9.4 9.9 10.2 10.5 10.5 9.3 | within 1.5: **the seventh misses** (-1.8; base -1.9) |
| Bat's direction, spread | 17.5 | 17.6 | 17.6 (not touched) | pass |
| Bat and exit speed by the bat's direction | | | not touched | as the base |
| Opposite third, homers of 100 | 36 | 48 | **41** | 41: at the edge |
| Pulled homers, right; left | 58; 61 | 53.8; 57.3 | 54.5 to 55; 57.5 to 58 | pass |
| Exit speed in the wrong place; by launch | | | as the base (fair balls a little otherwise chosen) | pass |
| Grounders by direction; fair launch | | 3.9; 2.5 | 3.9; 2.5 (± .3) | pass |
| All three | | 7.3 to 7.9 | 7.2 to 7.8 | pass |
| Homers | 1.144 | 1.159 | **1.19 to 1.21** | **expected to fail**: hard pulled balls the turn carried foul stay fair |
| Runs | 4.45 | 4.40 | 4.43 to 4.48 | read |
| Strikeouts, walks, fouls | | 22.7; 8.2; 51.3 | the same (fouls ± .1) | pass |
| `whole.py`; `hitspread.py` | | 1.5 | 1.4 to 1.5; the same | pass |
| Soft balls (86 to 98) past 30 | 16.5 | 16.8 | 17.7: **1 too many** | read |

**Faults this may uncover:** too many homers (537's rows at 20 to 30 degrees, and the center side of the pull field) were partly hidden by hard pulled flies turning foul. **May hide:** nothing I know of.

## Part 3. What was got (arm h; 104 to 107, then judged once on 429 to 432; `state.md` 538)
- The aim as told (6.4, 6.3). Fouls, exit speed's curve and the bat's spread told wrong: I told where balls go and not which stay fair.
- Told for a second try, not played: the map opened only above 80, 85, 90 or 95 mph (`rule.py`, `BY=hNN`; `out/tell3*.txt`, `tell4*.txt`): past 30 degrees 6.6 to 7.2, a worse fit on MLB's balls. Only the ten `open` numbers fitted (`o1`): 6.2, but fouls rise more.
- `hardfair.py`, `out/hardlaunch.txt`: where the hard balls are too many (30 to 50 degrees). `out/middle-final.txt`: the bat's spread on 537's measure, 18.8.
