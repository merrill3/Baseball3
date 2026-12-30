# Step 7b2u13: the steal, the handed start and who goes (one candidate on a scratch copy, from `c4`)
*The architect's brief, Dec 30, 2026. Opus, medium. The report's section number is given at dispatch. **Nothing in `js/` or `tools/tests`. Build seeds 675 to 682 only; the judged seeds 683 to 686 are NOT played (the owner has allowed one judged play, later, by a fresh session). At most three rounds.** Three parts; `plan.md` first with your own told lines; commit and push after each part.*

## Read only this
`CLAUDE.md`; this brief; `state.md` sections 673a, 674, 674a and 674b only (grep the headings); `tools/lib/audit/r24-07b2u12/HANDOFF.md` (copies, Savant fetches, seasons, readers; `c4` is the base, `d1` is set down); `tools/lib/audit/r24arch/runaway.py`, `runaway2.py`, `runaway3.py` and their `out/` (MLB's side of the handed start: reuse the code). In the patched copy, the steal's code whole before saying what it does: where a runner decides to go, where `g.stealJump` and the pitch's jump are drawn, the catcher's throw.

## What is known (674b; measured on MLB's lists)
MLB's tries are a tight, lopsided middle (sd 2.90 ft at release without the early breaks; 5th to 95th -4.1 -3.3 -1.9 -.3 +1.5 +3.6 +5.1) plus **starts handed to the runner**: early breaks (12 ft or more past the mean, median +17, never caught, the catcher holds the ball) and big jumps (6 to 12 ft). **Per chance they are level across runners** (early breaks .24 to .41 and big jumps .49 to .75 of 1,000 chances from the fastest to the slowest) while ordinary tries run 48 to 3.1. Six times as many off right-handers by tries. They repeat by pitcher only as chance would.

## Part 1. MLB's aims, on paper (no seasons)
1. Per 1,000 chances by the pitcher's hand (the pitchers' tables have chances by hand): ordinary tries, big jumps, early breaks, with errors (the larger of sampling and the years').
2. The same by the runner's speed in five bands, and the curve of tries by runner (10th to 90th, the share who never try), as 673 part 3 read them.
3. The feet of a handed start: MLB's own percentiles from +6 ft up, as one table to draw from.
4. The catcher holding the ball by feet past the mean (read for ours too; not fitted).

## Part 2. The candidate `e1`, from `c4` (a new patch on the scratch copy; every old checksum comes back with the new lever off)
- **The handed start, at most two new levers:** on a chance, at MLB's rate by the pitcher's hand and the same for every runner, the runner is handed a start drawn from part 1's table; the runner goes; the catcher holds the ball when the start is an early break. *Its rate and feet are MLB's, read in part 1: they are not fitted on played seasons.*
- **Who goes on an ordinary jump, refitted with it** (the levers `c4` has: the jump's spread, what the runner sees, `green`, `adapt`, the lead's weight, the level, `after`, `run`, Hold): on tries per chance by speed band (five), the curve by runner, feet to go at the catch (its 10th to 90th width and the share six feet or more behind), the tenth 10.9 (delayed steals out), caught 21.4, the gain, pitchers' lasting gain.
- **Don't fit on the three "foot" rows or on men caught by feet:** they judge.

## Part 3. Read `e1` beside `c4` on the eight seasons
The 22 judged rows (as 671) and the new rows (674's table: foot between tries, with the share of early breaks beside it; men caught at -4 to +6 ft; six feet or more behind; feet to go 5th to 95th), the guards (left-handers' outs among them), 614's rows against `who`, runs. Tries by speed band and by hand per chance, ours beside MLB's. **What cancels.**

## Told by the architect (each with what would overturn it)
1. With starts handed at MLB's rate, the foot between tries reads 3.0 to 3.8 (MLB 3.39) and the catcher-season foot 2.9 to 3.9: 3 in 5 each. *If both stay over 4.2, the handed start isn't why the foot is flat and 674's paper was wrong.*
2. The ordinary jump's spread comes down (`STEAL.try.sd` under .16) and six feet or more behind falls under 4.5 of 100: 7 in 10.
3. Tries per chance within two errors of MLB in at least four of five speed bands: 1 in 2.
4. Men caught by feet: at most one of six bins past two errors: 1 in 2. *Three past two as in `d1` means the middle was narrowed the wrong way again.*
5. Runs within .03 of `who`: 7 in 10.

## Report
Lead with part 3's new rows (ours, MLB, error), then tries per chance by band, then the levers. Spread and percentiles throughout. Told and got. What was chosen after rows were seen. Counts only: no names, no raw rows, even to your own screen. Your context at the end (**count generously; at 150,000 close the part you are on and write HANDOFF.md**). Never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
