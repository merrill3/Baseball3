# Step 7b2f: the infield's reach, with doubles on low balls (paper, then one build behind levers, off by default)

**One goal:** our infielders turn MLB's low balls into outs where MLB's infielders do: by the lines, in the holes and straight at them; and the low balls that get through become doubles as often as MLB's. Report in `state.md` section 539. Branch `claude/r24-07b2f`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2d/arms/g.json` (the base, 537a and 538a). Arm h's levers stay off.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 538a, 537a (part 4), 536 (part 5), 535 (the low balls), 534 (parts on low balls); fielding in `js/core/ball.js` (the gloves, who gets to a ball, the throw) and the fielders' places in `js/core/data.js`; `POS` and the fielding numbers in `js/core/tune.js`. Copy scripts, don't rewrite: `tools/lib/audit/r24-07b2c/` (`outs`, the judges), `tools/lib/audit/r24-07b2a/` and `r24-07b2b/` (`lowwho`, `who4.py`, MLB's balls through our field), `tools/lib/audit/r24arch/jointdoubles.py`, `joint.py`.

**Not yours:** the ball (flight, direction, exit speed, which balls stay fair), outfielders on flies, how often a double play is turned (read it), the hand. Montreal's park stays out of every test.

**What is known**
- Outs of 100 by direction (launch -15 to 13 degrees, 80 mph up, bases empty; from the third-base line to the first-base line in steps of 6 degrees):

| | -48 | -42 | -36 | -30 | -24 | -18 | -12 | -6 | 0 | 6 | 12 | 18 | 24 | 30 | 36 | 42 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Right-handers, MLB | 15 | 54 | 59 | 46 | 72 | 75 | 36 | 20 | 51 | 70 | 57 | 44 | 33 | 45 | 31 | 1 |
| Right-handers, base | 38 | 62 | 56 | 55 | 74 | 70 | 39 | 24 | 48 | 71 | 65 | 41 | 48 | 48 | 21 | 3 |
| Left-handers, MLB | 0 | 3 | 24 | 47 | 41 | 48 | 65 | 68 | 35 | 23 | 55 | 80 | 65 | 48 | 73 | 50 |
| Left-handers, base | 0 | 3 | 27 | 58 | 53 | 43 | 67 | 67 | 46 | 35 | 65 | 75 | 60 | 58 | 69 | 45 |

  *Our outs are spread more evenly than MLB's:* more by the third-base line and in the holes, fewer straight at some fielders. These are our balls in our field beside MLB's in theirs; Part 1 reads MLB's balls in our field.
- At 2 to 6 degrees we make 3.4 outs of 100 too many: the third baseman 1.8, the shortstop 1.0, the first baseman .4, the second baseman .2 (534).
- Hits of 100 by launch (-25, -10, -3, 0, 2, 4, 6, 8): base 10.0 20.6 33.8 37.7 39.4 45.7 55.4 73.9; MLB 11.9 22.8 31.5 38.6 42.8 48.8 52.9 70.5.
- Doubles and triples of 1,000 fair balls (MLB, today's game, base): below 0 degrees 4.0, 2.8, 1.9; 0 to 8: 6.2, 4.6, 4.0; 8 to 14: 12.4, 10.2, 9.8. Above 14 degrees ours are at MLB's or over. Doubles 1.45 a team-game (MLB 1.58).

**Part 1, paper** (rule 515a: MLB's own balls through our field; MLB 2024 and 2025 to fit, 2026 to read)
1. **The map.** Outs, singles, and doubles with triples, of 100, by direction (steps of 6 degrees), launch (-25 to -10, -10 to 0, 0 to 4, 4 to 8, 8 to 14), exit speed (under 80, 80 to 90, 90 to 98, 98 up) and batter's side; bases empty, and runners on apart (fielders stand elsewhere then). MLB beside MLB's balls in our field. Never one number for the infield.
2. **The fork, written before you measure: why are our outs spread more evenly?**
   - *A, where they stand.* Ours stand in fixed places. Read MLB's (Savant's fielder positioning: depth and angle by position, by batter's side, by bases; `baseballsavant.mlb.com` is reachable). Is ours nearer the line or shallower?
   - *B, how far they reach each way.* Outs against how far the ball passes from the fielder and how hard it is hit, glove side and backhand apart.
   - *C, how fast the ball gets there.* Public data gives no time, but at the same distance from the fielder MLB's out rate falls with exit speed at some pace; does ours fall at the same pace?
   - *D, after the pick-up.* Balls reached and the batter safe (infield hits by zone), and the throw from the line.
   - *E, what a ball that gets through becomes.* Down the line, MLB's are doubles; what are ours, and what decides it (the outfielder's way to the corner, the roll)? For low liners in the gaps the same.
   - Give each its share of the third-base line's 23 too many, of the holes, and of the doubles; say what is left.
3. **Chosen few.** MLB's infielders stand by the batter (two on each side of second since 2023, but shaded). Read the map for hitters by thirds of how much they pull their grounders. If MLB's peaks come from shading, 🚩 **stop and message the architect before building:** who places the fielders is a product matter.
4. **Faults that cancel.** List the cells where ours makes too few outs beside those with too many; they add up to nearly nothing today. Say what your mend bares (hits at -3, 6 and 8 degrees are already over MLB's).
5. Show the reach: one point that meets every row of Part 3. Write the told numbers for **every** row before you build, and name the rows you expect to fail.

**Part 2, one build:** behind levers, off by default; with them off the game is unchanged (checksum `7aa3cff8`). No size without a cause shown on MLB's balls.

**Part 3, seasons.** Tries on 104 to 107, two at most. Judge once on **433 to 436**, beside the base and today's game on the same seeds.

| Row | MLB | Base | Passes at |
|---|---|---|---|
| Outs of 100 by direction, each step with 300 balls or more, each side | the table | up to 23 off | each within 7 |
| ... by the third-base line, right-handers | 15 | 38 | 23 or under |
| ... the same on MLB's balls through our field | | | each within 5 |
| Hits of 100 by launch, the eight bands | above | up to 3.4 off | each within 2.5 |
| Outs by exit speed, the four bands | | | each within 4 |
| Doubles and triples of 1,000 fair, below 14 degrees | 22.6 | 16.4 | 20.0 or over |
| Runners on: outs by direction | | | no step farther out than the base's |
| Balls above 14 degrees: outs of 100 | | | within .3 of the base |
| Fair balls in the wrong place (`joint.py`); strikeouts, walks, fouls; homers | | 7.4; 22.7, 8.4, 51.3; 1.18 | as the base, within the error |
| `whole.py`; `hitspread.py` | | 1.4 | 1.5 or under; no worse |
| *Read, with told numbers:* runs; doubles a team-game; hits on balls in play; infield hits; double plays; errors | 4.45; 1.58; ; ; .73 | 4.40 to 4.51; 1.45 to 1.48; ; ; .57 | *read* |

Runs are a check, not a target: say what you expect them to do and why, and tune nothing toward them.

**Stop and ask** if the cause would change the ball or flies; if shading by the batter is the cause (point 3); or if no cause you can show accounts for half of the third-base line's gap. Then write the puzzle with its full tables.

**Report** (section 539, in 538's style): the verdict first; the judged table with every row; the paper; what was built; told and got; faults bared; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
