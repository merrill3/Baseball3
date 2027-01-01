# Step 7b2f56: the come-in by the ball's speed, read on paper as a composite of settings already played; and where short's soft ball goes wrong (measuring only; no new setting, no fit, no unplayed seed; NO VERDICT; report 725)
**Base: the four settings of 723 on seasons 631 to 634 (spent): `t16f` (`d367397a`), k50 (`0b220574`), k75 (`de852768`), k150 (`0a076b7b`), on the copy made by the chain in `tools/lib/audit/r24-07b2f49/HANDOFF.md`. Your branch: `claude/r24-07b2f56`.**
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 723 (parts 1a, 2, 3), 724 (part 2 and "the fair reading") and 724a; `tools/lib/audit/r24-07b2f54/HANDOFF.md` and its readers (reuse them; write your tables into YOUR OWN `tools/lib/audit/r24-07b2f56/out/`, never into another step's folder: check every reader's `OUT` before it runs); `tools/lib/audit/r24-07b2f50/read50.py`. Report as `state.md` section **725**. Nothing in `js/` or `tools/tests`.

## Why
MLB's infielder comes in on the soft ball and takes the hard one about where he stands (723: in front on .84, .51, .31 of balls had at third by speed under 75, 75 to 95, 95 up). Ours charges everything. Waiting on every ball puts him right on hard balls at no cost in hits there, and loses the soft ball (724). No lever can wait by speed, and a new one is a build the owner has not opened. **But a ball in play is one ball: a season "as if he came in by speed" can be put together on paper by taking each ball in play from the setting its exit speed names.**

## Part 1. Three composites, fixed here (by the architect, AFTER 723's and 724's rows on these same seasons were seen: an in-sample reading; say so in the report)
| | under 75 mph | 75 to 95 | 95 up |
|---|---|---|---|
| P | `t16f` | k75 | k150 |
| Q | `t16f` | k150 | k150 |
| R | k50 | k75 | k150 |

A ball in play with no exit speed of a fielded kind (bunts don't exist; a ball in the air is the same in all four) is taken from `t16f`. Each composite has about one setting's count of plays: print its balls in play a game, all and low, beside MLB's first.
**Read for P, Q, R beside MLB, `t16f` and k75** (whole spreads where there is one):
a. In front of 100 had, by man and the three bands, the rule on both sides; the pick-up's depth 10 25 50 75 90 by man; by state (nobody on; first only).
b. Hits of 100 had by man and band; hits by pick-up depth in MLB's bands (723's nine cells: under the 10th, 75th to 90th, past the 90th).
c. Within 15 ft of second with first only; third's throws from 135 ft up; third's, short's and first's wild throws of 100.
d. Infield hits and hits of 1,000 low balls on the fair ruler; double plays of 100 chances (the four), and by band: **in which band do the double plays fall when he waits?**
e. 722's 75 rows by `read50.py` with `t16f` in today's place: rows past two of MLB's errors by group; rows that move past two errors toward and away from MLB against `t16f`; the pin rows of `t10` to `t16f` that move (which fitted numbers would need pinning again).
f. What can't be read from a composite (runs; anything that rests on the order of plays): say so, don't estimate it.

## Part 2. Short's soft ball in `t16f` (17.3 hits of 100 had under 75 mph for MLB's 10.0; nobody on)
Where is the surplus? By launch (under -20 degrees, -20 to -5, -5 up), by in front and to the side (the rule on both sides), by pick-up depth (MLB's bands), by the feet he ran, by the batter's sprint band, by side of the batter. For each cell: had, hits, MLB's, errors off. Then the same for second and third, soft balls, in two lines each. **Name the cell or cells that carry it; name nothing as a cause.**

## Told beforehand (the architect)
1. **P's infield hits are under 70 of 1,000 low balls** (`t16f` 64, MLB 61): 3 in 5. 2. **P's double plays of 100 chances are 44 or more** (MLB 44.8, `t16f` 46.1, k75 40.2): 1 in 2. 3. **Against `t16f`, P moves more of the 75 rows toward MLB than away:** 1 in 2. 4. **P's hits of 100 had past MLB's 90th depth are under 25** (`t16f` 53, MLB 10): 1 in 2. 5. **Short's soft surplus sits mostly (over 60 of 100 of the excess hits) on balls he takes in front:** 3 in 5.

## Rules
Own branch only; never `main`; no pull request. No setting beyond the four as given; no number fitted; no composite beyond P, Q, R unless its reason is written in `plan.md` before its rows are read (at most one more). Show the five checksums (`7aa3cff8` with levers off, and the four) before reading. `plan.md` first (how a composite is put together from the files; which reader gives each row; your own told lines), pushed before any row is read; if the brief conflicts with the code or the files, message the architect (eight lines) and go on with part 2. Counts only from MLB's side: no play text, no names, no raw rows printed or saved, to a file or to your own screen (read numeric columns and ids only; never print the head of a downloaded file). Long jobs in the background. Commit and push after each part. Write every table under your own `out/` and print only totals and the rows this brief names. Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order if room runs short: 1a, 1b, 1d, part 2, 1e, 1c; a `HANDOFF.md` names what isn't done.
