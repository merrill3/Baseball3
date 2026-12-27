# Step 7b2b: which touched balls stay in front (paper, then build behind levers, off by default)

**One goal:** of the balls a bat touches, as many go foul as in MLB, and *the same ones*: chops and pop-ups stay fair as often as MLB's, and MLB's soft glanced fouls at 10 to 50 degrees appear. Report in `state.md` section 535. Branch `claude/r24-07b2b`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2a/arms/c.json` (step 7b2a, accepted as the base in 534a). "Base" below is that arm.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 520k, 520l, 533a (part 1), 534 (parts 4 and 5), 534a; in `js/core/pitch.js` `resolve` from "The contact" to the direction, and `place`; `SWING.hit` in `js/core/tune.js`. Copy scripts, don't rewrite: `tools/lib/audit/r24arch/{lt,foulgeo,foulcut,foulkind,dircheck,whole,hitspread}.py`, `tools/lib/audit/r24-07b2a/` (its judge and data set-up).

**Not yours:** the direction rule, the collision and exit speed peaks (521c), and the third baseman's and shortstop's reach. They are 7b2c.

**What is known**
Of 100 balls touched (`foulkind.py`, MLB 2024 to 2026 / today; left-handed and right-handed together):
| Launch | below -25 | -25 to 0 | 0 to 25 | 25 to 50 | 50 up | no angle recorded |
|---|---|---|---|---|---|---|
| Foul | **6.6 / 9.4** | 4.6 / 4.8 | **8.4 / 6.3** | **13.5 / 11.6** | **11.5 / 18.9** | 6.1 / 0 |
| Fair | **4.3 / 3.3** | 10.6 / 11.6 | 17.7 / 17.5 | 11.6 / 12.4 | **5.0 / 4.4** |  |

- `SWING.hit.keep` sends a ball away by its inches off center alone, one cut for both sides (half away at 1.43 in). On MLB's own swings a cut for each side brings the slices from 23.9 % wrong to 16 or 17.7; the undercut one sits at 2.6 to 2.7 in, **the topped one isn't settled** (1.0 or 1.6).
- The off-center miss isn't one bell: launch less the bat's angle spreads 24.2 degrees on four-seamers, 27.8 on sliders, 29.0 on changeups, 34.1 on the earliest tenth of swings, with fat tails. Ours has one spread.
- MLB's soft fouls at 10 to 50 degrees sit at 70 to 80 mph and follow the pitch's speed, not the bat's: they glance backward.
- With the base on, about **2 more glancing balls per 100** touched are needed for MLB's fouls.
- 🚩 **MLB's fouls with no angle (6.1 per 100) can't be placed.** They are plain fouls on lower pitches with a steeper bat (520l). So read every slice twice: with them left out, and with them put where they hurt your rule most. A rule must hold on both, or say which it needs.

**Part 1, paper** (MLB 2024 and 2025 to fit, 2026 to read; whole curves of fair and of foul balls by launch and by speed, not only the total)
1. Which of these brings the slices closest on 2026, one after another: a cut for each side with its own slope; the miss's spread by type and by how early; its fat tails. Does the cut need the pitch's speed or the bat's angle?
2. Write the told numbers: fouls, fair chops and pop-ups, strikeouts, walks, homers, runs.
3. If the best rule still leaves over 14 % of the slices wrong on 2026, stop: write the puzzle down with its full tables for an outside question.

**Part 2, build,** one lever at a time, each read alone. Misses must not move: a rule that widens the miss widens it for balls that are *touched*; the share of swings that miss stays where it is, by type and by count.

**Part 3, seasons.** 104 to 107 (two tries at most), judged once on **393 to 396** beside the base and today's game.
| Measure | MLB | Today; base | Passes at |
|---|---|---|---|
| Fouls a ball touched | 50.8 % | 50.7; 48.6 | 50 to 51.5 |
| Fair balls below -25; 50 up (of 100 touched) | 4.3; 5.0 | 3.3; 4.4 | 3.9 to 4.7; 4.7 to 5.4 |
| Fouls below -25; 50 up | 6.6; 11.5 (and up to 6.1 more, unplaced) | 9.4; 18.9 | 6 to 9; 11 to 17 |
| Launch angle of fair balls, share in the wrong place (`whole.py`) | .7 % | 4.6; read | 3 % or less |
| Runs; homers; strikeouts; walks | 4.45; 1.144; 22.3; 8.2 | 4.40; 1.113; 22.5; 8.1. Base 4.71; 1.210; 21.4; 7.9 | 4.35 to 4.54; 1.104 to 1.185; 21.8 to 22.9; 7.9 to 8.6 |
| Misses a swing | read | read | within .3 of the base, in all and by type |
| Grounders in the wrong place by direction | .9 % | 9.9; 4.1 | 5 % or less |
| Exit speed, bat speed curves | | | no worse than today by more than .3 of a point |
| `whole.py`, typical curve; `hitspread.py` | 1 | 1.6; 1.7 | 1.6 or less; no spread farther from MLB than today's by more than its error |

Read as well, don't mend: hits per 100 by launch from -15 to 13; double plays; hits on balls in play by kind; fouls by type and with two strikes; how fouls differ between hitters (528a); 4c's reading (`foulkind.py`: opposite hand less same).

**If runs stay high** with fouls, strikeouts and homers right, don't tune for them. Say so, and show where they come from (double plays, runners' advances, strings of hits).

**Stop rules:** two tries. If something is off and you can't show why, write the puzzle down with its tables and stop. Levers off: every test in `CLAUDE.md`, checksum `7aa3cff8`; levers on: `gametest.js 1000 7` and the list of tests that fail. MLB's files stay outside the repository; no downloaded packages in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
