# Step 7b2f4: where an outfielder starts, and a liner's first hop (the engine build; levers, off by default)

**One goal:** build the two parts of 559 that stand on a direct measure: an outfielder's starting spot scatters as MLB's does, and a liner's first hop on the grass follows the ground's own rule. **The throw's quarter second is not built here** (559a: it has no cause, and mended alone it widens the runner's gap; 7b2r4 settles it on paper). Report in `state.md` section 560. The 7b2h2 session carries it on, on its own branch. Opus, medium.

**Read only:** `state.md` 559 (parts 2, 4, 6, 8, 9), 559a; `tools/lib/audit/r24-07b2f3/scratch.py` (your own edits); `js/core/ball.js` where `BALL.spot.of`, `grassOn`, `grassFric`, `grassFrom` are read. Base: `tools/lib/audit/r24-07b2h2/arms/g2.json`.

**Build** (each behind a lever; off, the game is today's to the digit, checksum `7aa3cff8`)
1. **`BALL.spot.of` may be [deep, across], and by position.** MLB's (559, within one park, side, position and season): left 7.2 and 10.4 ft, center 6.6 and 14.6, right 6.8 and 10.1. 🚩 **MLB's figure holds everything but the park, the side and the position: the shade for the hitter, the shift with runners on, and luck. Ours adds the shade and the bases' spots itself.** So read our own plays back the way MLB's are read (within park, batter's side, position), and set the luck so **our total equals MLB's**, by position. Say the numbers you end with. *Also say whether one pair for all three reads the same on every judged row; if so, keep the pair (fewer numbers) and say so.*
2. **A liner's first hop on the grass by `BALL.ground`'s rule** (559's `hop1`); `grassOn`, `grassFric`, `grassFrom` go idle with it on.
3. Tests for both; a line in `ARCHITECTURE.md` is the architect's.

**Tell first** (before any season). Mine are in 559a.

**Judged, once, on fresh seeds 541 to 544** (arm g3 = g2 and the two; Montreal out) **and on MLB's balls of 2024 and 2025** (2026 beside)
| Gate | Passes at |
|---|---|
| Our outfielders' starting spots, read back from our seasons as MLB's are: spread deep and across, by position; and the 10th, 25th, 75th, 90th | within 1 ft deep and 1.5 across of MLB's; percentiles within 2 ft |
| MLB's balls: batters to second of 100 hits, the gaps and center, five exit speeds each (10 cells) | within 5, and none worse than r1 by more than 3 |
| ... at 32 to 38 degrees (5 cells) | within 8 |
| Flies caught of 100, launched 14 to 28; 28 to 50 | within 1 of 50.3; within 1.5 of 91.8 |
| Triples of 100 on MLB's low balls: gaps, center | within 1 |
| **Must hold:** the infield's rows of 557 (through, reach cells, who has it, double plays, hits an infielder has) | as g2 reads them, within the draws' luck |

**Told and read, not gated** (named now as not this build's, so they can't be called misses or tuned): the lines (they stay 15 to 19 short at 75 to 105 mph), triples down the right line, and in seasons triples, doubles, singles, runs a team-game, 548's bands, every runner row.
**Read beside, on the same four seeds:** arm `fin` (g3 and the .24 on `pickTurn`: an arm, no code), every row above and the runner rows, for 7b2r4.

**Rules:** one try on seeds 104 to 107 before the judged seeds, a second only if the first misses a gate and the cause is found; nothing tuned to triples, doubles or runs; no gate loosened; percentiles beside every middle; survivors named; faults that cancel listed (559 part 8: `BALL.miss` was fitted against the 17 ft: read dropped and caught flies by launch and say what moved, refit nothing); MLB's files stay outside the repository. `gametest.js 1000 7`, `test.js`, boot check with levers off.

**Report** (section 560, in 557's style): verdict first; every gate; told and got; decisions (each "Claude's default"); not sure of; checks. Leave `docs/plan.md`, the map and `ARCHITECTURE.md` to the architect. Merge nothing into the work branch; no pull request. Message the architect in ten lines or fewer when done.
