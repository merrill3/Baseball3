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

## Look 1: three very different parks (Dec 23, 2026; waiting for the owner)
**Remake:** `node parks.js` (writes `shapes.json`), then `NODE_PATH=$(npm root -g) node draw.js look1.jpg MTL,ATL,NM`. Seconds.
**Three reasons each; the one built is marked (all Claude's defaults):**
- **Montreal, the giant wall:** 1. the old city wall runs behind left. **2. A harbor grain elevator stands behind left (built).** 3. A church's side wall, protected.
- **Atlanta:** **1. A working rail line cuts across center and right (built).** 2. A highway ramp over right. 3. A red-clay bank in left.
- **New Mexico:** 1. thin air, so everything is deep. 2. An old adobe grandstand in right. **3. A concrete flood channel slices off left (built, with some of the first).**

**Short histories:** in `parks.js` (`story`), printed on the picture.
**Checks:** the nearest real park, or its mirror, is 7 to 9 ft away on average all round, for each of the three. No measured bar for "a copy" exists; this is for comparing.
**First guess of effects** (`tools/parks.js --samples=400`, with `--tweak=docs/design/graphics/parks/tweak.js`, in memory only; one seed, small, so a few percent either way), against the standard park:

| | runs, now | runs, new | home runs, now | home runs, new |
|---|---|---|---|---|
| Montreal | -1.6 % | +0.9 % | -3 % | +7 % |
| Atlanta | +0.2 % | -0.8 % | -6 % | -8 % |
| New Mexico | +12.6 % | +14.0 % | +11 % | +7 % |

New Mexico's first version (420 ft, 18 ft wall) gave 21 % fewer home runs, wrong for the thin-air park, so it was made less deep. It still sits above the owner's target of about +10 % runs: for the engine's step 12c.
**Least sure:** whether 45 ft is too tall (MLB's tallest is 37), and how balls off it play: the engine has never had a wall that high.
**Owner's verdict (Dec 23, 2026):** yes to all three: "Yup, draw the rest".
