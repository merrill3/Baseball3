# Step 7b2y3b3 (report 735): errors on hits, the judged play. The plan, pushed before any fresh season is played (Jan 1, 2027)
A fresh read session. Nothing in `js/`, no arm made, no lever changed. Seasons 691 to 694, unplayed; arms `joined`, `joinedn`, `y3`, `y3n`.

## The rule, copied word for word from `state.md` 733a
- 🚩 **THE PASS RULE for errors on hits (first try; one judged play; seeds 691 to 694, unplayed; arms `joined`, `joinedn`, `y3`, `y3n`; a fresh read session).** One error is the root of MLB's squared (the larger of its count's and its years') and ours squared (the larger of the count's and the four seasons').
  1. **Nine judged rows, none an input** (of 1,000 hits, `y3`): an outfielder's misplay with 0, 1, 2 out (MLB 5.2, 7.1, 6.2); the infield throw that gets away on an infield hit with 0, 1, 2 out (33, 45, 52); outfielders' errors on hits by field, left, center, right (9.2, 9.3, 9.8). **PASS: no more than one of the nine past two errors, and none past three.** *A perfect model passes about 92 times in 100.*
  2. **Guards; breaking one is a MISS:** no input rate read back past three errors (the 17 of 730 and the two new ones); of the ground ball's 75 rows (errors counted alike) no more move past two errors, `y3` against `joined`, than the null pair's count plus three; of the steal's 30 no more than the null pair's plus two.
  3. **Read, not gated:** runs, hits, doubles, the earned share, errors and reached on error a team-game, both copies with the lever less both without, season by season; the throw on a double by bases; bases beyond the same hit.
  4. **On a pass** `y3`'s words join the working set (`joined` plus `ERR.onHit`), off by default, and the second errors' build starts from it. **On a miss:** charter 5.11 R2.

## How it is read (fixed now; *Claude's defaults*)
- `read735.py` is `read733.py`'s own masks and error (`lib729.err1`) for `y3`; `rows735.py` is `rows733.py` and `words733.py` with `joined` and `joinedn` read from their own plays (733 took them from 727's table, which holds 631 to 634 only). Errors on hits are left out of all three arms alike in the five "words" rows.
- **Inputs, the strict reading:** 730's 17, and every row `read733.py` marks INPUT for the two new words: the throw on a single by bases (3), the misplay by ball (3) and by hit and ball (6). 29 rows; one past three errors is a MISS.
- "Past" is more than, on the unrounded gap, either way.
- 🚩 **"Plays each once":** the three readers need three recorders (733's, the ground ball's, the steal's), which live in two scratch copies. So a season is run once for each recorder: the same arm and seed, no draw added, the same games; `same735.py` checks it. The judged rows, the inputs and the runs come from the first alone. No season is run twice with one recorder.
- A season that fails its checks is reported, not replayed with another seed.

## Told beforehand (mine)
1. PASS: 7 in 10. 2. The row furthest from MLB among the nine is an infield-hit row: 1 in 2. 3. All three misplay-by-outs rows within one error: 3 in 5. 4. The steal's 30: two or fewer past two errors: 7 in 10. 5. No input row past two errors: 1 in 2. 6. Errors on hits by everyone, a league-season, within 20 of `y2`'s 418 on the spent seasons: 4 in 5.

## The spent proof, before any fresh season (added after it, still before the play)
733's rows come back (`out/spent-*.txt`): the lead runner 92 of 100; fly-ball hits 10.5; misplay by outs 5.7, 7.2, 7.0; 1 of the 75 (5 as read), null pair 3; `joined` and `joinedn` read from their own plays give 727's table within .005. **The steal's 30: 3 where 733 printed 2:** one row stands at 2.0 errors and 733 took `joined` from a table of two decimals; done 733's way the count is 2. The verdict uses the unrounded numbers; the count 733's way is printed beside. Two changes to `rows735.py` after the first spent run: that line, and packed rows of other seasons are deleted and refused (`o26`, `o36`, `o37` would have been kept).
