# Step 7b2f2: doubles by the lines (paper, then one build behind levers, off by default)

**One goal:** a low ball that gets past the infield near a foul line becomes a double as often as MLB's. Report in `state.md` section 541. Branch `claude/r24-07b2f2`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2d/arms/g.json` (the base). Arm h's levers stay off.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 539a, 539 (part 5), 537a (part 4), 521; `tools/lib/audit/r24-07b2f/` (`through.py`, `lib.py`, `toss.js`, `prep.py`, `out/through.txt`); in `js/core/ball.js` how an outfielder gets to a ball on the ground, the roll, the walls and corners, the throw, and the batter's choice to go for second; `RUN`, `POS` and the outfield numbers in `js/core/tune.js`. Copy scripts, don't rewrite.

**Not yours:** which balls get past the infield (the infielders' reach waits for a referee test, 539a), the flight, the direction rule, exit speed, flies above 14 degrees, the hand. Montreal's park stays out of every test.

**How each ball's place is recorded** (539, 539a): a hit is written where the outfielder picked it up, and that agrees with Savant's tracked point. An infielder's out may be written off its true place. *Use hits only; no row here reads an out's direction.*

**What is known** (bases empty, launch -25 to 14 degrees, MLB 2024 and 2025's own balls through the base's field; doubles and triples of 100 hits an outfielder picks up, by where; `out/through.txt`)

| Picked up at, degrees from center | -46 | -42 | -38 | -32 | -24 | -12 | 12 | 24 | 32 | 38 | 42 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Right-handers, MLB | 95 | 83 | 17 | 1 | 11 | 4 | 8 | 1 | 5 | 33 | 72 |
| Right-handers, ours | 82 | 42 | 7 | 1 | 14 | 5 | 8 | 1 | 2 | 19 | 52 |
| Left-handers, MLB | 82 | 50 | 12 | 1 | 9 | 5 | 10 | 1 | 9 | 73 | 91 |
| Left-handers, ours | 56 | 21 | 4 | 0 | 9 | 5 | 18 | 0 | 9 | 50 | 83 |

- Of 1,000 low balls, "what they become" costs right-handers 9.1 doubles and left-handers 4.7.
- The middle of where they are picked up: 278 ft in MLB, 286 in ours. *So it isn't mainly how far the ball gets.*
- Away from the lines ours agree, but for left-handers up the middle to the right (18 of 100, MLB 10).

**Part 1, paper** (MLB 2024 and 2025 to fit, 2026 to read; percentiles 5, 20, 50, 80, 95, never a mean alone)
1. **The fork, written before you measure: why does the same ball stop at a single?**
   - *A, the ball:* how far and how fast it runs after the infield: by exit speed and launch, where MLB's are picked up (the whole spread, by the line and away from it) beside ours; balls that reach the wall or the corner.
   - *B, the outfielder:* where he starts and how long he needs to the ball by the line. Savant has outfielders' starting places; public data has no pick-up time, so say what can and can't be shown.
   - *C, the batter's choice:* at the same ball, pick-up place and runner's speed, how often MLB's batters go for two, and how often they are thrown out there (written in the play's text); beside our rule.
   - *D, the throw* from the corner to second.
   - Give each its share of the four line bands; say what is left.
2. **Chosen few:** fast and slow runners apart (sprint speed by thirds), and by batter's side: is it the same shortfall for all?
3. **Faults that cancel:** doubles on flies in the gaps are at MLB's or over. If your cause reaches them, say by how much, and whether something there is hiding the same fault.
4. Show the reach: one point that meets every row of Part 3. Write the told numbers for **every** row before you build, and name the rows you expect to fail.

**Part 2, one build:** behind levers, off by default; with them off the game is unchanged (checksum `7aa3cff8`). No size without a cause shown on MLB's balls.

**Part 3, seasons.** Tries on 104 to 107, two at most. Judge once on **433 to 436**, beside the base and today's game on the same seeds.

| Row | MLB | Base | Passes at |
|---|---|---|---|
| Doubles and triples of 100 hits through, the eight bands at 38 degrees and beyond (both sides, both hands), on MLB's balls through our field | the table | up to 41 off | each within 10 |
| ... the same on the judged seasons | | | each within 12 |
| ... the bands inside 38 degrees | the table | up to 8 off | none farther out than the base's by more than 2 |
| Doubles and triples of 1,000 low balls lost to "what they become" | 0 | 9.1; 4.7 | 3 or under each |
| Outs at second on a hit, of 100 tries | read from MLB | | within a third of MLB's rate |
| By runner's speed, thirds | | | the same shortfall mended in each (within 8) |
| Balls above 14 degrees: doubles and triples of 1,000 | | | within the error of the base |
| Fair balls in the wrong place (`joint.py`); strikeouts, walks, fouls; homers | | 7.4; 22.7, 8.4, 51.3; 1.18 | as the base, within the error |
| `whole.py`; `hitspread.py` | | 1.4 | 1.5 or under; no worse |
| *Read, with told numbers:* doubles and triples a team-game; runs; hits on balls in play | 1.58, .137; 4.45 | 1.45 to 1.48, .122; 4.40 to 4.51 | *read* |

Runs and doubles a team-game are checks, not targets: say what you expect and why, and tune nothing toward them.

**Stop and ask** if the cause reaches flies in the gaps by more than the error, if it would change which balls get past the infield, or if no cause you can show accounts for half of the gap at the lines. Then write the puzzle with its full tables.

**Report** (section 541, in 538's style): the verdict first; the judged table with every row; the paper; what was built; told and got; faults bared; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
