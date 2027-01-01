# 7b2f43 (712): who has the ball on a chop. Written and pushed before any row was read
**Balls:** fair, launch under 9.5 (MLB's whole degrees: 9 and under), no bunts, the high parks out. Ours: `t14`, 631 to 634. Man: who had it in play (MLB: the official location).
**Pooled bands:** launch under -35; -35 to -10; -10 to 9.5. By exit speed under 60; 60 to 85; 85 up (nine cells). Strips, degrees from the middle, + to first: under -27; -27 to -9; -9 to 9; 9 to 27; over 27.
**MLB's mix:** ours weighted to MLB's counts by 5 degrees of launch and 5 mph. **Direction's part:** weighted again so that in each pooled cell the five strips have MLB's shares. What that takes off a man's gap is the bat's part. Ours is the ball's own line at 55 ft; MLB's a written place drawn toward the man.
**Errors:** the larger of counting and the years' (seasons') spread. A cell counts as shown only past two errors AND past 3.4 (the null pair's luck).

## The lever table (read from `hop`, `flight`, `firstStop`, `after`, `defense`, all whole)
| lever | the one measure that pins it | where it acts |
|---|---|---|
| `keep` a, b: the forward speed the first bounce leaves is times 1 - r (a + b (speed - 60) / 20), speed held at 40 to 85, the cut 0 to .6; r goes 0 to 1 from -20 to -35 degrees | the median pick-up feet, all infielders and the battery, launch under -35: under 60 mph, and 60 to 85 (two rows, two numbers) | `hop()`, called at every bounce in `flight()`; the first one only, after friction, push and loss, before the spin is set |
| `C` c: the catcher's first step this much sooner, times r; his reaction never under 0 | the catcher's share of balls under -35, all speeds | `firstStop()`: the seconds he needs. `BALL.after` can't do it (only ever later). He is barred past 40 ft whatever c is |
| `yield` y: the pitcher's arrival counted y seconds later (below 0: sooner) against every man, launch under -10 | a race row: the pitcher's share of the balls he, first or third had, launch -35 to -10, all speeds | `firstStop()`'s comparison of arrivals; `BALL.way.yield` is there, off in `t14`. Today the first man there has it |
No row pins two levers. Feet and the catcher's share each move with the other's lever, so all four numbers are fitted at once: four rows, four numbers.
**Read, unfitted:** every other cell of part 0; the 10th and 90th feet; the pitcher's balls; clean outs and infield hits (his margin at first, held clean) for pitcher and corners; 85 up.
**Method:** each ball of `t14` under -10 is asked again at a grid of kept share, start and yield; between grid points a ball is a mix of its neighbours. A lever at the end of its grid is reported as not pinned. First: the replay at no lever must give back who met it in play.
**If a row can't be met:** say so; no cell is corrected.

## Told beforehand (mine)
1. Direction's part removes under a fifth of the pitcher's surplus (7 in 10). 2. The catcher's start ends at its limit without reaching his pin (6 in 10). 3. With all fitted, the pitcher is over MLB by more than 3 of 100 under -35 and 60 mph (6 in 10). 4. The yield comes out under .15 s either way (1 in 2). 5. 85 up moves under 1 of 100 for every man (4 in 5). 6. The 90th of the pick-up feet under -35 stays over 5 ft too long after the fit (1 in 2).

## Changed before any row was read (the architect's answers, Jan 1, 2027)
The yield is **not fitted**: three numbers (a, b, c) on three rows (feet, feet, the catcher's share). After the fit, one read with the yield at -.3 s (the pitcher taking), to show which rows it can move that the others can't. My told line 4 falls. Added: MLB's catchers' feet (share past 40 ft, the 90th; under 2 of 100: the bar is left alone), and a table of how far each pin moves for a step of each lever, at the fit: if two columns are nearly alike, the levers can't be told apart.
