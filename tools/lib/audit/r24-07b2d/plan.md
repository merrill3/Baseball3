# 7b2d, hard flies: the plan, with what I expect written before each measurement

# Part 1. The fork (written before anything was measured, Dec 27, 2026)
*The +.12 of the field (536 part 4) in homers of 100 fair balls. MLB's own balls, 2024 and 2025 to fit, 2026 to read, their whole-degree launch spread over its degree, flown through our flight, with our draws, in our parks (no Montreal).*

**The reading that decides, and what each answer means**
| MLB's own balls give, homers of 100 (MLB 4.45) | Verdict |
|---|---|
| over 4.55 | **A, the field.** Then: *carry* if the same ball lands farther than MLB's distance; *fences* if the distance agrees and the same landing clears more often |
| 4.35 to 4.55, and ours in the same cell still go out more | **B, our balls**: spin, or how high they are met |
| between, or both | each gets its share |

**How the shares are taken.** One table, by speed, launch and direction. *Fences:* MLB's own homer share by distance and direction against ours at the same distance and direction, on MLB's balls. *Carry:* our distance less MLB's, times how fast homers change with a foot. *Balls:* our own balls' attack angle, height and draws put on in place of MLB's, at the same speed, launch and direction. What is left is named as left.

**What I expect** (guesses)
1. MLB's balls through our flight and parks: 4.60, so A, mostly.
2. Of A, more carry than fences, at the opposite side (536a's guess is slice too weak). 511c set the fences' average on half-degree-off bins, so I give the fences a third.
3. Fork B, a small share: our opposite flies come off a climb unlike MLB's.
4. The opposite line's crowd is the direction rule's stray balls, not the flight's turn.

# Part 1. What it showed (Dec 27, 2026)
*`parity.py`: my copy of the flight gives the game's own homers ball for ball (6,015 of 6,015), and told on the base's own seasons gives the base back.*

**1.1 The fork: mostly A, the flight. Not the fences.**
| Homers of 100 fair balls | 2024-25 | 2026 | all three |
|---|---|---|---|
| MLB | 4.44 | 4.45 | 4.45 |
| MLB's own balls, our flight and parks | **4.58** | 4.36 | 4.51 |
| Our own balls at MLB's rates (536) | | | 4.62 |

- *Fences:* ours stand within 1 ft of MLB's on average, once MLB's wall balls are read as what they are (Savant prints how far they *would* have gone; `walls.py`, `need.py`). No fault.
- *Carry, the average:* hard flies go 2 to 4 ft too far from the opposite line to center and the pulled gap in 2024-25, 1 to 3 in 2026, none down the pulled line (`beyond.py`).
- *Carry, ball to ball:* **the cause I can show.** At one speed, launch, direction and bat, MLB's distances spread least near 26 degrees and more on both sides; ours only shrink as launch climbs (`spread2.py`; ft at 90 to 98 mph, 14 to 50 degrees):
  MLB 16.3 14.3 11.0 **9.1** 9.9 11.4 12.5 13.3 14.0; ours 14.6 falling to 9.2. A wider spread at 20 to 35 degrees sends more balls over than fall back, because most of them land short of the fence.
- *Why ours has that shape:* each ball draws how much it drags, and that draw leaves its lift alone. Air holds a ball back and holds it up through the same surface: one that drags more lifts more. The two then cancel near 26 degrees and add up where the ball is flat or high. Left free, the fit gives lift .99 of drag's draw. Misfit 251 to 76; on 2026, unseen, 206 to 63.
- *Our own balls:* .05 from the wide cells of the 536 reading, .07 from our pulled flies' flatter bats (15.2 degrees of climb, MLB 16.9), which the flight reads as more backspin. That is fork B's share, small, and it isn't mended here (the climb is the swing's).

**1.2 The opposite side loses enough** (`slice.py`, by hand). 92 mph at 30 degrees, ft, at 40 30 20 10 degrees opposite: right-handers MLB 319 324 333 342, ours 320 325 333 340; left-handers 319 326 334 342, ours 320 326 333 341. Pulled past 25 degrees ours land 5 ft *short*. So 536a's guess (too little slice) is wrong. Homers of 100 hard flies, right and left apart: ours are over MLB only at center and 10 degrees to the pull side (+4 to +8), and left-handers' in the last ten degrees the other way (41, MLB 33, error 3).
**The opposite third's 46 to 48 is which balls go there, not what the air does:** MLB's own balls there do 40 to 44 in our game (MLB 36.4 on 2024-26); ours are hit .8 mph harder, 1.2 degrees higher and 1.1 degrees nearer the line than MLB's.

**1.3 Why so many reach the line: the direction rule and the bats, not the turn** (`line.py`, `line2.py`). Of 100 hard flies, past 30 degrees the other way: MLB 4.8, ours 8.5.
| Step | Past 30 |
|---|---|
| MLB | 4.8 |
| the rule asked with MLB's own balls and bats | 6.0 |
| the rule on ours (our hard contact comes with bats turned farther both ways: the middle's spread 19.2 degrees, MLB 17.5) | 7.7 |
| the flight's turn and the stray balls (.2) | 8.5 |

*The bell's width does nothing* (a third narrower: 7.7 to 7.4). *Mend for the next step, told:* let "met under" count less in the direction (`steer.under`) on flies at 20 to 40 degrees: 10 % less gives 6.7 (MLB's bats 5.1), 20 % less 5.7 (4.3), told by the rule alone, so add .8. By speed at 20 % less, 86 92 98 101 104: 12.5 10.9 8.1 6.0 3.1 (MLB 18.3 15.4 8.7 4.6 1.4): **the slow ones then go there too seldom**, so the whole curve asks for the cut on hard balls only. The other half is our hard contact's own spread of attack direction, which is the swing's.

