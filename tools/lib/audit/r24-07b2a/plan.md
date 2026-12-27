# 7b2a: paper first (Dec 27, 2026). MLB 2024 and 2025 for the fit, 2026 read apart
**Part 1: the rule, taken apart** (`fit7.py`, `law7.py`, `free7.py`, `map7.py`: MLB's 759,000 balls touched, fair and foul fitted together: a ball sent past a line is a foul, so nothing can hide there)
| Balls in the wrong place on 2026, % | Grounders | Liners | Flies | Left less right (MLB +4.1) |
|---|---|---|---|---|
| MLB 2025 against 2026 | .9 | 1.7 | 1.4 | |
| Today's rule on MLB's swings | 10.7 | 10.6 | 9.6 | -.1 |
| ... its own sizes set free | 13.3 | 7.4 | 3.3 | 0 |
| ... topped and undercut balls apart | 12.2 | 5.9 | 3.8 | 0 |
| ... a bend in how it follows the bat | 11.7 | 4.6 | 3.3 | 0 |
| ... spread, stray balls, side, crossing angle, height: all of them | 9.8 | 4.1 | 5.2 | +1.6 |
| **A curved map after the bat's bell, one for the ground and one for the air** | **3.1** | **3.4** | **1.7** | 0 |
| **The whole rule** (that, and stray balls, soft balls, side) | **2.2** | **2.6** | **2.9** | **+2.1** |
| ... without the map | 11.1 | 5.4 | 4.6 | |
| ... one map for ground and air | 5.8 | 5.4 | 5.0 | |
| ... without the side | 3.8 | 2.7 | 2.9 | +.1 |
| ... without stray balls | 2.0 | 3.0 | 3.4 | |
| ... with the crossing angle | 2.2 | 2.6 | 2.9 | +2.0 |

1. **The ball does not stop following the bat.** Fair balls alone say so (520h), because the ones that go on are fouls: with little turn, MLB keeps 97 % of its touched balls fair at 0 degrees of the bat, 77 % at 10 to 15, 30 % at 20 to 25 (`out/fairfoul.txt`). It follows at 1.8 degrees a degree in the middle; ours at 1.3.
2. **The missing part is a map, not a bend.** At any one bat direction MLB's balls gather near 25 to 30 degrees on *both* sides and thin out over the middle; their bell leans left when the bat points right of it, and the other way. Bat noise goes *through* the curve. We add ours after it, so our peak is washed out. It isn't only how grounders are marked: balls at 8 to 16 degrees do it too (`out/ground.txt`), less.
3. **Our scatter for one bat direction is too wide** (square balls: 14 degrees, MLB 11), and most of it is `along.turn` (15 degrees an SD of the place along the bat). In MLB that place says 1 to 1.6 degrees once the bat is known (`out/carry.txt`).
4. **Topped balls turn less** (.6 degrees for each degree of turn) than undercut ones (.9); ours .65 for both.
5. **Side:** 4.5 ± .1 degrees with bat and turn held, at every bat direction, outs and hits alike, home and away; liners 1.7, flies 1.1. *It acts after the map, like a turn on the ground.* The crossing angle explains 1.0 of it (4.8 to 3.8). **The rest has no cause found.** The lines are marked alike left and right, so it isn't where the plate is drawn.
6. **The crossing angle** is worth .6 to 1.3 degrees a degree toward the pull side, and nothing for the curves: left out here, open for 4c.
7. **Fouls:** the rule's fair share is within 1 % of MLB's for each kind; by bat direction within .05 for grounders from -30 to 20, too low past 20 (`out/who.txt`).
8. **Survivors:** the rule holds for hitters with under 100 balls touched (4.9 with their small number, liners 3.4) as for regulars (2.5).
9. *Still missing:* balls that lost most of their speed scatter more than the rule's; half of left less right.

**Under 5 % on 2026, so part 2 goes on.**

# Part 2: the levers, each read alone (seeds 201 and 202: 4,860 games each; wiring runs, not tries, and never judged on)
`SWING.steer` (the rule), `BALL.low` (topspin below 0 degrees; contact height), `POS.2B` and `POS.SS` (their first step). All off by default. `arms/`: a = the rule, height, spin, b = the rule + both, step08 and **c = b + .05 s**.
| Hits per 100 from | -10 | -3 | 0 | 2 | 4 | 6 | 8 to 13 | Outs per 100 low balls nearest 2B or SS |
|---|---|---|---|---|---|---|---|---|
| MLB | 22.1 | 30.8 | 37.8 | 42.5 | 48.3 | 52.4 | 70.5 | 61.4 |
| Now | 21.6 | 34.6 | 33.8 | 38.0 | 44.4 | 53.4 | 74.1 | 62.0 |
| The rule | 21.9 | 34.3 | 33.9 | 37.0 | 44.6 | 53.9 | 74.7 | 61.4 |
| ... + height | 22.6 | 35.7 | 35.3 | 38.0 | 43.7 | 51.4 | 73.1 | 61.0 |
| ... + topspin | 18.1 | 29.5 | 33.5 | 37.8 | 44.7 | 52.6 | 74.2 | 64.5 |
| ... + both (b) | 18.5 | 31.9 | 36.0 | 37.6 | 43.2 | 52.6 | 73.0 | 63.5 |
| **... + .05 s (c)** | 19.8 | 32.9 | 36.8 | 40.6 | 44.2 | 54.5 | 73.9 | read on 104 to 107 |
| ... + .08 s | 20.3 | 34.7 | 38.2 | 39.6 | 45.8 | 55.2 | 74.8 | 60.1 |

1. **Direction alone doesn't mend the low balls** (0 to 6 degrees moves by a point or less). `lowdir.py` said it would, because `lowwho.js` gives the direction *off the bat* and MLB's is where the ball was *fielded*; ours turn 5 to 15 degrees between the two (`mid7.py` compares like with like).
2. **The middle: they stand right and reach too far** (`outs7.py`, `reach7.py`). The outs peak in MLB's places for both sides, but with topspin on, balls 10 to 35 ft from the nearer of the two are outs 3 to 7 per 100 too often. .05 s is the straight line between b (63.5) and .08 (60.1) at MLB's 61.4: sized on outs by distance, not on hits.
3. **Fouls fall from 51.0 to 48.5 %, and the cause is outside this step** (`caught7.py`, `out/caught.txt`). The engine plays the rule as told: 14.2 of 100 touched balls past a line, told 14.5. The rule with MLB's own share of balls glancing away gives 46.0 fouls and caught fouls per 100 on our balls; MLB has 45.9 with a launch angle (6.3 more have none). But ours glance away 35.7 times in 100 (`SWING.hit.keep`), and about 37.7 are needed: `keep` was sized while the old scatter sent 2 too many past the lines. *7b2b's.*
4. **What the lost fouls cost** (`probe7.js`, a probe, not an arm: 4.7 % of the balls that stay in front made fouls at random): fouls 50.8, strikeouts 21.5 to 22.5, walks 8.0 to 8.3, homers 1.175 to 1.172, runs 4.69 to 4.65. *So strikeouts and walks are the fouls; runs are not.*

# Part 3: told numbers for arm c, written before 104 to 107 were played with it (try 1)
| Measure | Told | Passes? |
|---|---|---|
| Grounders; liners; flies in the wrong place, % | 4.5; 2.7; 2.9 | yes; yes; yes |
| Left less right, grounders | +2.8 | yes, just |
| Hits per 100 at 0, 2, 4 degrees | 37.0; 40.2; 45.0 (MLB 37.8, 42.5, 48.3) | yes; yes, just; **no** (3 short) |
| ... at -10, -3, 8 | 19.8; 33.0; 73.9 | **no, just** (2.3 off, now .5); yes; yes |
| Fouls | 48.5 | **no** (`keep`) |
| Runs; homers; strikeouts; walks | 4.67; 1.18; 21.4; 8.0 | **no**; yes, just; **no** (fouls); yes |
| `whole.py` | 1.5 | yes |

**Got on 104 to 107:** 3.9; 2.7; 3.0 | +3.0 | 37.8; 39.8; 44.9 | 19.9; 33.5; 73.6 | fouls 48.7 | 4.73; 1.22; 21.5; 8.0 | 1.6. No second try (`state.md` 534). **Judged once on 389 to 392:** `out/*-389.txt`.
