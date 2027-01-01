# Plan for 7b2f49 (report `state.md` 718), written before any season or MLB row was read
Read whole in c47's `ball.js`: `groundBall` from the pick-up to the relay (lines 959 to 1164), and line 1223 (the fumble scored an error).

## Part 0's counting rule, the same for both
- **Balls:** low (launch under 10), no bunts, Colorado and our two high parks out. Nobody on. He had it (`end`), and it wasn't caught in the air.
- **A throw:** the ball he had, less (1) an out he finished himself (MLB: an out whose words name no second fielder; ours: under 22 ft from first, where the code carries it), less (2) an error with his own glove (MLB `cls` 2; ours a misplay scored an error). Infield hits stay in, thrown or not: MLB's list doesn't say, and ours throws on all of them.
- **A wild throw:** the batter reached on an error charged to him, a throw (MLB `cls` 1; ours `code` E with no misplay). In MLB a wild throw when the batter had it beaten is a hit, not an error; ours is always an error. So MLB's rate is already net of late throws, and the lever is fitted to that.
- **Length:** pick-up place to first base (63.64, 63.64). Ours: the engine's `throwD`. MLB, the four: the TRACKED place only (the written one is a stringer's mark); wild and other throws are each scaled up, by man, to all of his throws. Beside it the written place as a second ruler. The pitcher is never tracked: written place.
- **What the estimate costs:** written less tracked length on MLB's own plays, and the recorded place less `throwD` on ours.
- **Bands:** under 45, 45 to 60, 60 to 75, 75 to 90, 90 to 105, 105 to 120, 120 to 135, 135 up. Under 300 MLB throws: printed, not fitted. Error: the larger of the binomial's and the years' spread over root 3.
- **Same length:** second against short at 75 to 105, third against short at 105 to 135.
- **The pitcher "going in": he picks it up under 45 ft from home** (he stands at 56 in our code; MLB's lands at about 54, so ten feet in). Bands: under 45, 45 to 60, 60 up.

## The levers
| Lever | The one measure that pins it | Where it acts (read from the code) |
|---|---|---|
| form (i) `ERR.far = {at, pow}`: at x (ft/100)^pow; or (ii) `{q, floor}`: floor + the normal share past 1/(q x ft/100) each side | MLB's pooled bands, nobody on | in place of `E.throw * throwD / 100`, in the one draw after the choice of base; still x Hands x `E.hard`. Every throw that isn't a carry or a forced feed to second under two out (`FE`). So also throws to home, third, and to second with two outs |
| `ERR.throwBy[pos]`, only where his all-states row is past two errors after the form ON PAPER | his own wild throws of 100 had, all states | same draw |
| `ERR.throwIn = {ft: 45, by}` the pitcher going in | his own wild throws of 100 had under 45 ft, all states | same draw, pitcher only |
| `BALL.misplay.P.err = {at, v}`: the logistic of at + v x (ev - 90)/10 | his own-glove errors under 75 and at 95 up | line 1223: only when a misplay cost the out at first. Moves nobody |
- The recorders `S37` and `S40` keep step. Absent keys: the old expression, the same draw.
- **Fit:** likelihood of MLB's throws; misfit = the sum over fitted bands of (model less MLB, in MLB's errors) squared. Smaller wins; within 1 of each other is a tie and takes (i). Hands x `E.hard` averages are taken from ours and divided out.
- **Stop:** a power under 1 or over 4, a floor under 0, a pitcher's multiplier over 10 or a share at 95 up over its value under 75: not played.
- **One round, two arms:** `t16f` (form, pitcher, fumble; no man's multiplier) and `t16` (with multipliers, if any is called for). If none is, one arm. `t15n` (`BALL.nil`) is the null pair.

## Readings
Of 100 balls had as 716's `read47.py`; * past two errors. Proof first (balls in play a game). Guards beside `t15` and `t15n`.

## Told beforehand (mine)
1. Form (i) is taken: 3 in 5. 2. After the form alone second is still past two errors too high: 3 in 5. 3. First still past two too low: 3 in 5. 4. The pitcher's fumbles at 75 to 95 (unfitted) land past two errors LOW: 1 in 2. 5. On `t16` the share of wild throws from over 120 ft is within 5 of 100 of MLB's: 3 in 5. 6. The infield's hits move by less than 1 of 1,000: 3 in 5.

**No conflict with the brief's table.** One note: our wild throw is an error even when the throw was late.