**1.4 The refits.** Refitting the flight's old numbers on top of the shared draw, and two new ones (`pw`, how drag falls with speed; `ap`, climb counting more on the pull side), on marks no fence can bias (`fit2.py`): misfit 2024-25 | 2026 unseen: today 781 | 533; shared draw only 780 | 586; old numbers refitted 607 | 538; plus both new 537 | 494. **The refits don't beat today's on the year they didn't see, or only by a little (MLB's own years differ by .76 a mark), and they push the opposite third the wrong way** (+2.8 to +6.7 on MLB's balls). Not taken. What stays: slow balls too seldom over, the hardest too often (-3 to +4 points); at 14 to 26 degrees too often, above 31 too seldom.

**The pick** (Claude's default): one lever, `ball.share` = 1, with the two draws' sizes measured with it, `dragSd` .055 to .0647 and `bend.sd` 2.5 to 2.965, and `drag` .001522 to .001524.
**The stop line:** MLB's own balls 4.58 to 4.49 (MLB 4.44) in the fit years, 4.51 to 4.42 over all three (4.45). .09 of .14: over half. Go on.
**How tight this is:** one percent of drag is .28 homers of 100. The whole +.12 is under half a percent of drag, far less than MLB's ball moves between years. So the level can't be read off distances; the shape can.

**Told, before anything is built** (our own balls of 104 to 107 flown again, `told.py`; base there 1.219 homers)
| Measure | MLB | Base told | Lever told | Gate | |
|---|---|---|---|---|---|
| MLB's own balls at our rates | 4.45 | 4.62 | **4.52** | 4.35 to 4.55 | passes |
| six directions | 36 26 18 31 66 79 | 48 29 20 37 68 81 | 47 28 20 36 67 80 | within 4 | **I expect the opposite third to fail**; pulled gap side of center near the edge |
| launch, less MLB | 0 | 0 5.0 5.4 2.8 -2.8 -3.5 | 0 3.9 3.9 2.0 -2.6 -2.9 | within 3 | **I expect 20 to 30 to fail by about 1** |
| homers | 1.144 | 1.219 | 1.195 (judged scale 1.18) | 1.104 to 1.185 | on the line |
| runs | 4.45 | 4.49 | 4.45 to 4.47 | 4.35 to 4.54 | passes |
| doubles; triples | 1.58; .137 | | +.01; the same | no farther | passes |
| flies caught by launch | .402 .512 .723 .937 | | within .005 of the base | | passes |
| pulled homers, right; left | 58; 61 | 53.5; 56.7 | 53.9; 57.2 | within 4 | **right-handers on the edge** |
| `joint.py`; strikeouts, walks, fouls; `whole.py`; `hitspread.py` | | | the base's, by chance only | | pass |

**Each number alone:** shared draw 4.54, 1.199; wider drag draw 4.68, 1.235; wider spin draw 4.60, 1.213; all 4.52, 1.195.
**The reach:** with drag .3 % higher still: 4.44; 46 27 19 35 66 80; +3.1 +2.9 +1.1 and -3.1; homers 1.17; pulled 54.3, 57.7. Every row but the opposite third, which no flight can meet without putting MLB's own balls there wrong. I don't take it: on all three years it puts MLB's own balls at 4.34 (MLB 4.45).

# Part 2. The build
`BALL.share` (0: off): the ball's own draw of drag (`dragZ`) multiplies its lift too, by 1 + share x dragSd x dragZ. The side turn is left alone, so where balls come down holds. No new random number. `arms/g.json` = f plus `BALL.share` 1, `BALL.dragSd` .0647, `BALL.bend.sd` 2.965, `BALL.drag` .001524. Levers off: checksum `7aa3cff8`. Levers on, the game's homers are my copy's: 11,679 of 11,679 (it adds 5 more).

# Part 3. Seasons 104 to 107 (first try)
| | MLB | Told | Got | Base |
|---|---|---|---|---|
| MLB's own balls at our rates | 4.45 | 4.52 | **4.54** | 4.66 |
| directions | 36 26 18 31 66 79 | 47 28 20 36 67 80 | 47 28 21 36 66 80 | 48 29 20 37 68 82 |
| launch, less MLB | | .2 3.9 3.9 2.0 -2.6 -2.9 | .3 **4.5 3.2** 2.4 -1.3 -3.1 | .4 5.6 5.6 3.1 -2.3 -3.7 |
| homers; runs | 1.144; 4.45 | 1.195; 4.45 to 4.47 | 1.188; 4.49 | 1.219; 4.53 |
| pulled, right; left | 58; 61 | 53.9; 57.2 | 53.8; 57.3 | 53.6; 56.8 |
| hard flies caught, 25 30 35 40 (`toss.sh`, MLB here .396 .505 .716 .933) | | within .005 of the base | .404 .514 .723 .944 | .394 .509 .721 .947 |

What was told came. The rows that miss are the ones named. **No second try:** the only knob left is the drag's level, and turning it would be tuning toward homers: on MLB's own balls, all three years, homers already read 4.42 (MLB 4.45). So arm g goes to the judged seasons as it is.

# The judged seasons, 425 to 428 (once)
Homers 1.159, runs 4.40, MLB's balls at our rates 4.56 (gate 4.55). Misses: the opposite third (46.0), launch 20 to 30 (+4.5, +3.6), and by a hair that first row, the center side of the pull field (+4.2) and doubles (1.453, base 1.467); launch 40 to 50 and right-handers' pulled homers over by .05. The full table, beside the base and today's game, is in `state.md` 537. Files: `out/*-425.txt`, `out/*-all8.txt`, `out/toss.txt`, `out/dbl.txt`, `out/parkread.txt`, `out/worth-power.txt`.
