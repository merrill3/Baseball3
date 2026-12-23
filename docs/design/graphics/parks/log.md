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

## Look 2: the other 27 (Dec 23, 2026; waiting for the owner)
**The owner, before seeing them:** "Run increase are fine, part of the game. Big walls too. Like Daikin park or even the old Houston park with wonky center field". So (Claude's defaults): Pennsylvania's hillside became a notch in center that climbs to 434 ft, Toronto's triangle keeps its 440 ft, the bridge stone in New York went from 24 to 32 ft, Las Vegas's right wall from 11 to 28 ft. Ideas only, no shape taken.
**Remake:** `node parks.js`, then `draw.js look2a.jpg NYB,NYC,ORL,PHI,NSH,CHE,DET,IND,MI rows`; `look2b.jpg WI,LA4,SF,PHX,SEA,TOR,BOS,VA,PA rows`; `look2c.jpg CHD,AUS,OH,OKC,DAK,LAT,SD,SLC,LV rows` (with `NODE_PATH` as in look 1; seconds each).
**All 30 on one picture** (the architect's suggestion): `draw.js look2-all.jpg all grid`.
**Reasons and histories:** in `parks.js`: `ideas` holds the three reasons, `built` says which one was drawn (1, 2 or 3), `story` is the short history. All Claude's defaults.
**The five odd parks** keep their ideas (tight block, tracks, ravine, hillside, prairie).

**Our spread now** (`measure.js`): averages within 4 ft of MLB's at all five points.

| | MLB | ours before | ours new |
|---|---|---|---|
| parks even within 6 ft all round | 7 | 28 | 8 |
| parks 20 ft or more uneven somewhere | 11 | 2 | 17 |
| a wall 12 ft or more somewhere | 15 | 2 | 16 |
| a wall 20 ft or more somewhere | 7 | 1 | 9 |
| one wall height all round | 6 | 29 | 11 |
| a sharp corner in the fence | 8 | 2 | 11 |

- **Where it isn't MLB's:** a little wilder than MLB (more uneven parks, more tall walls, center to 440 against 415), which the owner's words above allow; more parks with one plain wall height (11 against 6).
- *(These counts are from before the two redraws below; `spread.json` has the latest: 8 even, 18 uneven, 10 with one wall height.)*
- **Nearest real park:** 2.5 to 10 ft away on average. The closest are the plain, nearly even ones (Dakota 2.5, Wisconsin 2.9, Nashville 3.4): any round, even field is close to some real one. None of the odd shapes was drawn from a real park.

**First guess of effects** (`tools/parks.js --samples=250 --tweak=docs/design/graphics/parks/tweak.js`, in memory only, 52 s, one seed, small, so rough):
- Runs: 25 of 30 parks within 4 % of the standard park. Highest New Mexico +18 %, Salt Lake +9 %, Toronto +7 %, Phoenix +6 %. Lowest Detroit -4 %. Average +1.1 %.
- Home runs: Toronto +22 %, Seattle +21 %, Los Angeles (sunset) +15 % at the top; Dakota -28 %, Detroit -13 %, Chicago (tracks) -12 % at the bottom.
- New Mexico moved between runs (+14 %, +18 %), so read these to about 4 %.

**For the engine's step 12c:** Pennsylvania's slope is only drawn; the data file has distances and walls, not a hill.
**Seen on the one picture:** the closest lookalikes are Ohio and Salt Lake (a bite out of right-center; Detroit is near them) and Los Angeles (ramp) and San Francisco (a flat left side).
**Least sure:** Orlando, Michigan and Las Vegas are all "one side short, one side long" by a smooth curve, so they are the likeliest to feel alike.
**Owner's verdict (Dec 23, 2026):** "Yup, redraw those two and keep the rest, save into github(ask the architect where), then pause". So 25 are a yes; Salt Lake and Los Angeles (ramp) were redrawn.

### The two redraws (`redraw.jpg`; `draw.js redraw.jpg SLC,LA4 rows`; not yet seen by the owner)
- **Salt Lake:** the field fills a huge square city block, so the outfield is a box: three straight fences, deep corners (415 and 406), center only 390. Rough effect: runs +9 %, home runs -7 %.
- **Los Angeles (ramp):** left field sits inside a freeway ramp's loop: a big round deep left side (to 407) behind a 14 ft wall. Rough effect: runs -5.5 %, home runs -24 %.
- Each is at least 5.8 ft away on average from every other park of ours, and 8 ft from any real one.

## Where this stands: paused (Dec 23, 2026)
**Why:** the graphics architect asked for a pause to save usage, passing on that the owner agreed to it until the swing and the body are done.
**Drawn:** all 30, in `parks.js` (the source) and `shapes.json` (the data file; checked: 30 ids, loads in Node, angles in order).
**Owner's yes so far:** 28. Salt Lake and Los Angeles (ramp) have `yes: null` until the owner sees `redraw.jpg`.
**Left:**
1. The owner's yes on those two. Then empty `REDRAWN` in `parks.js` and run `node parks.js` (it writes the dates; the two get that day's date by hand).
2. Look 3: all 30 on one page (`draw.js FILE all grid`) with the spread beside MLB's; the effects for all 30 again.
3. Saved here, on `claude/graphics-08-parks` (the architect's answer, Dec 23); the architect merges it into `claude/graphics-architect`.
4. Message the architect with the commit and the owner's exact words; due before the engine's step 12c.

**The architect's five suggestions (not the owner's words), and where each stands:**
1. Vary the kind of reason; "something straight that can't move" for a handful at most. *Partly:* there are seats, a storm, wind, a hill, water, bullpens, football and no story at all, but fixed obstacles are still the most common.
2. About 7 nearly even, about 11 clearly uneven, about half with a tall stretch. *Now 8, 18 and 16:* more uneven than suggested; the owner's words on big walls and an odd center came after the target.
3. Montreal's 45 ft the only giant, the rest at or under 37. *Replaced* by the owner's "Big walls too" (the architect agrees); the next tallest is 32.
4. The date in `yes` for the three approved, the verdict in the log. *Done.*
5. All 30 small on one picture. *Done:* `look2-all.jpg`.
