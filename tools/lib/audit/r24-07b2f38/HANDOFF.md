# Hand-off from 7b2f38 (707): part 0 done; nothing built, no season read. A fresh session builds and plays `t13`
Read `plan.md` (settings, where each acts), then this. The report so far is `state.md` 707.

## The architect's answers (Jan 1, 2027)
1. **Charge:** the man who had the ball for his throw and for his own glove; the man at the bag for the rest; "none" stays a plain fielder's choice; the level unchanged.
2. **Scorer, on the copy only** (recorded for the port): `tools/lib/gamecheck.js` line 136 takes no out too, and the runner from first is always listed as moved by the error (line 128 refuses an error that moved nobody; line 127 wants `bases` 1).
3. **The architect's told line 1 is scored twice:** all the words' errors in, and again without the kinds ours can't make.

## Run
1. **Copy:** as `../r24-07b2f37/HANDOFF.md`, from nothing to c37 (it worked). `t12bn` is `t12b.json` with `"BALL.nil": true` added.
2. **MLB:** `sh ../r24-07b2f23/fetch23.sh` (into `/root/w`), `python3 -I ../r24-07b2f/join.py`.
3. **Part 0** (`python3 -I -W ignore`, MLB only, under a minute): `part0.py` (items 1 to 3; output `out/part0.txt`), `part0b.py` (whose glove; `out/part0b.txt`). `lib38.py` is shared: `mlb38()` gives each play the man charged (`ch`), the class (`cls`: 1 his throw, 2 his own glove, 3 the bag's, 4 other, 0 none) and the kind (`kind`: 1 feed, 2 out at second made, 3 hit, 4 other).
4. **Seasons:** `sh ../r24-07b2f37/play37.sh t12b t12bn`. They must be played again in a new container; played here, not read.

## Counts needed (MLB, first only, under two outs)
| Of 100 gone | gone | his throw | his own glove | the bag's glove | none |
|---|---|---|---|---|---|
| first | 1,222 | 2.78 (34) | 1.55 (19) | .49 (6) | .25 (3) |
| second | 2,954 | .98 (29) | 1.86 (55) | .37 (11) | .34 (10) |
| third | 2,373 | 1.18 (28) | 2.40 (57) | .63 (15) | .29 (7) |
| short | 3,138 | .73 (23) | 2.10 (66) | .35 (11) | .32 (10) |
| the four | 9,687 | 1.18 (114) | 2.03 (197) | .44 (43) | .31 (30) |
| pitcher | 506 | 7.11 (36) | .40 (2) | .79 (4) | .99 (5) |

- **Settings from them (four; pitcher):** failures with an error .922 (354 of 384); .894 (42 of 47). Of those, the bag's .121 (43); .095 (4). Runner past second .280 (99); .500 (21); home 5 and 0 of them. Batter to second, of those past second, .323 (32); .190 (4).
- **Errors the event column misses a season** (low balls, men 1 to 6): feed to second 233, out at second made 52, on hits 176, other 56. It holds 885.
- **Errors of 100 balls had, by man and kind:** the table in `state.md` 707.
- **Kinds ours can make:** the event column's; the feed (new in `t13`); the pivot's relay after the out at second. **Can't:** an infielder's error on a hit (`gamecheck.js` line 131 forbids it); "other" (no such play found in the ground-ball code read).

## Not built
`copy38.sh` (the levers, with the `gamecheck.js` line), `rec38.js` (failure class, man charged, where the runner and batter end, the relay's error), `fail` and `failP` pinned to 96.0 and 90.5, arm `t13`, the copy's checksums with the levers off, all of part 3.

## Traps
- Our readers call a play "went" only if its code isn't an error's. The old wild feed is outside "went"; folded in, it comes inside.
- Our `err` column is the play's code only. Errors in `play.err` (the relay's, the new feed's) need `rec38.js`.
- `read37.py`, `dp37.py`, `gone37.py` had conflict markers; the architect is mending them on their branch.

## My two faults
1. Part 0's MLB rows were read before `plan.md` was committed; the rules stood only in `part0.py`. `part0b.py` was written after seeing them.
2. The class "his own glove" was settled while reading MLB's rows, not told first.
