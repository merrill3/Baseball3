# Step 7b2a2: the grounders' direction, fitted again with outs read where they were (paper, then a fit behind levers, off by default)

**One goal:** low balls go where MLB's go, with an infielder's out read at Savant's tracked point and not at the written one. Report in `state.md` section 542. Branch `claude/r24-07b2a2`. Opus, medium. You are the only session changing `js/` (you should need little or none: the fit is numbers in an arm).

**Why:** 7b2a fitted `SWING.steer`'s ground map on written directions. MLB's files write an infielder's out off its true place (540, 540a): a second baseman's by 3.6 to 5.9 degrees toward first base, a right-hander's third baseman's by 3.5 toward the middle. Against tracked places right-handers' hard grounders are 9.7 of 100 in the wrong place (6.4 against written).

**Always on:** `tools/lib/audit/r24-07b2d/arms/g.json` (the base). Arm h's levers stay off.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 541a, 540a, 540, 539 (parts 2 and 3), 541 (parts 4 and 7), 534, 538 (part 4); `docs/overhaul/r24/07b2a-direction.md`; `tools/lib/audit/r24-07b2a/` (its fit, its judges, `plan.md`); `tools/lib/audit/r24-07b2f/` (`fetch.sh`, `oaaprep.py`, `join.py`, `direct.py`, `lib.py`, `out/shift.txt`) and `r24-07b2f2/tail.py`; `tools/lib/audit/r24-07b2e/rec.sh` (the bat's direction as played; never 7b2c's); in `js/core/pitch.js` the direction (`SWING.steer`). Copy scripts, don't rewrite.

**Not yours:** the air's map and `open` (7b2g), which balls stay fair (7b2b's fit), exit speed, the flight, the fielders (7b2f). Montreal's park stays out of every test.

**How each ball's place is read** (540a, 541a; say it again in your report)
- An infielder's out, and an infield hit: Savant's tracked point (infield cells y less 6.5 ft; spread each over its 15 ft cell). Join play by play with `tail.py`'s one-to-one join; `out/shift.txt` is for averages only.
- A hit an outfielder picks up: the written direction. Its written distance isn't used.
- Ours: the ball's own place, put on the same grid and spread the same way, so that the grid blurs both alike.

**Part 1, paper** (MLB 2024 and 2025 to fit, 2026 to read; whole curves, never a mean alone)
1. **Rebuild the data** with `fetch.sh` (it wasn't run whole from nothing: say what you had to mend). Read 539's outfield referee again with y plus 7.5 for outfield cells; say whether it still holds.
2. **The floor:** how far apart are two halves of MLB's own low balls on this grid, by batter's side and exit speed? No gate below it.
3. **The map again:** MLB's low balls (launch under 10 degrees) of 1,000 by direction in steps of 6 degrees, by side, by exit speed (under 80, 80 to 90, 90 to 98, 98 up) and by launch (under -10, -10 to 0, 0 to 10): written, corrected, and ours on the grid. Where does the corrected map differ from the one 7b2a fitted?
4. **7b2a's own findings, read again:** the ball stops following the bat past 25 to 30 degrees pulled; left-handers pull grounders 3 to 4 degrees more at the same bat direction. Do they stand on corrected places?
5. **Chosen few:** hitters by thirds of how much they pull their grounders, and regulars against hitters under 100 balls: does the corrected map hold within each? The spread between hitters in pulled-grounder share (percentiles 5, 20, 50, 80, 95), MLB beside ours.
6. **Faults that cancel:** which rows of 7b2a, 7b2b and `joint.py` passed only because both sides were read at the written place? What does the new fit bare (fouls, exit speed among balls in play, hits on low balls by fielder)?
7. Write the told numbers for **every** row of Part 3 before you fit for good, and name the rows you expect to fail.

**Part 2, the fit:** `SWING.steer`'s ground numbers only, in a new arm (`arms/i.json` = g with them). With the arm off the game is unchanged (checksum `7aa3cff8`). If the map can't be met without a new term, show its cause on MLB's swings first, or stop.

**Part 3, seasons.** Tries on 104 to 107, two at most. Judge once on **433 to 436**, beside the base and today's game on the same seeds.

| Row | Base | Passes at |
|---|---|---|
| Low balls in the wrong place against corrected places, on the grid, right-handers; left-handers; all speeds | 9.7 (hard ones); read | each no more than 2.0 over the floor of Part 1 |
| ... by exit speed, the four bands; by launch, the three | read | each no more than 3.0 over its floor |
| Of 1,000 low balls, each step of 6 degrees, each side | up to 60 off (right-handers within 9 degrees of the line: 94, MLB as tracked 151) | each within 12 |
| Fair balls in the air: direction's wrong place (`joint.py`'s, flies and liners above 10 degrees) | as the base | not moved: within the error |
| Fouls, %; strikeouts; walks | 51.3; 22.7; 8.4 | 50 to 51.5; 21.8 to 22.9; 7.9 to 8.6 |
| Exit speed in the wrong place, fair balls | 1.2 | 1.8 or under |
| Hitters' spread in pulled-grounder share | read | no farther from MLB's than the base's |
| `whole.py`; `hitspread.py` | 1.4 | 1.5 or under; no worse |
| *Read, with told numbers:* hits of 100 low balls by launch; outs by fielder; doubles; runs; homers; double plays | | *read: the fielders aren't mended yet* |

Runs, hits and doubles are checks here, not targets. Tune nothing toward them.

**Stop and ask** if which balls stay fair must change to meet the map; if the corrected map and the bat disagree by more than the floor; or if anything is off and you can't show why. Then write the puzzle with its full tables.

**Report** (section 542, in 538's style): the verdict first; the judged table with every row; the paper; the fit; told and got; faults bared; decisions (each "Claude's default"); what you aren't sure of; the checks. Also leave a file other tools can use: MLB's low balls with their corrected directions' recipe (a script, no data). Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
