# R2.4 step 2, part 2 (the engine beside MLB): parts, fork and limits, copied before any engine number

Copied from `docs/overhaul/r24/02b-mix-engine.md`. Committed before any season was played.

**The question.** How far is our engine from step 2's tables, and what happens to the rest of the game if pitches are chosen MLB's way?

## Parts
1. **The engine's own tables,** made by the same scripts as MLB's (`r24-02/lib.py` and the parts), from six salted seasons (seeds 104 to 109): sizes, ownership by role and hand, pairs; use by side x count for owners; runners in scoring position, times through the order, the pitch before; aim by type x side x count group. First prove on one season that every column has MLB's sign and unit (side, arm side +, height in the zone), and that the engine's league numbers match its own season report.
2. **The gap,** ranked by how much of the league's pitches it touches: the ten largest for arsenals, choice and aim.
3. **A trial of step 4 in scratch** (not shipped): the manager's weight for a pitch x MLB's table (side x count), the present count rules (behind, put-away) taken out where the table covers them, `use` refitted so each type's league use holds. Six seasons beside the head's: the platoon edge of hitters and of pitchers (wOBA, same against opposite hand, beside MLB's 2024-26), runs, K, BB, HR, whiffs by type, the season's time. With and without the scoring-position rule (-4.4 points of fastballs with side and count held).
4. **Levers:** for each of the ten gaps, the setting that exists today, or "none", with the list of tables searched (`tune.js` `TYPE`, `CPU.pitch`, `GEN`).

## The fork for aim (set now, before any engine number)
With the engine's and MLB's 80 cells compared, each weighted by its pitches: **step 4b goes into R** if the mean miss in place or height is over 1.0 in, or the mean miss in the chase-and-waste share is over 2 points. Otherwise aim is closed as good enough and the numbers are kept. *Mean place is aim and miss together on both sides.*

## Gates
`js/` unchanged; `test.js` passes; every table re-made from committed scripts; the head's seasons identical in league line to a plain run of the same seeds and salts.

## Limits to say
Steps 3's bigger arsenals will change the choice table's effect: read here for direction and size, not as step 4's final numbers. MLB's 2026 zone is recorded lower at the top (454), so heights are compared on 2024-25 and on 2026 apart.

**Prediction (the architect):** the largest choice gaps are changeups by side and sinkers by count; the platoon edge grows by a tenth to a third; aim is off mostly for breaking balls low, and 4b goes in.

## How the open points are read (Claude's defaults, set before any engine number)
1. **Seasons:** seeds 104 to 109, `SALT=<seed>-` on a scratch copy (`r24a2/salted.sh`), one whole regular season each. Head and trial on the same seeds and salts.
2. **The same scripts:** the engine's seasons are written in the MLB cache's columns (`engine.js`), prepared by `r24-02/prep.py`, and given the years 2021 to 2026 (seed 104 = 2021 ... 109 = 2026) so that `parts13.py`, `part4.py` and `part5.py` run unchanged. The engine's tables are their **`2021-26`** column (all six seasons); their other columns and their "holds still" sorting mean nothing for the engine. Pitcher and batter numbers are made distinct by seed. Step 2's part 2 (the shape models) isn't in this packet's list and isn't run.
3. **MLB's side:** `r24-02/out/`, the `2024-26` column (moving numbers' rule; step 2's ruling for arsenals). Heights and zone shares also as 2024-25 and 2026 apart.
4. **The aim fork:** 80 cells (type x side x count group), MLB's 2024-26 means against the engine's. "Place" = the mean of x (inches, arm side +), "height" = the mean of h (zone units, put into inches with MLB's mean zone height in `part5.json`); "mean miss" = the mean of the absolute cell misses **weighted by MLB's pitches in the cell** (the engine's weights printed beside). Chase-and-waste = chase + waste share, absolute miss in points. **4b goes in** if place > 1.0 in, or height > 1.0 in, or chase-and-waste > 2 points. Height and chase-and-waste are computed on 2024-26, on 2024-25 and on 2026; if these disagree about the fork, that is reported and the stricter reading (4b goes in) holds. Cells the engine never or rarely throws (under 500 pitches) are kept in the weighted mean and counted.
5. **Gaps ranked by pitches touched:** arsenals: |ownership gap| x the engine's mean use among owners x the role's share of pitches. Choice: |engine's cell ratio less MLB's| x the engine's owners' mean season use x the owners' cell's share of the engine's pitches. Aim: the cell's share of MLB's pitches x the largest of |dx| / 1 in, |dh| / 1 in, |chase-and-waste| / 2 points, counted when that is over 1. Ten of each.
6. **Platoon edge:** wOBA from the plate appearance's event with one set of weights for MLB and the engine. Hitters: a batter's wOBA against the opposite hand less against the same, switch hitters left out. Pitchers: wOBA allowed to the same hand less to the opposite (switch hitters count as the hand they bat from). MLB 2024-26.
7. **The trial's weights:** `part4.json`'s 2024-26 table cell ratio (side x count) for all eight types; `behind` and `putAway` removed (the table covers every count). A cell under 500 pitches takes the added rule's value (side factor x count factor). `use` refitted until each type's league use is the head's within 0.3 points.
8. **The scoring-position rule:** fastballs' (FF SI FC) weight x f with a runner on second or third, f chosen so that `part4.py`'s measured contrast is -4.4 points.
