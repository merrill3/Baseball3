# Step 7b2p: pitch speeds (one small build behind levers, off by default)

**One goal:** each pitcher's fastball, and each kind's step under his own fastball, are MLB's, with their spreads from pitcher to pitcher and inside a game. **Nothing at the bat is refitted.** Report in `state.md` section 552. Branch `claude/r24-07b2p`. Opus, medium. You are the only session changing `js/`.

**Always on:** the base arm named in the dispatch message (550a's `l1.json`, or its successor).

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 547e (all), 547d (all), 547c point 2; `tools/lib/audit/r24-07d/` (`play.sh`, `frame.py`, `split.py`, `spread.py`, `more.py`, `arms.sh`, `judge.py`, `kinds.py`, `out/`); `tools/lib/audit/r24arch/step547d.py`; in `js/core/tune.js` `PIT.velo`, each kind's share of the fastball, `MOVE.speedSd`, `PITCH.speedSd`, and where each is read. Copy scripts, don't rewrite. Remake 547d's tables of the fastball and the steps before you build: check, don't trust.

**What is built** (547d part 5; every number from MLB 2024 to 2026 together, 2026 read beside)
- `PIT.velo` 93.5 to 94.4, **and the hitters' reference moves with it** (547e point 4).
- Each kind's share of his fastball, to MLB's steps.
- The step's spread from pitcher to pitcher: sliders, sweepers and curves refitted; **new for cutters, splitters and sinkers.**
- 🚩 **The step's shape:** MLB's steps are lopsided for cutters and changeups (547d's two missed gates). Give ours MLB's shape where it is lopsided, in the plainest form that meets the gates, and say what number it costs. *A table by pitcher isn't a form.*
- A pitcher's own spread inside a game: .95 for fastballs, 1.1 for the rest.

**Not yours** (if the goal can't be met without one, stop and say which): anything in `SWING` (the reaches, the cube, timing): **misses and strikeouts will rise, and that is told, read and left**; movement; command; who throws which kind and how often; tiring and the count's effect on speed (logged for later steps); the rating tables' refit.

**Part 1, paper** (short): the tables remade; the step's shape for each kind (10th, 25th, 50th, 75th, 90th percentile; MLB and what you will build); told numbers for **every** row of Part 3, written before the build; everything in the game that reads a pitch's speed or its flight time (the hitter's rush, steals, the catcher's throw, movement, tiring), and what each will do.

**Part 2, one build:** behind levers, off by default; with them off the game is unchanged (checksum `7aa3cff8`).

**Part 3.** Tries on 104 to 107, two at most. Judge once on **461 to 464**, beside the base and today's game on the same seeds. *Every gate sits on a pitcher's own fastball or his own step, never on the table by kind, which mixes who throws with how hard.*

| Row | MLB; base | Passes at |
|---|---|---|
| **Rested fastball (pitches 1 to 15), by pitches:** all, starters, relievers | 94.42; ours .85 under | within .2, .3, .3 |
| **A pitcher's average four-seamer,** starters then relievers: 10th, 50th, 90th percentile by pitcher | 91.3 93.8 96.5; 91.9 94.8 97.5 | starters within .5 .3 .5; relievers .4 .2 .4 |
| **The step under his own fastball, each of seven kinds:** 10th, 25th, 50th, 75th, 90th percentile by pitcher | 547d part 2 | each within two errors (547d's widths, .2 to .8), **all seven kinds** |
| **The same pitcher's spread inside a game,** fastballs and the rest | .95; 1.01 to 1.20 | within .1 |
| Starters less relievers | .52 | within .3 |
| Steps going together in one pitcher (slider with sweeper, sweeper with curve, slider with curve) | .45 .56 .37; ours 0 | *read: say what it would cost to have* |
| The table by kind (mean; 10th to 90th percentile) | 547c point 2 | *read* |
| 2026 alone, every row above | | *read beside* |
| **Told, then read (nothing tuned):** misses of 100 swings, all and by kind; strikeouts; walks; fouls | 25.3; 22.3; 8.5; base 25.2; 22.7; 8.3 | |
| ... exit speed (mean, 90th percentile), launch and direction in the wrong place; homers; hits of 100 low balls; runs | base 1.0 2.6 4.5; 1.16; 28.4; 4.50 | |
| Steals (tries, safe of 100); the runner rows of 550 | as the base | unmoved within their luck: **show why a faster pitch doesn't move them, or tell by how much** |
| `whole.py`; `hitspread.py` | 1.4 | *read* |

**Stop and ask** if a gate on speed can't be met without touching something on the "not yours" list, or if anything is off and you can't show why.

**Report** (section 552, in 550's style): the verdict first; the judged table with every row; the paper; what was built; told and got; faults bared and faults that cancel; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
