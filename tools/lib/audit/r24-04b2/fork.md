# R2.4 step 4b2, first half: the plan, written before any result

*From `docs/overhaul/r24/04b2-aim.md`. MLB only, plus arithmetic on the engine's own aim and scatter code. No engine season is played. `js/` stays unchanged. Seen before this was written: 454's and 459's tables, 476's trial and its by-pitch card, and the aim code.*

## 1. MLB's cells (`mlb.py`, fresh code from the raw columns)
- **Data:** the pitch cache, 2021-26, hashes checked. Eight types (KC and SV are CU, FO is FS). Side: `stand` against `p_throws`.
- **80 cells:** type x side x count group, 454's groups: ahead (0-1), even (0-0, 1-1), behind (1-0, 2-0, 2-1, 3-1), two strikes (3-2 with them), 3-0.
- **Place:** inches to the pitcher's arm side. **Height:** 0 at the batter's `sz_bot`, 1 at `sz_top`; in inches with MLB's mean zone height.
- **Bands** from plate_x, plate_z, sz_top, sz_bot, not from the cache's own column: the 17-inch plate and the recorded zone, padded by the ball's radius; heart, shadow in, shadow out, chase, waste at 0.67, 1, 1.33, 2. Zone % is the first two.
- **Behind by type** (target 5): **more balls than strikes, 3-0 and 3-2 with them.** That is the group in which R2.3 stopped at 51.7 to 54.3 against 57.28. 454's narrower "behind" is printed beside it.
- **Intervals:** 1,000 draws of pitchers.

## 2. Seasons (the map's rule 7)
- **2026 first,** against 2024-25, weighted by pitches over the cells: it agrees if the signed difference is at most 0.25 in (or 0.5 points) and the plain one at most 0.5 in (or 1.0 point). If not, it is left out of that number everywhere. Read again with each batter's own 2021-25 zone, to say why.
- **Each cell's number:** steady if 2021-23 and the late seasons differ by at most 2 standard errors or 0.5 in (0.5 points), and there is no trend (over 1 in or 1 point across the seasons with t over 2). Steady: every season not left out. Else the late ones.

## 3. Compared with 454
Each cell's place, height, chase and waste on 2024-26, mine less 454's. Over 0.05 in or 0.1 points anywhere is explained before going on.

## 4. Aim from landing (`scatter.js`, `aim.py`)
- Landing = aim + scatter. The scatter is normal, centred, the same on both axes and for every type. So **the mean aim is the mean landing,** and only the spread of aims has to be worked out.
- **The engine's scatter:** each pitcher's `commandSd` in generated leagues, by role, with fade and the wild miss. No game is played.
- **`scatter.js` calls the engine's own `B3.manager.cpu.pitch` and adds the scatter,** for made-up moments, and is first checked against 459's stored cells: within 0.3 in and 1 point on the weighted mean, or it isn't used.
- **Can't be reached for scatter alone:** a cell where no spread of aims at all, blurred by our scatter, has MLB's mean place, mean height, zone %, and chase and waste together (a linear program). The lowest possible miss is printed for each cell.
- **Then under the allowed code only:** the same cells with the aim patch's own shapes, fitted by the same arithmetic.

## 5. The question that decides "is this the fifth run?"
R2.3's builds landed 54 % of the pitches they aimed in the zone, today's engine 76 %. **If the new aim keeps that share within 3 points of today's behind in the count, and the zone table stays under its cap (0.98) in every cell behind, it isn't the same failure.** If not, it is, and 478 says so.

## 6. Limits set here
- **Target 5:** each type's band = the larger of 1.0 point and 2 x the standard deviation of (MLB's season-to-season wobble, trend taken out, and the engine's noise for the mean of 12 seasons, together).
- **Target 7** as the brief says it; if the arithmetic shows that its wording can't be passed by a good build, 478 says so and gives a second reading for the architect. The brief's isn't changed here.
- 1 to 3 are 459's limits and aren't touched.

## 7. Predictions
- MLB's cells equal 454's to the rounding. 2026 agrees for place and not for height.
- Every cell can be reached with free aims. With the allowed shapes, the hardest are sweepers and cutters to the same side behind in the count: they need a mean of 5 inches to the glove side while most pitches are aimed in the zone.
- The share of zone aims that land in the zone stays within 2 points of today's.
- Cutters' ground balls are the tight line of target 7: today's are 0.3 points from MLB's, and cutters have to be aimed higher.

## Amendment 1, after `mlb.py`'s and the free program's first output
**Thin cells** (under 500 pitches in the late seasons; 12 of the 80, all on 3-0) use every season not left out, whatever the test says. No cell with pitches to speak of moves. **It didn't clear what prompted it:** two cells (sweepers and splitters to the other side on 3-0) still can't be met, because 56 and 61 pitches in five years give shares no spread of throws would (39 % just off the edge). They are 0.01 % of pitches.

## Amendment 2, after the first fits and `ground.py`'s first run
- **A fourth family.** The rule began with three families of types (fastballs, breaking, off-speed). It read 0.91 in on place, near the limit, with sinkers the worst. Sinkers got a family of their own: 0.78 in. That is a choice made after seeing a result, so it was read again on two leagues the fit never saw (108, 109): 0.79 in.
- **Ground balls:** the first run took them from the recorded batted-ball type, up to 2.1 points off the by-pitch card. It now uses the card's own definition (under 10 degrees, no bunts) and equals the card. Only that output counts.
- **Target 5's noise for sweepers:** the stored seasons have none, so sweepers take the largest of the other types' spreads. It doesn't matter: the 1.0 floor sets their band.
