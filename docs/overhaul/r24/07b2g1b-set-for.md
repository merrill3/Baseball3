# Step 7b2g1b: what the hitter is set for (the bat's measuring pass; paper only, nothing in `js/`)

**One goal:** say what sets where a pitch is met in front of the hitter, in MLB and in our game, for misses, fouls and fair balls together, and whether one timing error can carry all three. This is charter 5.11 R2's measuring pass after the bat's two failed tries (546, 546a); it ends by naming the door. Report in `state.md` section 547. Branch `claude/r24-07b2g1b`. Opus, medium. **You change nothing in `js/`.**

**The base:** `tools/lib/audit/r24-07b2f-reach/arms/r2.json`. Beside it, read only: `tools/lib/audit/r24-07b2g1/arms/a.json` and `b.json`.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11 (R2 and R3); `state.md` 546a (all of it), 546 (parts 2, 5, 6, 8), 538 (late bats); `tools/lib/audit/r24arch/setfor.py`, `setfor2.py` and their `out/setfor*.txt` (the architect's tables: start by making them again); `tools/lib/audit/r24-07b2g1/` (`prepall.py`, `paper.py`, `foul46.py`, `judge46.py`, `cells46.py`, `miss46.py`, `fetchday.sh`, its recorder); in `js/core/pitch.js` the *when* error, `depthOf`, `front`, the miss, `hit.keep`; `SWING` in `js/core/tune.js`. Copy scripts, don't rewrite.

**What is known** (546a; MLB 2024 and 2025, fair and foul balls with a bat reading)
- Where the ball is met follows **how much slower the pitch is than that pitcher's own fastball**: one curve for every kind (about 1.1 inch a mph near his fastball, .6 farther down). With that held, the kinds differ by 1.4 inches or less; the pitch's own speed adds little. The count moves it 1 to 3 inches. The pitch before hardly does.
- Misses sit farther along the same line: late on fastballs (20.0 inches against 25.4 on contact), early on slow pitches (43.7 against 34.2).
- In ours the miss is decided first, from a *when* error that grows with the cube of the pitch's own speed; arm a then hangs a place by kind on it. Arm b's slopes by the pitch's own speed sent fouls to 52.4 and strikeouts to 23.2.
- Bat readings carry error ("about 4 degrees", 546: one argument). *Say for each finding whether it could be that error.*

**Part 1: MLB** (2024 and 2025 to fit, 2026 to read; never a middle alone: 10th, 25th, 50th, 75th, 90th percentile)
1. **What is he set for?** Try, each against the place in front: his fastball's average; his fastest pitch; the average speed of all he throws, weighted by how often; the same by count; by batter's side. Which leaves the kinds nearest together, and the least by the pitch's own speed? Steps, not lines. *A pitcher who throws few fastballs, or two fastballs 4 mph apart, tells the candidates apart: read those.*
2. **The curve's shape and spread:** the place by the gap, with its percentiles; does the spread widen with the gap? By height and inside. By the count (all twelve). By times through the order. By what came before (the last pitch; the last two). By the pitcher's mix (the share of fastballs).
3. **Misses, fouls and fair balls as one distribution:** for each step of the gap, the share missed, fouled and fair by the place in front (tenths of the place's range). Is one curve of "missed, by how far off the place was" enough for every kind, or does each kind keep its own? What is left for the pitch's movement and place?
4. **Which fouls:** of balls touched, how many are glanced back and how many pulled or pushed past a line, by the place in front and by the gap. *Say exactly how a foul's kind is told from MLB's files, and what can't be told.*
5. **Hitter to hitter:** MLB's hitters stand 3 inches apart in the place. Is that where they stand (the reading is from the batter's body) or when they swing? Split halves; against their direction and climb (across hitters those two go together at .03 in MLB); regulars against hitters with few swings.
6. **Seasons apart:** every main table on 2026.

**Part 2: ours** (seasons on 104 to 107 with the base, and with arm a; the recorder from `r24-07b2g1`)
7. The same tables for our game: the place by the gap at one speed; by kind with the gap held; by count; misses' place against contact's. **Where does ours part from MLB's, and by how much?**
8. **What the cube stands in for.** Our *when* error by the pitch's speed, and by the gap. On paper (MLB's pitches through our swing, no season): set the *when* error by the gap in place of the cube, one curve, and read misses by kind, fouls, strikeouts and the place by kind, speed and gap, all at once. *This is Door B's sandbox: does one point meet every gate of `07b2g1-bat-at-contact.md` and hold misses by kind? Show the nearest point if none does, and what stops it.*
9. **Fouls:** with the place right, how many more balls go foul past a line, and how many glanced back must go for the total to hold (546 part 5)? Is that MLB's split from point 4?

**Part 3: the door**
10. For each of the two failed tries: what missed, by how much, and why (*measured*, or say it is a guess).
11. **Is it the same wall?** Name the door (A, B or C) by the charter's own tests, and if B, the mechanism in one paragraph, with every number it would need and where each comes from. Count the numbers: fewer than arm a's 40?
12. What it would move outside the bat (strikeouts' and walks' spreads, misses by kind, fouls, exit speed among balls in play), each with a told size.
13. **Faults that cancel:** list them, and which a mend bares.

**Stop and ask** if MLB's files can't tell a foul's kind well enough for point 4, or if a table can't be told from reading error.

**Report** (section 547, in 546's style): the verdict and the door first; then Part 1's main table with its percentiles; ours beside it; the sandbox; what you aren't sure of; decisions (each "Claude's default"); checks (`gametest.js 1000 7` still `7aa3cff8`). Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
