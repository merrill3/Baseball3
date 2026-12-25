# R2.4 step 4b15, first half: which way the ball goes, measured (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3; Claude's default. It measures, fits in loose leagues and plans the build. Nothing goes into `js/`.*

**The question:** what sends MLB's balls where they go, can our swing do the same, and what does that do to hits, doubles, fouls and strikeouts?

**Starts from:** `n11` (`tools/lib/audit/r24-04b21b/arms/n11.json`; 505, part 10 has the commands; its sums for 489 to 504 are in `r24-04b21b/out/seasons`). **Read:** 505, 505a, 496f, 496o, 496q, 496w, 498 parts 2 and 5, 502b, 502c, 298, the debt list in `map.md`.

## What the architect already measured (`r24arch/out/`: `direction-w2.txt`, `dirfit.txt`, `direction-trials.txt`)
**1. In MLB four things send a ball toward the pull side** (2025, balls with bat tracking; together they explain 44 % of it, with place and pitch speed 48 %):

| | Size, degrees |
|---|---|
| The bat's direction at contact (`attack_direction`; it follows how far out front the ball is met, r .66) | .9 a degree; 1.4 for balls hit at 10 to 50 degrees, .8 at -20 to 0, .1 on choppers |
| **Launch: the higher, the more to the other side** | about -.5 a degree |
| Exit speed | +4 for each 10 mph |
| Place, and what is left of pitch speed | +11 to 15 a foot toward the batter; -.5 a mph |

**2. Ours has hardly any launch part, a third of the place part, and too much pitch speed on the ground:**

| Mean pull direction | MLB | `n11` | `d3` |
|---|---|---|---|
| Launch -20 to -5; 5 to 10; 25 to 32; 50 and up | 17; 11; 1; -13 | 0; 3; 3; -2 | 9; 6; 0; -9 |
| Grounders at 90 to 100 mph | 15 | -2 | 6 |
| Grounders, pitch far outside to far inside | 6 to 21 | 1 to 5 | -2 to 24 |
| Grounders, pitch at 80 to 86 and 92 to 96 mph | 20, 11 | 11, -6 | 13, 4 |
| Flies at 75 to 90 and at 100+ mph | -7, 11 | -2, 8 | -7, 2 |

**3. The levers reach.** `d3` is `n11` with `SWING.sprayAng` .38 (it is 0 today), `insidePull` 40 (19.4) and `depthPull` x .6: guessed numbers, one season (104). Hits on grounders fell from .279 to .266 (MLB .269), flies' .243 to .237, doubles 1.565 to 1.601, homers 1.137 to 1.147, **strikeouts 22.1 to 20.8 %** (fouls 18.1 to 17.1 % of pitches; `d2`, without the last, 23.6 % and 19.5 %). **Why:** direction also decides which balls go foul, so every change of it moves fouls and strikeouts. One season's noise is about .4 points of strikeouts and .05 doubles.

**Missing altogether:** exit speed's own part. `d3` pulls soft and hard flies alike.

## Do (branch `claude/r24-04b15m-1`, report **506**)
1. **MLB's table, checked by you** from the raw data: direction by launch, exit speed, place, pitch speed and type; whole spreads, not only means (the 10th, 50th and 90th), and which of the four parts each hitter carries as his own habit. Years: by map.md 2.7. *A caution:* MLB's direction is where a ball was fielded, so it holds some curve; and only fair balls are seen, on both sides.
2. **Fit ours** in loose leagues (901 to 999): the three levers above, one new part for exit speed (one or two numbers, from the cause: a ball met square goes where the bat points, a mishit doesn't), and the spread. **Fewest numbers wins.** Fouls are held by their own levers in the same fit: fouls by count and the side fouled, strikeouts, swings and misses unchanged.
3. **What it does to hits:** split each change into the balls and the field, as 498 does. Doubles by line, hits on grounders at 75 to 100 mph, soft flies, double plays, 95+ in the air for steep swings, homers by type. If outfielders or infielders stand wrong for the new balls, say where MLB's stand and what it would take.
4. **`pathPull`** (1.94 a SD; MLB's older fit 3.88): halved by the owner's choice (298). Show what it reads against MLB once the launch part is in, and whether it still needs changing. **Don't change it;** it goes to the owner.
5. **Plan the build:** gates (at most eight, each with MLB's number, what it trades against and the later step; none looser than `rule2-1.json`, or name who closes the rest), levers, odds, and what 4b18 (the slice, sideways curve, real fair and foul rules) has to come before or with. Rehearse every gate and the 490 pitch lines on loose leagues.

**Guards while fitting:** 505's gates; four-seamers missed at the bottom not above 12.3 %; one SD of Swing Path in paired games; doubles' stop 1.65, BABIP's .300; all strikeouts within .3 of `n11` in pairs.

**Seasons:** loose leagues, and 489 to 496 for at most two settings beside `n11`, expected numbers first. 104 to 106 only side by side. No new seeds. 353 to 400, 425 to 472 and everything from 505 up stay unplayed.

**The report opens with** `wide.py`'s table and the big test's rehearsal, if a setting was played. List your defaults and what isn't verified. No model names in files. Commit and push after every part. If two targets can't both hold, write to the architect early, with what each choice costs.
