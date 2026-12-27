# Step 7b2h: the spin by direction (paper now, in a scratch copy; the build waits for the architect's go)

**One goal:** a ball of a given speed and launch carries as far as MLB's **in every direction**, and turns sideways by a size MLB's carry and the published flight both allow. Today our backspin is the same whichever way the ball goes; MLB's falls toward the pull side (542b). Report in `state.md` section 545. Branch `claude/r24-07b2h`. Opus, medium. **Another session is building in `js/core/ball.js`: until the architect says go, you change no `js/` in the repository; fit and play in a scratch copy.**

**Always on:** `tools/lib/audit/r24-07b2a2/arms/i.json` (the base).

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 542b, 537c, 537b, 537a, 537 (its judged table), 515 and 515a (how the flight was fitted, and on what); `docs/overhaul/r24/gemini/side-turn.md` (the answer at its end); `tools/lib/audit/r24arch/` (`sideturn.js`, `sideturn.py`, `out/sideturn-*.txt`, `flightlaw.js`, `flightlaw.py`, `carry.js`, `carry.py`, `carrytest.py`, `joint.py`); `tools/lib/audit/r24-07b2d/` (`judge.sh`, `fit.py`, `spread*.py`, `hr.py`, `plan.md`); in `js/core/ball.js` `flight`; `BALL.bend`, `BALL.share`, `BALL.low` and `SWING.steer` (its `air` map and `turn` table: where a ball starts is fitted from where it lands, through the turn). Copy scripts, don't rewrite.

**Not yours:** exit speed and launch off the bat, which balls stay fair, the fielders, the ground (after the first bounce). Montreal's park and Denver stay out of every fit.

**What is known** (542b; `sideturn.js` plays Nathan's published flight beside ours)
- MLB's carry less the same launch's carry to center, 95 to 101 mph, by where the ball landed (opposite line to pull line): at 10 to 14 degrees -4 … 0 … -39; at 35 to 40: -16 … 0 … +5. Ours: -22 … 0 … -13 and -23 … 0 … -10. **MLB's map turns over with launch; ours can't.**
- On shape, all seven launch bands: ours 12.2 ft off (rms); Nathan's flight with backspin falling 21 rpm a degree toward the pull side and .65 of his sidespin, 4.4 (2026: 5.7). Level backspin: 12.6 at best.
- The side turn at 98 mph, 28 degrees, started 35 pulled, 25 opposite, dead center: ours 83, 99, 44 ft; Nathan's 86, 85, 40; the best fit to MLB's carry 72, 70, 27.
- *Those fits used mean balls. Balls scatter, and MLB's are sorted by where they landed: do it with the scatter on both sides.*

**Part 1, paper** (MLB 2024 and 2025 to fit, 2026 to read; whole spreads, never a mean alone)
1. **The map, whole:** carry by where it landed (steps of 10 degrees), by launch (seven bands from 10 to 40), by exit speed (88 to 95, 95 to 101, 101 up) and by batter's side; in each cell the 10th, 50th and 90th percentile, not only the mean; MLB beside ours with our balls' own scatter. Roofed parks apart from open ones once (537b: the day's air).
2. **What is it tied to?** At the same landing direction, speed and launch, does MLB's carry also move with the bat's direction, how far in front the ball was met, the pitch's kind or the batter's side? *If the backspin hangs on how the ball was met and not on where it goes, say so: 7b2g builds on it.*
3. **A chosen few?** Do pull hitters and opposite-field hitters show the same map, and regulars against hitters with few balls?
4. **The fit, in our own law:** one new term (backspin by the ball's direction from its neutral point), and `BALL.bend`'s other numbers fitted again with it if they must move. Then `SWING.steer`'s `air` map and `turn` table again, since a start is read from a landing through the turn. Say which earlier fits rested on the old turn.
5. **The turn's size** at the standard balls, beside Nathan's and the best fit's. If MLB's carry and his flight disagree, say what each would do to where balls land.
6. **Faults that cancel:** too much turn to the opposite field against starts fitted too near the middle; low liners' carry by side against the outfielders' spots and hits on liners; center too long against the pull line too short on high flies. What does the mend bare?
7. Write the told numbers for **every** row of Part 3 before the fit is final, and name the rows you expect to fail. **Then stop and message the architect.**

**Part 2, the build** (after the go): behind levers, off by default; with them off the game is unchanged (checksum `7aa3cff8`).

**Part 3, seasons.** Tries on 104 to 107, two at most. Judge once on **441 to 444**, beside the base and today's game on the same seeds.

| Row | Base | Passes at |
|---|---|---|
| Carry's shape by landing direction, seven launch bands, 95 to 101 mph (`sideturn.py`'s reading, with scatter) | 12.2 ft off | 5 or under; no cell past 10 |
| ... 88 to 95 and 101 up; each batter's side | read | 6 or under |
| Carry to center by launch (the level) | within 9 | within 4 |
| Carry's spread within a cell (10th to 90th percentile) by launch | 537's rows | no worse than the base |
| Where fair balls above 10 degrees land, by direction, six steps; hard flies past 30 degrees opposite | 2.4; 8.6 of 100 (MLB 4.8) | 2.4 or under; nearer MLB |
| A homer by speed, launch and direction (537's curve, `r24-07b2d/judge.sh`) | 537's rows | no row worse by more than its error |
| The side turn at the three standard balls | 83, 99, 44 ft | inside 65 to 90 at the lines, 25 to 42 at center |
| Fouls, strikeouts, walks; exit speed's wrong place; low balls by direction (`r24-07b2a2/rows.py`) | 51.4, 22.4, 8.3; 1.0; 4.0 and 3.4 | as the base, within the error |
| `whole.py`; `hitspread.py` | 1.3 | 1.5 or under; no worse |
| *Read, with told numbers:* hits on liners by side of the field; doubles; homers by field (pull, center, opposite); runs | | *read* |

Runs and homers are checks, not targets. Tune nothing toward them.

**Stop and ask** if the map can't be met without touching exit speed or launch; if roofed and open parks ask for different fits; or if anything is off and you can't show why.

**Report** (section 545, in 542's style): the verdict first; the judged table with every row; the paper; the fit; told and got; faults bared; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer after Part 1, and again when done.
