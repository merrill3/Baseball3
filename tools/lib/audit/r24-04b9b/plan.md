# 4b9b, misses and fouls by height and pitch type: method and expectations, written before any answer of mine

*Dec 24, 2026 (UTC). Brief: `docs/overhaul/r24/04b9b-height.md`. Known to me when I wrote this: 490 to 491a, 4b9's `part1.md`, the second reader's table by five height bands (`reader/out/typeplace.txt`) and its `tilt.txt`, and `js/core/pitch.js`. No pitch counted and no season played by me.*

## Method
1. **MLB's table.** 2024 and 2025 only (cache v2), decided now: part 1 found 2022-23 within 1 to 2 points, 2021 about 1 higher, 2026 another strike zone; two years are enough (about 650,000 swings). 2024 against 2025 is the check for steadiness.
   - Height is feet past the hitter's own zone (his season's median top and bottom, ball's radius added, as 4b9). **Eight bands:** over the top by more than 0.3 ft; 0 to 0.3 over; 0 to 0.3 inside the top; upper middle; lower middle; 0 to 0.3 inside the bottom; 0 to 0.3 under; more than 0.3 under.
   - Eight types, inside the plate's width and off it apart. Misses a swing, fouls of contact, in play a swing. Noise: standard errors over games (MLB) and over seeds (ours).
   - **Which cause?** Within four-seamers (then sinkers, changeups, curves): misses by height band and by the pitch's own rise, by its speed, and by its approach angle against the usual at that height. Then the same inside one pitcher, so that it isn't who throws it. Then trees that know place and count and one more thing (type; rise; speed; approach angle; rise and speed), scored on games they never saw: which one replaces the type's name?
   - **Contact quality:** launch angle, ground balls, pop-ups, exit speed, by the same bands and types. **MLB's `miss_distance`,** if the cache has it: it could tell a wide spread from a bat that aims at the wrong height.
2. **Ours, the same table:** today's engine and 4b9's point (`point.json`), replayed on 104 to 106 with 4b9's own recorder (the stored seasons keep sums, not pitches). These six count toward the 12.
3. **The cause:** what each swing rested on (mean, spread, reach) by band and type, from the recorder. Then: MLB's misses, fouls and launch angle turned back into a mean and a spread, by band and type, with the engine's own formula.
4. **Levers:** worked out on the recorded swings first (exact, as 4b9's arithmetic), at most six seasons played on copies, 104 to 106.

**The guess I am testing (a hypothesis until the data says so).** The engine aims every swing at the ball's true height; only the spread grows toward the edges, the same up and down. Real bats come through on a path that fits one height best, and that height depends on how the pitch falls: a pitch that rises more than the bat expects is met from below. If so, one thing (where the bat's middle passes, by height and by type) moves misses, fouls and launch angle together, and `heightLA` and `TYPE.lift` are covers for it today.

## What I expect
| | Odds |
|---|---|
| The reader's five bands come out again within 1 point | 90 % |
| Four-seamers low in the zone are missed less than down the middle, in both years | 90 % |
| Within four-seamers, more rise means more misses up; and fewer (or no more) down | 85 %; 70 % |
| The same holds inside one pitcher | 70 % |
| Rise and speed together (or approach angle) replace at least three quarters of what the type's name tells | 65 % |
| Ours: the mean of the miss barely moves with height for any type (under 0.1 in), the spread is alike up and down | 90 % |
| MLB's misses, fouls and launch angle by height agree on one moving middle (the same sign for every type, up and down) | 65 % |
| A mean alone mends four-seamers low (to within 4 points of MLB) without the spread moving too | 25 % |
| Two or three numbers bring the average gap by band and type to half of the point's | 60 % |
| The high edge that 4b9 can't reach comes to within 2 points with it | 65 % |
| Launch angle by height is wrong by type in ours too, in the same places | 60 % |
| It is worth its own step | 75 % |
