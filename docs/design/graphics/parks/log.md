# Card 8, the 30 park shapes: log

## Step 2: how varied MLB's parks are (Dec 23, 2026)
**Remake:** `node docs/design/graphics/parks/measure.js` (seconds; fetches two public files, writes `spread.json`, totals only).
**Where the numbers come from**
- **Distances and wall heights:** Baseball Savant, Statcast park factors, the "dimensions" view, 2026: the lines, the gaps, center and each park's highest wall point. All 30 current parks (three one-off sites left out).
- **Shape between those points** (left against right, corners): GeomMLBStadiums on GitHub, every park's outline in MLB's hit-chart coordinates, traced about 2018. Put in feet by fitting it to Savant's points (typical miss 2 ft at the lines and center). A few parks have been rebuilt since, so it counts for variety, not for one park's exact feet.
- Not reachable: MLB's stats service and Wikipedia. Not needed.

| | MLB | ours now |
|---|---|---|
| left line (least / average / most) | 309 / 331 / 354 | 325 / 330 / 340 |
| left gap | 345 / 379 / 408 | 365 / 382 / 390 |
| center | 388 / 402 / 415 | 398 / 403 / 440 |
| right gap | 364 / 379 / 411 | 365 / 383 / 413 |
| right line | 299 / 327 / 351 | 305 / 328 / 340 |
| most uneven spot, left against right (typical park / most) | 12 / 64 | 0 / 40 |
| parks even within 6 ft all round | 7 | 28 |
| parks 20 ft or more uneven somewhere | 11 | 2 |
| parks with one wall height all round | 6 | 29 |
| parks with a wall 12 ft or more somewhere | 15 | 2 |
| parks with a wall 20 ft or more somewhere | 7 | 1 |
| parks with a sharp corner in the fence | 8 | 2 |

**Reading it:** our averages are right; the variety is missing, and wall heights are missing it as much as distances. So the target is about 7 nearly even parks, about 11 clearly uneven, about half with a tall stretch of wall.
**Least sure:** the count of small bends (not used: a plain round fence already counts as 3).
