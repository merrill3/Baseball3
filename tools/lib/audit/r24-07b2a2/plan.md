# 7b2a2: the plan, with what I told before each season (Dec 27, 2026)
**How a low ball's place is read** (540a, 541a): an infielder's out, error and infield hit at Savant's tracked point (cells of 15 ft, x + 7, y - 6.5 ft, spread over the cell); a hit an outfielder picks up where it is written; the few balls the pitcher or catcher has (68 and 6 of 1,000) where they are written, because Savant doesn't track those two. Ours the same way: the ball's own place, on MLB's own cells, for the same balls. The recipe is `low.py`; `lib72.py` reads ours.

# Part 1, paper (tables in `out/`: `paper-g`, `who-g`, `fit-*`, `inputs`, `told`)
1. **Data:** `fetch.sh bip oaa` ran whole from nothing, no mending (59 and 90 files). 539's outfield referee: `referee.py`.
2. **Floor** (two halves of 2024-25 by game): right-handers 1.2, left-handers 1.5; by speed 2.0 to 2.9 and 2.6 to 3.0; by launch 1.8 to 2.2 and 2.0 to 2.6.
3. **Base against the corrected map:** 7.7 and 7.0 (against the written one 4.7 and 4.6).
4. **The fit** (`fit72.py`, the ground's eleven map numbers and `left[0]`; an out counts by the rule's chance over its whole cell): on 2026, unseen, 2.5 and 2.3 on MLB's own swings (arm g's map 6.2 and 7.0). No new term needed.
5. **Told on our own balls it is 4.3 and 3.0,** and the extra is our bats': with MLB's own bat directions on them right-handers' fall to 3.0 (`inputs.py`). *I don't bend the map to hide that.*

# Part 2: arms/i.json = g with
`ground` -34.93 -31.15 -22.90 -15.11 -7.82 .83 8.83 18.29 29.36 40.08 50.71 (was -37.88 -31.83 -22.33 -12.13 -5.25 0 7.53 16.44 29.29 41.72 49.92); `left[0]` 3.12 (was 5.31). Nothing in `js/`.

# Part 3: told for try 1 (104 to 107), written before it was played
| Row | Gate | Told | Passes? |
|---|---|---|---|
| Wrong place, right-handers, all | 3.2 | 4.3 | **no** |
| ... left-handers, all | 3.5 | 3.0 | yes |
| ... right, under 80, 80, 90, 98 up | 5.1 5.9 5.5 5.0 | 5.2 7.4 6.2 6.3 | **no** (the first by a hair) |
| ... left | 5.6 6.0 5.8 5.7 | 5.7 3.8 5.1 5.2 | the first on the line; yes |
| ... right by launch, under -10, -10, 0 | 4.8 5.2 5.1 | 3.0 5.0 7.6 | yes, just, **no** |
| ... left | 5.0 5.6 5.4 | 4.1 3.3 6.4 | yes, yes, **no** |
| Each step of 6 degrees within 12 of 1,000 | 12 | right: 15 short at -42 to -36, 12 over at -12 to -6; left: 11 | right **no**, left yes, just |
| Fair balls above 10 degrees by direction, `joint.py`'s steps | the base, within the error | +.1 (all of it at 10 to 14 degrees, where the ground's map still counts for a third) | yes |
| Fouls; strikeouts; walks | 50 to 51.5; 21.8 to 22.9; 7.9 to 8.6 | as the base (51.3; 22.7; 8.4) | yes |
| Exit speed, fair balls, wrong place | 1.8 | as the base, 1.2 | yes |
| Hitters' true spread in pulled low balls | no farther than the base's (5.3, MLB 7.1) | 5.3 | yes |
| `whole.py`; `hitspread.py` | 1.5; no worse | 1.4 to 1.5; the same | yes, just |
| *Read:* hits of 100 low balls | | -.3; by launch 0 to -.7 | |
| *Read:* balls of 1,000 low ones each has: P 1B 2B 3B SS | | +5, -11, +8, +3, -1 | |
| *Read:* doubles, triples of 1,000 low balls; runs; homers; double plays | | +.9; 0 to -.03; same; same | |

# Got (written after the seasons; the whole table is in `state.md` 542)
- **Try 1 (104 to 107):** right-handers 4.1 | 4.7 6.6 6.5 6.0 | 3.4 5.9 6.5; left-handers 3.4 | 5.4 3.8 5.6 6.0 | 3.8 3.7 6.4. Air, fouls, strikeouts, walks, exit speed as told. **Told wrong:** hitters' spread 4.6 (told 5.3, unmoved); hits from 0 degrees fell 1.3 (told .7).
- **No second try:** what is left is the bats' (part 1, point 5).
- **Judged (433 to 436):** right-handers 4.0, left-handers 3.4; spread 4.5 (base 4.8).
