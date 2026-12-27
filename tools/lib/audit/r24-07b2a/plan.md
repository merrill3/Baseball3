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
