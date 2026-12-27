# Step 7b2a: which way the ball goes, then low balls (measure on paper, then build behind levers, off by default)

**One goal:** batted balls go where MLB's go, by launch angle and by the hitter's side. Low balls (hits at 0 to 6 degrees) come with it, because half of their gap is direction. Report in `state.md` section 534. Branch `claude/r24-07b2a`. Opus, medium. You are the only session changing `js/`.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 520h, 520e (point 2), 530b, 532b, 533a (part 1); in `js/core/pitch.js` `resolve` from "The direction" on, and `SWING.dir`, `SWING.along`; in `js/core/ball.js` `flight` and who fields a grounder; `BALL.spots`. Copy scripts, don't rewrite: `tools/lib/audit/r24arch/{gbrule,gbcurve,gbcore,gbtests,lowwho.js,lowdir,lowmid,whole,foulkind}.py`.

**Not yours:** which mishits stay fair by how far off center they are (`SWING.hit.keep`), and the collision. That is 7b2b, next. The bounce: 532b tried 12 settings, and every one lifts all low balls together. Leave it.

**What is known**
- Fair grounders' mean direction by the bat's (pull +, from -30 by 5): MLB -21 -14 -5 5 13 20 25 28 29 27; our rule -16 -9 -2 6 14 20 27 31 35 34. In MLB the ball stops following the bat past about 25 to 30 degrees pulled.
- Share of grounders in the wrong place: 9.8 %, two halves of MLB .9 to 1.3. A bend alone took a fit on MLB's swings from 11.1 to 8.5, so **a bend is about a quarter of it. Find the rest before building.**
- Left-handed hitters pull grounders 3 to 4 degrees more than right-handed ones at the same bat directions (15.8 and 11.9); ours are alike.
- At 3 to 7 degrees and 80 mph up: within 12 degrees of center 35 % of ours, 20 of MLB's; pulled past 28 degrees 21 of ours, 34 of MLB's (+ is the pull side in both `lowdir.py` and `contact.pull`).
- Hits per 100 at launch -6 -3 0 2 4 6 (from): MLB 24.9 31.7 38.2 42.3 49.0 53.3; ours with topspin and contact height 24.2 34.7 36.4 38.1 45.1 52.9; the same with MLB's directions 25.1 36.1 38.5 40.7 46.9 54.5.
- Within 4 degrees of center low balls are hits 74 % in MLB, 46 in ours. *Scorers may mark an out where the fielder usually stands, so MLB's middle looks emptier than it is.* Don't tune to that number.

**Part 1, paper** (MLB 2024 and 2025 to fit, 2026 to read; whole curves, never the mean alone)
1. On MLB's own swings, take the rule apart: the bend; the side; the spread by launch and by how squarely it was met; what a pitch's crossing angle does (533a). Which parts bring grounders under **5 %** in the wrong place on 2026? And line drives and flies, each on its own.
2. MLB's shares are of *fair* balls. Read fouls near the lines beside them: a rule that hides balls in foul ground isn't a fix.
3. If the best rule stays over 6 %, stop: write the puzzle down with its full tables for an outside question.

**Part 2, build, one lever after another, each read alone:** (a) the direction rule; (b) topspin below 0 degrees (`lift` in `flight`) and the contact height of low balls (about 2.4 ft; 530b); (c) only if the middle still differs, where the second baseman and shortstop stand and how far they reach, on MLB's outs by distance, not on hits.

**Part 3, seasons.** Told numbers written down, 104 to 107 (two tries at most), judged once on **389 to 392** beside the game as it is.
| Measure | MLB | Now | Passes at |
|---|---|---|---|
| Grounders in the wrong place by direction (`whole.py`'s curve) | .9 % | 9.8 % | 5 % or less |
| Line drives; flies, the same | read | read | no worse than now, each |
| Pulled share of grounders, left less right | +3.9 degrees | 0 | +2.5 to +5 |
| Hits per 100 at 0 to 2, 2 to 4, 4 to 6 degrees | 38.2; 42.3; 49.0 | read | each within 2.5 |
| ... at -10 to -3, -3 to 0, 8 to 13 | 24.9; 31.7; 61.7 to 77.4 | read | no farther from MLB than now by more than 1.5 |
| Fouls a ball touched | 50.7 % | 50.9 % | 50 to 51.5 |
| Runs; homers; strikeouts; walks | 4.45; 1.144; 22.3; 8.2 | 4.46; 1.12; 22.2; 8.4 | 4.35 to 4.54; 1.104 to 1.185; 21.8 to 22.9; 7.9 to 8.6 |
| `whole.py`, typical curve; `hitspread.py` | 1 | 1.6 | no worse than 1.6; no spread farther from MLB by more than its error |

Read as well, don't mend: double plays (.61 a game, MLB .74), pulled homers by the hitter's side, doubles and triples, hits on balls in play by kind, errors, and the count of infield hits.

**Stop rules:** two tries. If something is off and you can't show why, write the puzzle down with its tables and stop. Levers off: every test in `CLAUDE.md`, checksum `7aa3cff8`; levers on: `gametest.js 1000 7` and the list of tests that fail. MLB's files stay outside the repository; no downloaded packages in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
