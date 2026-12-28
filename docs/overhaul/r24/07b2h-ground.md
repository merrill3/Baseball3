# Step 7b2h: the ground phase, tested on MLB's balls (paper and a scratch copy; nothing in `js/`)

**One goal:** say, on MLB's own ground balls through our field, whether a ground phase that carries spin from bounce to bounce, knows dirt from grass, and slows a rolling ball by its speed puts the ball where and when MLB's fielders meet it, **and which of its parts does the work.** No build: another session is building in `js/`. Report in `state.md` section 553. Branch `claude/r24-07b2h`. Opus, medium.

**Always on:** `tools/lib/audit/r24-07b2r3/arms/c1.json` (the base, 551a).

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `docs/overhaul/r24/gemini/ground-roll.md` (the question, the outside answer in short, what the architect tested); `state.md` 543 and 543a (the infield's reach and its gates; soft grounders stop too soon), 544b and 548 (the outfield's pick-up and the bands of batters to second), 508 and 521 only for why `rollDecel` and `turf` are what they are; `tools/lib/audit/r24-07b2a2/low.py` (how an infielder's ball is placed: Savant's tracked point), `r24-07b2f-reach/` (`toss43.sh`, `judge43.py`: MLB's balls through our infield), `r24-07b2f2-turn/` (`rows.py`), `r24-07b2r/copy49.sh` (how a scratch copy hands out numbers), `r24arch/ground1.py`; in `js/core/ball.js` the ground phase (the bounce loop and the roll) and the spin a ball leaves the bat with. Copy scripts, don't rewrite. Remake the architect's table in `ground1.py` first: check, don't trust.

**The arms** (in a scratch copy only)
- **Ours** (the base).
- **Whole:** the recommended phase as `gemini/ground-roll.md` gives it, with our engine's own spin off the bat (say what that spin is on grounders: 10th to 90th percentile by launch, beside the answer's 1,800 to 3,500 rpm).
- **Each part alone on ours:** spin carried across bounces; the zones (dirt circle, infield grass, skin, outfield); the rolling loss by speed; the higher rebound on dirt.
- *Sourced numbers stay as given* (the rebound by surface, the ramp test's a0 on grass, air drag). ***Its own numbers are guesses*** (b, c, mu, ex, a0 on dirt): where a gate turns on one, say so and show the gate across that number's plausible range. Fit nothing yet.

**Judged on MLB's balls through our field** (2024 and 2025; 2026 read; Montreal out, and Denver for the outfield; an infielder's ball at Savant's tracked point)
| Row | MLB; ours |
|---|---|
| **Feet from home where an infielder meets the ball,** 10th 25th 50th 75th 90th percentile, in the seven cells of exit speed and launch of the question's table, and for 90 mph and up | the table; ours stops short in the soft cells |
| **Seconds from the bat to that point,** where Savant gives a time or one can be made from the fielder's run; else say it can't be had | |
| **Who has it first, of 100:** pitcher, catcher, each infielder, through to the outfield; by exit speed | pitcher 9 to 16 of 100 at 50 to 70 mph (`out/ground1.txt`); 543: pitcher 68 of 1,000 of all, ours 75 |
| **Hits of 100 balls an infielder gets to,** by exit speed (40 to 60, 60 to 70, 70 to 80, 80 to 90, 90 to 100, 100 up) and by launch | 60 to 70 mph: MLB 10, ours 18 |
| 543's nine gates (through the holes, each fielder's share and reach, the pitcher's) | as 543a |
| **The outfield:** where and when a ground single is picked up, by exit speed; 548's bands of batters to second by exit speed (75 to 85, 85 to 95, 95 to 105, 105 up) | ours soft too late, hard too soon |
| Doubles and triples on low balls down the lines and in the gaps | 548's rows |
| **By surface in MLB itself** (the five turf parks against grass): feet where met, hits of 100, in the same cells | *a check that needs no model of ours: does MLB show turf faster, and by how much?* |
| Double plays on grounders (ours less MLB), by exit speed | 549: softly hit balls are where ours lack them |

**Then say**
1. Which arm meets which rows, with every cell, and **which part does the work in which cell** (the architect's replay: spin carried for steep chops, the roll for flat soft balls, nothing for hard ones).
2. 🚩 **The hard half:** the recommended phase brings a 105 mph grounder to 200 ft *sooner* than ours (1.91 s against 1.99). Does anything in it, or anything MLB's balls show, make hard grounders arrive later? If not, say "no cause".
3. Does the ball now run too far or too fast anywhere (soft balls through the infield, balls to the wall, time to the outfielder)?
4. Which of its own numbers matter, which don't, and what MLB's balls say each must be (a range, not a fit).
5. Faults that cancel that the new phase would bare (543 moved fielders' reach and spots against the old ball; `BALL.quick`, `BALL.after`, the ground map of 542).
6. The mend you would build, in the fewest numbers, each with where it comes from; the gates for it, written so a number can't simply be fitted to them; told numbers for seasons (read: infield hits, singles, doubles, double plays, runs).

**Scratch seasons** only if a row can't be judged on MLB's balls: 104 to 107, two arms at most, read not judged.

**Rules:** percentiles beside every middle; measured or guess on every claim; no gate loosened; survivors (a ball an infielder got to is not every ball: say what the missing ones do to each row); MLB's files and anything fetched stay outside the repository; checksum `7aa3cff8` (nothing in `js/` changes). **Stop and write the puzzle** if a part has no cause.

**Report** (section 553, in 549's style): the verdict first; the table with every cell; then points 1 to 6; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
