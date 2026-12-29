# 7b2f13 (667): told before any row was read (Dec 29, 2026)
Brief: `docs/overhaul/r24/07b2f13-fair-ruler.md`. A measure step: nothing in `js/` or `tools/tests`; seeds 631 to 634 (and, in part 4, other spent ones) replayed on a scratch copy. **Part 3 is a re-read of a failed form on spent seeds, not a verdict.** Low balls as 666: launch under 10 degrees, no bunts, Denver out, MLB 2024 to 2026. Counts only.

## The scatter `mlb3` (lever `BALL.spot.by`, scratch copy only: `copy13.sh`)
- One pair [deep, across] for each infielder, batter's side and state (nobody on; a man on first only), from 666's fitted table (`../r24-07b2f12/out/fit12.txt`), and nothing else. Every other state takes nobody on's pair (666 has no numbers there). The pitcher keeps `meas`'s 7.5, 7.5 (not measured).
- **Third against left-handers as two depths:** `mix13.py` fits two normals through the same 15 ft squares, for each state (share, the two places, one sd across, a sd in depth each); he is put at one of the two by the same draw that gave his depth, about our own usual spot. So no draw is added.
- **Rule for the reader's shortfall, set now:** the first setting is the fitted numbers as they stand. `fit12.py`'s fit is then run on our men. Where ours reads more than .5 ft from MLB's because the reader reads our known sd low or high, the lever moves by that much, once. Where the squares can't show it (sd under about 1 ft) it stays and is said.
- **Proof:** with the lever left out the copy plays `39096a04` (`gametest.js 1000 7`, `hbfw2`, the recorder on).
- `mlb3` is around the position's usual spot, as 666's table. A man's own habit (about 1 ft across, 666) is luck in ours and known in MLB's feet: so ours is about 1 ft too wide in "feet from his usual spot". Said, not mended.

## The arms
| Name | What |
|---|---|
| `hb3` | `hbfw2` with `mlb3`: today's game |
| `P3` | `hb3` with `P0`'s own `BALL.quick` (its hands), `BALL.after` (its legs) and `BALL.way` (the door shut by `one`), as `../r24-07b2f6/arms/P0.json` has them |
| `meas2`, `like2` | today's game on the two old scatters: played again to show the rebuild gives 666's rows |

## What each script counts
- **`ways12.py ARM`** (666's, unchanged): out, infield hit, through, by feet inside speed, ours on MLB's mix; its 1 to 5 tables; errors by drawing both sides' balls again, MLB's by games. **`seas13.py ARM`:** the same rows for each season of ours alone.
- **Hits of 100 balls the infield ended with,** by feet from where the man himself stood: `own12.py`; by nearest man: `rows13.py`.
- **`cells13.py`:** "654's own cells" are two sets, and I read both. (a) *The 192 cells by man, speed and feet aside* (`../r24-07b2f10/out/cells.txt`, today's game on `like`): a cell failed then if past 2 of its printed errors; the same cells on `hb3` and `P3`. (b) *`P0`'s 13 rows on the old bench* (`out/bench.txt`: 4 speeds, 5 bands of degrees, 4 men): the same rows counted from the seasons, ours on MLB's mix; failed is past 2 errors. The bench tossed MLB's balls, the seasons play ours, so (b) isn't like for like: the direction counts, not the size. *The 66 cells of 624's gate need the old bench and aren't read.*
- **`rule13.py` (part 4).** Rows: three ways by 6 bands of feet (18), by 5 of speed (15), hits' share of 100 the infield ended with by feet (6); by nearest man the three ways (12) and the share (4). 55 rows. The three ways add to nothing in each band, so they aren't 55 separate chances: the pass rate is worked with their own correlation.
  - *Error:* balls drawn again (MLB by games, ours by balls), and beside it from the years (sd of three years over root 3). If the years spread more than the balls say, the years' share is added to every row (one pooled number for each family), and the rule uses that.
  - *MLB as the model:* each year against the other two, ours on its mix, z by that comparison's own error. *Ours as the model:* four seasons against four others, all on `mlb3`.
  - *The rule:* none past 3 errors, at most K past 2; K = 2 3 4 5. Pass rate from draws of all 55 rows together with the measured correlation (10,000), once with balls' error only and once with the years' share in the truth but not in the error, beside the real splits' counts. **K is the smallest at which it is 9 in 10 or more;** if "none past 3" alone already fails that, I say so and give the number at which it doesn't.
  - Then where `hb3` and `P3` stand: a reading on build seeds.

## Told by me, before the readings
1. `hb3` near the man: too few outs by 0 to 2 of 1,000 in each band under 10 ft (between, nearer `meas`): 3 in 5. All outs +12 to +19: 3 in 5.
2. `P3`: largest miss by feet 4 to 7: 3 in 5. Out near the man under MLB's and through over it: 3 in 5.
3. `P3`'s door leaves under 3 of 1,000: 3 in 5.
4. Of the 192 cells, those that failed for today's game on `like` still fail in two thirds of cases on `mlb3`: 3 in 5.
5. MLB's years agree with the balls' error (z's sd 1.0 to 1.3): 3 in 5; the worst row of a year goes past 3 at least once in the three: 1 in 2.
6. K: 3 or 4 with the balls' error; "none past 3" costs more passes than K does: 1 in 2.
7. `P3` fails the rule, by speed and by man before by feet: 7 in 10.
