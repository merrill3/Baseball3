# Step 7b2f: the infield's reach (written again after 539 to 542; paper mostly done, then one build behind levers, off by default)

**One goal:** our infielders turn MLB's low balls into outs where MLB's infielders do, with every ball read where it truly went. Report in `state.md` section 543. Branch `claude/r24-07b2f-reach`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2a2/arms/i.json` (the base, 542a).

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 542a, 542 (parts 2 and 5), 541a, 540a, 539 (parts 3 and 4); `tools/lib/audit/r24-07b2a2/` (`low.py` the recipe, `lib72.py`, `rows.py`, `through.py`, `play.sh` with `rec.js`, `judge.sh`) and `tools/lib/audit/r24-07b2f/` (`fetch.sh`, `offs.py`, `spots.py`, `toss.js`, `plan.md`, `out/offs-*.txt`, `out/levers.txt`); fielding in `js/core/ball.js` (the gloves, who gets to a ball, the dive, the hard ball lost, the throw) and the fielders' places (`BALL.spots`, `js/core/data.js`); `POS` and the fielding numbers in `js/core/tune.js`. Copy scripts, don't rewrite.

**Not yours:** the ball (flight, direction, exit speed, which balls stay fair), what a ball through becomes (7b2f2), outfielders, how often a double play is turned (read it), the hand. Montreal's park stays out of every test.

**How each ball's place is read** (540a, 541a, 542; say it again in your report): an infielder's out, error or infield hit at Savant's tracked point (`low.py`); a hit an outfielder picks up as written; the pitcher's and catcher's balls as written; ours the same way on the same cells. No row reads a written out. A written hit's distance isn't used.

**What is known** (539's paper stands in shape; don't do it again)
- **The second baseman stands in the wrong place against right-handers:** 10 degrees in ours (507b, from written outs), 6.4 to 6.6 in MLB.
- **Reach, outs of 100 by feet from the fielder's spot to the ball's line** (90 to 98 mph; + toward first base):

| | -25 | -20 | -15 | -10 | -5 | 0 | 5 | 10 | 15 | 20 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Third baseman, MLB | 39 | 49 | 69 | 79 | 82 | 82 | 75 | 64 | 50 | 43 | 43 |
| ... ours | 52 | 68 | 74 | 79 | 84 | 84 | 79 | 79 | 75 | 69 | 58 |
| First baseman, MLB | 23 | 34 | 52 | 71 | 83 | 84 | 82 | 78 | 70 | 48 | 47 |
| ... ours | 56 | 70 | 71 | 76 | 73 | 78 | 75 | 76 | 67 | 67 | 35 |
| Second baseman, MLB | 60 | 69 | 80 | 86 | 95 | 94 | 90 | 88 | 81 | 77 | 71 |
| ... ours | 70 | 77 | 79 | 83 | 83 | 87 | 84 | 81 | 75 | 62 | 58 |

  The corner infielders reach too far; the second baseman (and the shortstop from 98 mph up) lose 6 to 12 of 100 balls hit nearly at them. Together the two cancel. *Pointers, no sizes:* a dive of 4 ft looks generous; the lever that loses hard balls (`hot`) is needed but may be too strong close by.
- **What gets through, of 100 low balls going there** (542): right-handers at -30 to -24 degrees 23 in MLB, 18 ours; 12 to 18: 14, 12; 18 to 24: 42, 32; 24 to 30: 51, 33; -6 to 0: 40, 38. Left-handers at 30 to 36: 29, 19; -24 to -18: 38, 26. Of 1,000 low balls 192 and 196 get through in MLB (right, left); ours 185 and 177.
- **Outs of 1,000 low balls by fielder** (pitcher, first, second, third, short): MLB 68 114 190 167 200; base 92 127 159 173 179.
- The scatter of the infielders' spots (7.5 ft each way) is about MLB's; shading by the batter isn't the cause (539).

**Part 1, paper** (short; MLB 2024 and 2025 to fit, 2026 to read)
1. Rebuild the data (`fetch.sh bip oaa pos`), and read 539's map and reach again with `low.py`'s places and the base i: outs, and balls through, of 100 by direction (steps of 6 degrees), exit speed (four bands), launch (three) and batter's side; bases empty, and runners on apart. MLB beside MLB's balls in our field.
2. **The reach as a whole curve,** for all four infielders and the pitcher: by feet from the spot (both ways apart), by exit speed, and in and back. Where our curve is too flat, say what makes it so in the code (the glove's width, the dive, the first step, the hard ball lost).
3. **The pitcher:** 24 of 1,000 too many. What does MLB's pitcher get, by exit speed and how near him the ball passes, and what makes ours get more? If its cause is its own mechanism, say so and leave it as a named remainder.
4. **Faults that cancel:** too many outs far away pay for too few close by; say what each mend alone would do to hits, and what the pair does. Hits at 6 and 8 degrees are over MLB's already.
5. Show the reach: one point that meets every row of Part 3. Write the told numbers for **every** row before you build, and name the rows you expect to fail.

**Part 2, one build:** behind levers, off by default; with them off the game is unchanged (checksum `7aa3cff8`). No size without a cause shown on MLB's plays.

**Part 3, seasons.** Tries on 104 to 107, two at most. Judge once on **437 to 440**, beside the base and today's game on the same seeds.

| Row | MLB | Base | Passes at |
|---|---|---|---|
| Gets through, of 100 low balls, each step of 6 degrees with 300 balls or more, each side, on MLB's balls through our field | above | up to 18 off | each within 6 |
| ... the same on the judged seasons | | | each within 8 |
| Gets through, of 1,000 low balls, right; left | 192; 196 | 185; 177 | each within 5 |
| Outs of 1,000 low balls by fielder: pitcher, first, second, third, short | 68 114 190 167 200 | 92 127 159 173 179 | each within 12 |
| Reach by feet from the spot, the table's cells, 90 to 98 mph and 98 up | above | up to 33 off | each within 8 |
| Hits of 100 low balls by launch (-25 -10 -3 0 2 4 6 8) | 12.1 22.1 30.8 37.8 42.5 48.3 52.4 70.5 | 10.2 19.3 32.3 35.6 39.2 44.1 53.1 73.6 | each within 2.5 |
| Runners on: balls through by direction | | | no step farther out than the base's |
| Low balls in the wrong place (`rows.py`); balls above 10 degrees by direction; fouls, strikeouts, walks; exit speed; homers | | 4.0 and 3.4; 2.4; 51.4, 22.4, 8.3; 1.0; 1.18 | as the base, within the error |
| `whole.py` (its direction rows above 10 degrees only); `hitspread.py` | | 1.3 | 1.5 or under; no worse |
| *Read, with told numbers:* hits of 100 low balls; infield hits; errors; double plays; doubles; runs | 26.6; ; ; .75; 1.58; 4.45 | 26.5; ; ; .57; 1.50; 4.47 | *read* |

Runs and hits on balls in play are checks, not targets: say what you expect and why, and tune nothing toward them.

**Stop and ask** if a mend would change the ball or flies, if the pitcher's rows need a mechanism of their own that you can't show, or if anything is off and you can't show why. Then write the puzzle with its full tables.

**Report** (section 543, in 542's style): the verdict first; the judged table with every row; the paper; what was built; told and got; faults bared; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
