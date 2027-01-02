# 7b2g12 (755): the slow swing's ball. The plan, written before any count
Measuring only: no fit, no lever, no cause named beyond what a table shows. Ours: `joined3`, seasons 631 to 634, 752's recorder. MLB: Savant's balls in play, fouls and misses, 2024 to 2026, Colorado out, bunts out (752's lists). The same code reads both sides.

## The swing, both sides
- **Bat speed over own mean (d):** the swing's bat speed less the hitter's mean (by batting side; ours by season too) over all his tracked swings, missed ones in, as 752: 50 mph up, hitters with 50 or more. Where 752's cut at 10 mph either way is used it is said (slopes: within 6).
- **Kinds:** fastballs (FF SI FC), breaking, off-speed (CH FS FO SC). **Depth:** inches in front of the batter's middle where it is met, steps of 3 from 12 to 48 and two open ends (14). **Place:** 3-inch grid (.25 ft). **Direction (`ad`):** plus is the pull side, as 734; MLB's is used in bands only.
- **Launch** is rounded on both sides; the turn is launch less the bat's climb (`attack_angle`).
- **Our misses** have no recorded direction. It is made by the engine's own line (`SWING.bat`) from the recorded place on its timing, plus the hitter's own lean (the mean of what is left on his touched balls) and a draw with the line's own spread (3.1). Checked first on touched balls, where it is recorded.

## Part 0. Proof
752's own part 0 and its table 1 (MLB 25.4, 38.1, 36.5; ours 25.0, 38.3, 36.8), the checksums, and 752a's same-pitch slopes (fastballs +1.27, -2.30, +1.03; ours +1.95, -1.36, -.58) out of MY reader. Any row off: stop, message.

## Part 1. The spread of d
- **Touched:** cells kind x depth step x strikes (under two, two). Inside a cell the SD and the 10th, 25th, 50th, 75th, 90th percentile of d less the cell's mean; cells put together with ONE mix for both sides (the mean of the two sides' shares; cells with 100 balls on both sides). No cut at 10 mph. **All swings:** cells kind x speed class x place; 30 swings on both sides.
- The same by kind, and by depth step.
- **Ours** as recorded, then with a normal tracker error of 1.0 and of 1.5 mph added (own means taken again). **"Wider" means** the SD of ours with noise over MLB's SD, less 1; also by p90 less p10 (tails don't rule it).
- **MLB both ways about what isn't read:** (a) left out; (b) each untracked swing given the d of a random tracked swing of the same hitter-blind group (result, kind, strikes, exit speed in fives); and the floor of 50 mph against none (both sides).
- One line: is ours wider, by how many of 100, and where.

## Part 2. What kind of ball
- Touched balls, |d| to 9, nine steps of 2 mph centred on -8 to +8. Cells kind x depth x strikes (84). **The one mix:** MLB's touched balls in those cells, all steps together; a step's cell needs 5 balls, and the share of the mix each step covers is printed.
- Of 100 touched: fair; foul under -20, -20 to 25, 25 to 50, 50 up, no reading (its own class). The fair share also with unread balls left out. Ours also by kind of foul: glanced (route 1), backward (2), beaten down (3), by the lines (4, 5).
- **By direction:** five bands, edges -20, -7, 7, 20 degrees on both sides (a band, not a level); cells inside a band the same, MLB's mix in the band. Because MLB's level isn't trusted, the fair share is run again on each side's own fifths.
- **Launch:** weighted 10th to 90th percentile, fair balls, and all read balls. **The turn:** mean, SD, 10th, 50th, 90th, all read balls; and in each band. Flat or not is judged on the SD at +4 over the SD at -4.
- **Fair share's slope a mph, |d| to 6:** raw; same cells of depth, kind and strikes; the same plus the five bands. For all, by kind, and for the reader's one cell (fastballs, heart of the zone, under two strikes: MLB 3.01, 1.70, 1.69; ours .44, -.15), which is a check on my reader.
- TRAP kept: no cut on launch in any row with fouls.

## Part 3. The miss price
- Points of misses of 100 swings a mph, slope inside cells; fastballs, slow pitches together (and breaking, off-speed apart).
- **(i) 529's holds:** nine bands of direction x pitch type x strikes x 49 places, d from -8 to 5, d taken against the usual at the type, strikes and place. **(ii) 752's holds:** speed class x 3-inch grid x full count, |d| to 6, d against the plain own mean. **The ladder from one to the other, one hold at a time, in both orders' ends:** + direction; places; range; what d is taken against. (iii) With 529's holds and with 752's: by direction band (seven, 529's), height third (MLB's thirds), fastball speed class.

## By season, errors
Every table again for 2024, 2025, 2026 apart, with the largest gap of one year from another; ours by seed the same way. Errors: MLB the larger of batters as clusters and the years' spread; ours the four seasons'.

## Told beforehand (mine), with what would overturn each
1. Ours with 1.0 to 1.5 mph added is wider than MLB by 12 to 22 of 100 on touched balls, most on slow pitches. *Overturned under 5 or if the sign turns between 1.0 and 1.5.* (3 in 5)
2. All swings: wider by less than on touched balls. *Overturned if more.* (1 in 2)
3. MLB's extra slow-swing fouls are 25 up in every direction band, not one; the other-way band holds under half of them. *Overturned if that band holds 60 of 100.* (1 in 2)
4. The turn's SD is flat in both, within 10 of 100 from -4 to +4; its MEAN falls with bat speed in MLB and not in ours. *Overturned by a fall of a quarter in the SD, or a mean flat within 1 degree.* (3 in 5)
5. Holding direction is most of 529's gap over 752: with direction added to 752's holds MLB's fastball price is over 2.0. *Overturned if it stays under 1.7.* (3 in 5)
The architect's three are in the brief and are scored as written there.

**Added before any MLB row was seen** (after trying the readers on our own swings): part 1 also takes MLB's own mean by season, as ours is, since a hitter's drift from year to year would widen MLB's.
