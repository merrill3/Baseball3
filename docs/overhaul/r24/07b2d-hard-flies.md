# Step 7b2d: hard flies (paper, then one build behind levers, off by default)

**One goal:** a fly ball of a given speed, launch and direction is a homer as often as in MLB, and the whole curve holds: by launch, by speed, and by direction counted as *opposite field to pulled*. Report in `state.md` section 537. Branch `claude/r24-07b2d`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2c/arms/f.json` (accepted as the base, 536a). "Base" below is that arm.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 535b, 536 (part 4), 536a, 511c, 515 (parts 2 and 3), 521a, 507 (the part on slice and hook); `tools/lib/audit/r24-07b2c/out/hrcheck.txt` and `hrdir.txt`; in `js/core/ball.js` the flight, the walls and where a homer is decided; `BALL` in `js/core/tune.js`. Copy scripts, don't rewrite: `tools/lib/audit/r24-07b2c/` (`homers`, `hrdir`, `hrcheck`, `replay`, `value`, `judge.sh`, `run.sh`), `tools/lib/audit/r24-04jb4/` (MLB's balls through our flight), `tools/lib/audit/r24arch/{joint,jointzone,wallscan,parkhalf,slicetest,carry,whole,hitspread}.*`.

**Not yours:** the collision's speeds (`slip`, `whole`), which balls stay fair, the infielders (7b2e), the hand (4c), how much the 30 parks differ from each other (12c). The owner's limits for fences stand: 320 to 345 ft down the lines, 395 to 410 to center. Montreal's park stays out of every test.

**What is known**
- With the base, our balls are hit as hard as MLB's, and homers are 1.20 to 1.22 a team-game (MLB 1.144). Of 100 fair balls: launch -.05, speed +.09, direction +.10, the field +.12 (536).
- Today's game has the same fault, hidden by soft flies. Homers of 100 balls at 98 to 107 mph (opposite, center, pulled thirds): at 26 to 30 degrees MLB 41, 31, 86; today 48, 37, 87; base 52, 38, 89 (535b).
- 🚩 **Most of it sits at the opposite field.** Hard flies (98 mph up, 20 to 40 degrees) in the outer third of the opposite field: 4.6 of 100 in MLB, ours 7.6; homers of 100 of them, MLB 36, ours 46. The pulled side reads 79 and 81 (`hrcheck.txt`).
- By launch: 20 to 35 degrees are 4 to 6 points generous at every speed from 98 up; above 35 we are short at 107 up.
- Doubles are short (1.40 with arm e, MLB 1.58), triples too. *Hypothesis:* balls that hit MLB's walls leave our parks.
- Earlier readings that called the field right binned MLB's whole-degree launch half a degree off. Spread it over its degree, as 7b2c did.

**Part 1, paper** (MLB 2024 and 2025 to fit, 2026 to read; every curve as a table by launch, speed and direction, never one mean)
1. **The fork, written before you measure.** Fly MLB's own balls through our flight and parks.
   - *A, the field:* if they give more than 4.55 homers of 100 (MLB 4.45), the fault is the flight or the fences. Say which: does the same ball land too far (MLB's own distances, by launch, speed and opposite to pulled), or does the same landing clear too easily (homers by distance and direction, ours against MLB's)?
   - *B, our balls:* if MLB's balls give 4.35 to 4.55 but ours in the same cell go out more often, it is something our contact gives a ball besides speed, launch and direction: spin, or how high it is met. Show which, on our own balls.
   - Both can be part of it. Give each its share of the +.12.
2. **The opposite field.** MLB's opposite-field flies slice: they lose carry and drift to the line. Do ours lose as much (507, 4b18)? Read distance and homers by direction for left-handed and right-handed batters apart, so the park's two sides don't hide it.
3. **Why so many hard flies reach the opposite line** (past 30 degrees: 4.9 of 100 hard flies in MLB, base 8.3; today 9.3). Is it the flight's turn, or the direction rule's stray balls, which don't know how hard a ball was hit (`SWING.steer.stray`)? *Measure and say; mend it here only if it is the flight's. If it is the direction rule's, write the mend and its told numbers for the next step.*
4. Show the reach: at least one point that meets every row of Part 3 at once. Write the told numbers for **every** row before you build, and name the rows you expect to fail.
5. **Stop line:** if no cause you can show accounts for at least half of the field's +.12, stop. Write the puzzle with its full tables for an outside question.

**Part 2, build:** one mechanism, each lever read alone. If the fault is the fences' average, it moves inside the owner's limits and each park keeps its shape. Nothing before the ball leaves the bat may move by more than chance, unless the paper showed fork B; then say so first, and message the architect before building.

**Part 3, seasons.** 104 to 107 (two tries at most), judged once on **425 to 428**, beside the base and today's game on the same seasons.
| Measure | MLB | Base | Passes at |
|---|---|---|---|
| MLB's own balls at our rates, homers of 100 | 4.45 | 4.62 | 4.35 to 4.55 |
| ... by direction, six parts from opposite to pulled (98 up, 20 to 40 degrees), homers of 100 | 36 26 18 31 66 79 | 46 27 21 34 66 81 | each within 4 |
| ... by launch, six rows from 15 to 50, at 98 to 107 mph | `hrcheck.txt` | +4 to +6 at 20 to 35 | each within 3 |
| Homers a team-game | 1.144 | 1.204 | 1.104 to 1.185; and its step from today's game on the same seasons, read |
| Runs | 4.45 | 4.49 | 4.35 to 4.54 |
| Doubles; triples | 1.58; .137 | read | no farther from MLB than the base |
| Flies caught or thrown out by launch 25, 30, 35, 40 to 50 (521a's table) | .402 .512 .723 .937 | read | each within .02, or no farther than the base |
| Homers pulled past 20 degrees, right; left | 58; 61 | read | within 4 |
| Exit speed, launch, direction: fair balls in the wrong place (`joint.py`, all three together) | about 4 | 7.8 | no worse than the base by more than .3 |
| Strikeouts; walks; fouls | 22.3; 8.2; 50.8 | 22.8; 8.3; 51.4 | within .15 of the base (nothing here should move them) |
| `whole.py`, typical curve; `hitspread.py` | 1 | 1.4 | 1.5 or less; no spread farther from MLB than the base's by more than its error |

Read as well, don't mend: hard flies past 30 degrees to the opposite field (MLB 4.9 of 100); homers by park beside MLB's spread; hits on flies by distance from the nearest outfielder; what ten points of Raw Power are worth beside the base; the parks' run effects.

**Stop rules:** two tries. If something is off and you can't show why, write the puzzle down with its tables and stop. Levers off: every test in `CLAUDE.md`, checksum `7aa3cff8`; levers on: `gametest.js 1000 7` and the list of tests that fail beside the base's six. MLB's files stay outside the repository; no downloaded packages in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
