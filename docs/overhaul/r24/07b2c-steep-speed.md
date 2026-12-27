# Step 7b2c: how fast a mishit leaves the bat (paper, then build behind levers, off by default)

**One goal:** the whole curve of exit speed at each launch angle matches MLB's, on steep mishits above all. Report in `state.md` section 536. Branch `claude/r24-07b2c`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2b/arms/e.json` (accepted as the base, 535a). "Base" below is that arm.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 535 (parts 2, 4, 5), 535a, 521c, 520l; in `js/core/pitch.js` `collide`, `closing`, `place` and `resolve` from "The contact" to the direction; `SWING.hit` in `js/core/tune.js`. Copy scripts, don't rewrite: `tools/lib/audit/r24-07b2b/` (`read7b`, `evwhy`, `value`, `judge.sh`, `run.sh`), `tools/lib/audit/r24arch/{evcurves,steepspeed,hardtest,hard3d,dircheck,whole,hitspread}.py`.

**Not yours:** which balls stay fair (`keep`, `broad`, `graze`), direction (`steer`), fielders' reach (7b2d), the hand (4c). *If your rule moves launch angles enough that `keep` no longer fits, say so with numbers; refit `keep` once, last, and only to hold 535's fouls.*

**What is known**
- 535a's table: topped balls are short most at the *fast* end (below -40 degrees, 95 % of balls: MLB 87 mph, ours 72; the slowest 5 % agree). Pop-ups are short at the *slow* end (62, ours 56). Between -10 and 20 degrees we match within 1 to 2 mph. MLB's readings there are real (`steepspeed.py`).
- At 15 to 40 degrees we hit 1.1 of 100 too few at 98 mph and up: nearly all of the missing homers. Exit speed over all is 3.5 % in the wrong place; with MLB's speeds at each launch it would be .1.
- 521c: MLB's hardest contact tops out at a launch of 9.2 to 9.6 for an attack of 8, ours 6.9, and moves 1.13 a degree of attack, ours 1.71. Two parts are wrong: `qs` reads the closing speed along the line of centers and not the whole, and slip is capped (`fric`). Mending them gives 1.45. MLB's attack angle likely reads about 2 degrees low (not proven).
- Bats and lab: where a ball is met along the barrel also costs speed (`off`, `edge`), and we draw that apart from how far off center it is met.

**Part 1, paper** (MLB 2024 and 2025 to fit, 2026 to read; every curve as quantiles by launch, never a mean alone)
1. *Whose fast chops are they?* On MLB, take balls under -25 degrees at 80 mph and up: bat speed, attack angle, pitch height, type, speed, how far out front. Is it a steep bat on a high pitch, a chop met near square by a bat going down, or a small loss at a big miss? Say which **before** you fit. Do ours reach those launches in the same way?
2. The mends, in this order, each alone and then together: `qs` by the whole closing speed; grip .35 with no cap (or a cap that fits); the speed lost along the barrel, refitted; the climb raised by up to 2 degrees with the off-center miss moved to match. For each: 535a's table, the top against attack angle (521c), and speed by launch at 98 mph and up.
3. Topped and undercut balls may need their own numbers, but only if one rule for both leaves a gap you can show, and MLB's swings (not our balls) ask for it.
4. Write the told numbers down for **every** row below before you build. 535 left exit speed out of its told numbers although paper had shown it at risk.
5. If the best rule still leaves the row below -40 more than 5 mph short at its top, or the slope of the top over 1.55, stop. Write the puzzle with its full tables for an outside question.

**Part 2, build,** one lever at a time, each read alone. Misses, fouls and direction mustn't move by more than chance.

**Part 3, seasons.** 104 to 107 (two tries at most), judged once on **397 to 400**, beside the base and today's game.
| Measure | MLB | Today; base | Passes at |
|---|---|---|---|
| Exit speed of fair balls, share in the wrong place | 2.4 % (years apart) | 1.9; 3.5 | 2.2 or less |
| Speed by launch, 535a's six rows | | | below -25: every quantile within 5 mph; above 50: within 3; the rest within 2 |
| Fair balls at 98 mph up and 15 to 40 degrees, of 100 | read | read; 1.1 short | within .4 |
| Where the hardest contact tops out (attack 8); its slope | 9.2 to 9.6; 1.13 to 1.15 | 6.9; 1.71 | 8.4 to 10.4; 1.5 or less |
| Homers; runs | 1.144; 4.45 | 1.096; 4.39. Base 1.084; 4.31 | 1.104 to 1.185; runs *read*, 7b2d still to come |
| Strikeouts; walks; fouls a ball touched | 22.3; 8.2; 50.8 | base 22.2; 8.2; 50.8 | 21.8 to 22.9; 7.9 to 8.6; 50 to 51.5 |
| Fair launch in the wrong place; grounders by direction | .7; .9 | base 2.6; 4.4 | 3 or less; 5 or less |
| Bat speed curve | 3.9 | 2.4; 2.3 | 2.7 or less |
| `whole.py`, typical curve; `hitspread.py` | 1 | base 1.6 | 1.7 or less; no spread farther from MLB than today's by more than its error, except strikeouts (535's miss, told apart) |

Read as well, don't mend: hits per 100 by launch from -15 to 13 and who fields them; value on contact and where it goes (`value.py`); homers by direction and by hitter; what a mph of bat speed and a step of Power are worth, beside the base (a changed collision can change a rating's worth; R2.5 prices it).

**Stop rules:** two tries. If something is off and you can't show why, write the puzzle down with its tables and stop. Levers off: every test in `CLAUDE.md`, checksum `7aa3cff8`; levers on: `gametest.js 1000 7` and the list of tests that fail beside the base's seven. MLB's files stay outside the repository; no downloaded packages in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
