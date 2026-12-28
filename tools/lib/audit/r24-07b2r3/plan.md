# 7b2r3, the outfielder's turn on the throw home after a catch: the paper, and what I told before any season was played with it (Dec 28, 2026)
Base: `r24-07b2r2/arms/l1.json`. With the rule: `arms/c1.json` (`BALL.catchTurn`). Written after the base's seasons 104 to 107 and MLB's plays were read, before any season with the rule. Outputs in `out/` (`paper-steps`, `step4`, `told`).

**Paper**
1. **549b's table holds** (`steps51.py`; 2024 and 2025): .28 .34 .45 .57, over 120 degrees .48. 2026: .33 .39 .46 .63, over: can't tell. The four aren't one clock (25.5 on 3).
2. **With the rule, 2024 and 2025: .23 .24 .23, then "can't tell" from 90 to 120, .14 over.** 2026: .31 .30 .25 .34, can't tell. The three steps that can be read are level to .01.
3. **Why the fourth can't be read** (`step4.py`): with the turn on the clock, 497 of its 501 plays went; the 4 held all had over .6 s to spare, nobody was out, and only 40 plays had less than .6 s. A fit needs plays that were close. So "within .08 of the mean of four" can't be met on 2024 and 2025 whatever is right; on 2026 it can (farthest .05).
4. **2021 to 2023 is not level with the rule** (.13 .16 .30 .50; 23 on 3): those years want a steeper turn, about .75 s or more. 549b's six seasons already leaned so. They don't decide here.
5. **The angle:** MLB 25 58 101 137 161 (10 25 50 75 90 of 100), ours 25 58 101 136 160 (flies to 50 degrees, his true start).
6. **The runner's reading:** he reads `tagTimes`, the play's own function, with the arm he thinks the fielder has. The turn is added there, once, so both have it.
7. **The fit can see such a turn:** with the turn put wrongly on our own seasons' clock it finds it, step by step (0 .09 .26 .43 .57).

**Told for `arms/c1.json`** (`told51.py`; the mean turn on a fly with a man on third is .30 s)
| Row | Base, 104 to 107 | Told | Passes? |
|---|---|---|---|
| Our clock favors the arm, by steps, MLB's flies | .28 .34 .45 .57 | .23 .24 .23 can't tell; 2026 .31 .30 .25 .34 | three steps yes; the fourth can't be tested |
| ... in our own seasons | 0 -.01 0 -.01 | within .05 at every step | yes |
| The angle | 25 58 101 136 160 | the same | yes |
| Second to third on a fly; outs of 100 tries | 31.2; 5.8 | the same | yes |
| Third to home on a fly, of 100 | 67.9 | 74 (+6) | read |
| ... by outs | 67 68 | 73 74 | read |
| ... left, center, right | 65 80 57 | 72 83 66 | read |
| ... by sprint speed, six steps | 57 65 65 70 73 74 | 67 71 71 76 79 77 | read |
| ... over 50 degrees | 8 | 14 | read |
| ... outs of 100 tries | 4.1 | 3 (paper 4.7 to 3.3) | read |
| First to third, second to home, first to home on a double; 548's bands | 56.7, 79.7, 44.5 | the same | yes |
| Doubles, triples, homers, hits of 100 low balls; exit speed, launch, direction; fouls, strikeouts, walks; steals | l1's | the same | yes |
| Sacrifice flies | .227 | .247 (.34 flies a team-game x 6 of 100) | read |
| Runs | 4.62 | +.01 (.02 more score, most would have scored anyway or cost an out) | read |
| Double plays | .554 | .55 | read |
