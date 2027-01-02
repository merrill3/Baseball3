# 7b2g13 (757): the ruler for the bat's goal T. Plan, pushed before any count (Jan 2, 2027)
MLB alone fixes the rows, their errors, the pass rule and how often a right model passes. Ours is read last, after parts 1 to 3 are pushed. *Said now: the papers the brief had me read (755a, 752's table, the checker's `.out` files) print some of our rows beside MLB's, so I know today's game misses A, B and the fouls' speed; I set no row, hold, error or k by them.*

## Shared
- **Swings:** 755's reader (`lib755.py`): balls in play less bunts, fouls, misses; 2024 to 2026; Denver's home games out. Right-handed side and left-handed side of a hitter apart.
- **d** = bat speed less the hitter's own mean over all tracked swings of 50 mph up **in that season** (50 or more swings). 755 pooled the three seasons; I do so only in the proof. By season is what ours gives (each of our seasons is its own) and lets a year be tested alone.
- **Step** = d/2 rounded, -8 to +8, balls past 9 out.
- **Cells** = kind (3) x depth in 3 inches (14) x two strikes or not (2) x height sixth (6) x side third (3) = 1,512; the cuts are MLB's three years', fixed for everyone. **One mix for all steps** = MLB's touched balls of the three years.
- **Thin cells borrow, none is dropped:** at each step a cell with under 5 balls in any one of the three years or in the inputs' half takes the balls of the next wider group: side let go; height in thirds; height let go; strikes let go; depth in 6 inches; kind only. The choice is made once from MLB's counts (never from an outcome) and is then the same for years, halves, resamples and ours. I print how much of the mix sits at each width and what it leaves uneven (mean height, side, depth by step).
- **Unread fouls (no launch or speed), both ways:** way 1 = as recorded (A: of 100 touched, an unread foul is a foul and not one "25 up"; B, D: left out; C: of read fouls). Way 2 = they are like the read fouls of their own step and kind (their weight goes to those). C's squared-up share, way 2: none of them squared up.
- Ways: all; 2024; 2025; 2026; even; odd (the game's number); INPUT = even games of 2024 and 2025; JUDGED = all of 2026 and the odd games of 2024 and 2025.

## Rows (117)
- **A (36):** fair of 100 touched, 9 steps; fouls launched 25 up of 100 touched, 9 steps; both at -4, 0, +4 for each kind (18; the kind's own mix).
- **B (18):** the turn = launch less the bat's climb, less its cell's mean, widened by n/(n-1) for the mean's own error: SD, 9 steps; middle half's width, 9 steps.
- **C (17):** of 100 fouls with a speed and a tracked bat (50 mph up), squared up (exit speed at .8 or more of 1.23 x bat + .2116 x pitch); fouls' exit speed at the 25th, 50th, 75th, 90th in four launch classes (every read foul). As played, no holds.
- **D (36):** exit speed of touched balls with a reading, 4 quantiles x 9 steps, cells held.
- **E (13):** fair balls 95 mph up a game (both teams), 4 launch classes; fair balls' launch of 100 read, 9 classes. As played, tracked bat or not.
- **F (9):** touched balls, d not trimmed at 9. SD, 10th, 50th, 90th of d less its cell's mean; mph of d an inch of depth inside kind x strikes x height x side, depth 12 to 48 inches: all, inside third, fastballs 93 up; d and the bat's direction (toward pull +) inside the same cells: correlation, mph for 10 degrees.
- **Read, no gate:** misses of 100 swings a mph (|d| to 6) by kind and by depth in 6 inches.

## Error of a row
The larger of (i) the sampling error, from resampling whole games inside each year (400 draws), and (ii) the years' SD over root 3. For JUDGED, (i) is its own and (ii) is the full years'. A model's: the same from its seasons (root 4). A miss in errors: z = (model - MLB) / hypot(both errors). With two ways about unread fouls, a model with none unread is measured to the nearer way, and z = 0 between them.

## Inputs and judged rows: the rule
An **input** is a fitted summary on INPUT: for each kind of row in A, B, D (and C's squared-up share and median foul speed) the weighted straight line over the 9 steps: slope a mph and level at d = 0. F's inputs: the SD, mph an inch (all), mph for 10 degrees, on INPUT. E has none. A **judged** row is one of the 117 on JUDGED. No summary on JUDGED may size a candidate; no single step's value on INPUT may either. *F's judged rows repeat its inputs on other games: they test constants, not form. Said for each group in the report.*

## The pass rule (fixed here)
**In each group no more than k rows past two errors, and none past four; k = the smallest number a right model passes 9 times in 10.** All groups together: every group at once. If a right model passes that under 9 in 10, k is raised by one in the largest groups first, in the order A, D, B, C, E, F, until it is 9 in 10; both are reported.

**A right model, simulated (seed 757):** its truth is MLB's. MLB's side: one whole draw of JUDGED's rows (all rows from the same resampled games, so ties inside and across groups stay), plus each year's own drift. The drift's size is a row's years' variance less their sampling variance (0 if negative); its ties are the observed years' pattern (one random mix of the three year vectors, each row scaled to its own drift). The model's side: four seasons, each a whole draw of one MLB year's games, no drift. Errors are worked out from the drawn years and seasons as the rule would. 20,000 trials; also with the errors known, as a check.
Way 1 on both sides: a real candidate is measured to the nearer way, so these pass rates are a floor.

**Each MLB year against the other two:** z with the year's own sampling error, and for the other two the larger of their sampling error and half their gap; the year's own drift is taken as the larger of 0 and the other two's. *Not with the three years' spread: a year's distance from the other two can never pass 1.42 errors when its own distance is in the error, so that test would pass anything.* A strict read beside it: sampling errors alone.
**Does the rule catch a wrong model (MLB alone):** the same simulation with every row by step at half its slope about d = 0 (A, B, D): how often it passes. A read.

## Told (mine), and what would overturn each
1. k: A 4, B 2 or 3, C 3, D 5, E 2, F 2. Overturned by any more than one off: the rows' ties are stronger than I think.
2. All groups at once with those k: 60 to 80 of 100, so raises are needed in three groups or more (the architect told one in the two largest).
3. Every year passes A, B, E; the likeliest to fail is a year in C or D (exit speed's small sampling errors), by rows past two and not past four. Overturned by a failure in A or B.
4. Years' spread and not sampling sets the error in over half of D, C and E and under a third of A and B.
5. INPUT and JUDGED agree: under 8 of 100 rows past two errors apart.
6. With height and side held at all nine steps the turn's SD falls smoothly to +4 and no further.
7. A half-slope model passes A or D under 1 time in 20.
