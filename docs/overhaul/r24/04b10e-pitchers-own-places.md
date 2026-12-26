# Step 4b10e: pitchers differ in where they aim and how they scatter as MLB's do (build behind levers, off by default)

**One goal:** pitchers' walks and balls spread as MLB's do at every level of use, without moving where the league's pitches land. **Never fit to the walk rate.** Report in `state.md` section 531. Branch `claude/r24-04b10e`. Opus, medium.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 526b, 526c, 526d (the counts' rows), 526e, 527b (part 3); in `js/core/pitch.js` and `js/core/tune.js` `CPU.pitch.place` (`own`, `turn`, `command`, `intent`), `PITCH.miss` (`own`, `command`, `commandAt`). Copy scripts, don't rewrite: `tools/lib/audit/r24arch/{offset,walkspread,walkparts,walkkeep,ksum}.py`, `tools/lib/audit/r24-04b10b/` (how the draws were sized).

**Always on:** `tools/lib/audit/r24-04b10h/arms/s2.json`.

**What is known** (even games against odd; MLB / ours, `offset.py`):
| Pitches a season | Own middle's distance, ft | Scatter, ft | Own height, ft | Balls by place, true sd |
|---|---|---|---|---|
| 300 to 800 | .097 / .098 | .065 / .061 | .138 / .151 | 2.75 / 3.05 |
| 800 to 1,500 | .099 / .098 | .070 / .056 | .145 / .163 | 2.79 / 3.12 |
| 1,500 up | **.083 / .112** | .057 / .069 | **.128 / .174** | **2.38 / 3.33** |

True spread of walk rate by batters faced (30 to 100, to 200, to 350, to 500, 500 up): MLB 2.74, 2.17, 1.90, 1.59, 1.46; ours 2.72, 2.75, 2.88, 3.01, 2.79. Within a pitcher, first pitches go with two-strike pitches .52 (MLB .31) and with three-ball ones .98 (MLB .65).

**Survivors (the owner, Dec 26):** MLB's regulars are the ones who were kept. Don't size every pitcher on them. Each level of use gets its own row. What makes regulars alike is **one number of its own**, so it can be taken down when clubs drop wild pitchers themselves (a later step) and doesn't count twice. Say in the report what it ties to in the game (role, expected innings), and that it is a stand-in.

**Part 1, paper.** `offset.py`'s table for S2 (the numbers above are HU2's). Then the draws: own middle, own height, own scatter by level of use; then looser ties between counts (each count its own small draw beside the shared one). Every count's and type's average place stays where it is.

**Part 2, seasons.** Told numbers written down, 104 to 107 (two tries at most), judged once on **381 to 384** beside S2 and today's game on the same seeds.

| Measure | MLB | S2 (HU2 where not known) | Passes at |
|---|---|---|---|
| Balls by place, true sd, 1,500 pitches up | 2.38 | 3.33 | 2.0 to 2.7 |
| ... 300 to 800; 800 to 1,500 | 2.75; 2.79 | 3.05; 3.12 | 2.4 to 3.1 each |
| Walk rate, true sd, 350 batters up | about 1.5 | about 2.9 | 2.0 or less |
| ... 30 to 100; 100 to 200 | 2.74; 2.17 | 2.72; 2.75 | 2.3 to 3.1; 1.8 to 2.6 |
| Own middle, scatter, own height by level | table | table | within .015 ft; .012; .020 |
| Ties of the first pitch with two strikes; three balls | .31; .65 | .52; .98 | .2 to .45; .5 to .8 |
| Where pitches land by type and count (4b10b's landing gate, 524) | | | no worse than S2 |
| Strikeouts' and wOBA allowed's spread between pitchers | | right (526c) | no worse than S2 |
| Strikeouts; walks; runs; homers | 22.4; 8.2 | 22.2; 8.6; 4.51; 1.11 | *read:* 21 to 23.5; 7.2 to 9.2; 4.1 to 4.8; 1.05 to 1.2 |

Read as well: walk % of the 5th, 25th, 50th, 75th and 95th percentile of pitchers with 350 batters up (MLB 5.1 and 9.9 at the ends, ours 4.3 and 13.8); ten points of Command alone in walks and runs, S2 beside yours: 🚩 stop if Command loses more than a third of its worth in runs, and show it; `hitspread.py` (hitters shouldn't move).

**Stop rules:** two tries. If balls by place stays over 2.7 at 1,500 up with the draws at MLB's sizes, stop: it is a puzzle for an outside question (526b's rule). If something is off and you can't show why, write the puzzle down with its tables and stop. Levers off: every test in `CLAUDE.md`, checksum `8f71bea7`; levers on: `gametest.js 1000 7`. No downloaded packages or MLB data in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
