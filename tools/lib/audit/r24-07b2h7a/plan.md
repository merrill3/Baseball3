# 7b2h7a: the plan (written before part 1's rows are read; only the brief's and 617's printed tables are known)
Paper, MLB's own balls through the game's flight; nothing in `js/`; NO VERDICT. Ball: `g4.json` through `r24-07b2h6/fly.js`.

**0. Proof** (`proof.py`): `pulled.py` run from my folder into my `out/`, compared with the committed `pulled.csv` cell by cell; the brief's two rows printed. Then my own bench (`fly7.js`: the flight's air part copied from `flight()`, with five knobs the game hasn't got: lift without the turn, the two powers, a fall of backspin with the starting direction, a and b by ball) must land each ball where `fly.js` does.

**1. Homers and balls in play** (`part1.py`). Cells: six directions (-45 -30 -15 0 15 30 45), launch 25-29, 30-34, 35-39, 40-49, 95 mph up, no Denver. Gap = ours less MLB's feet, mean (clipped 90) and median, error, count, homer share.
- **A trap, seen before reading:** at one speed and launch the homer is the ball that happened to carry. So the raw gap must be short for homers and long for balls in play even in a perfect flight. **The made world** takes that out: our own balls (other draws) stand in for MLB's, homers by our fences; the same reading on it is what choosing by outcome does alone. *Read: observed less made world.* Six worlds.
- 602's `homer.py` by side (two lines, two gaps, center), park against park at a like ball, with its made world (nothing put in; +4 ft put in) by side to say if it can see it.
- Survivors: for each hang cell, of all such balls: homers, off the wall, on Savant's list at the wall, not listed, kept. Ours on the same kept balls, feet and seconds, each less its made world.

**2. What the balls ask** (`part2.py`). Cell by cell: a (on drag), b (on lift alone; the sideways turn stays). Two equations: mean feet gap of all balls in the cell = 0; seconds at like distance on the kept balls, less the made world's, = 0. Sensitivities from the cell's own balls flown at drag +2 %, lift +4 %; then flown once more at the answer. Errors from the balls' own scatter. Speed 88 to 95 and 95 up; a cell needs 60 timed balls, else it's left empty. By year, by hand. *The level of b also holds any error in the pitch's time, the same in all cells: only sides are compared.*

**3. The refit** (`part3.py`). Fitted on even games of 2024 and 2026 (2025's ball is another: shown beside, as 617). Free, with ranges: `bend.m` .3 to 2.2; `bend.drag` .2 to 1.2; `bend.at` -15 to 25; `bend.k` .2 to 1.2; fall of backspin -.6 to .6 a degree, its center -30 to 30; drag x .88 to 1.12; lift x .75 to 1.25; then also the drag's power .125 to .45. Rows, each over its gate: feet by 9 launches (3), seconds by 9 (.05), five sides (1.5), hang by five sides (.05), feet by six sides x five launches (3), seconds by six sides x three launches (.1), feet by 5 launches x 6 speeds (3). Small steps, flown for real each time; a weak pull toward today (a quarter gate at a full range).
- **Gates** read on odd games, each year and 2024 with 2026: feet and seconds by launch and the five sides as 617. *Mine, as 617 set none:* by exit speed every cell within 3 ft; homers of 100 fair at the same ball within .15; half-out distance, ours less MLB's, mean within 2 ft and no slice past 5; hang by side within .05. Beside today and 617's steeper drag (.2814, x .9424, lift x .9089).
- Homers and fences read by `fly.js` in a scratch copy with `dragpower.patch`; the fall of backspin goes in by the climb each ball carries.

**4. Believable:** coefficients from the formula (Cd = D / K, Cl = L / K, K = air x area / 2 mass); pairs that trade: correlations of the fit's errors, and each constant held at today's while the rest refit.

**Told (mine)**
1. Raw, homers and balls in play differ by 10 ft or more in the pulled row; less the made world, within 3 ft (7 in 10).
2. 602's test by side sees no homer effect past 2 errors on the pull side (7 in 10).
3. MLB asks less drag at the pull line than in center, 3 percent or more (7 in 10), and less lift at the other line, 5 percent or more (6 in 10).
4. The refit wants `m` under 1.1 (6 in 10) and brings the pull line within 3 ft, not 1.5, on 2024 and 2026 (5 in 10).
5. Not every gate at once, with or without the power (8 in 10).
6. `k` and `m` trade, and the fall with its center and the lift (8 in 10).

**Added after rows were seen (Jan 1, 2027):** (1) feet and seconds are averaged over six deals of our draws (one deal moves a cell .6 to .8 ft: `proof2.py`). (2) The first refits, and every read of them, are void: `fly.js` aims by a fixed .9 of the miss, which does not settle when the turn is much larger than today. The aim now goes by the last two tries (`aimed.py`); all refits run again. (3) One refit not in the brief: `turnkept`, where the sideways turn is .72 of what `k` gives, so a larger `k` does not also hook the ball farther. Kept apart from the named-constants refit.
