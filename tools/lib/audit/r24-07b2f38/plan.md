# 7b2f38 (707): plan
**Said first: part 0's MLB rows were read before this file was committed.** Their rules stood in `part0.py` before its first run, but not here, as the brief asks. `part0b.py` was written after seeing them. No season has been read.

## Part 0: each reading's rule
- **MLB's low balls:** launch under 10, no bunts, Denver out, 2024 to 2026. **Gone:** first taken, under two outs, event fielder's choice (either), force out or double play. First only is clean; with other men on, MLB's "gone" is any base ahead.
- **Failed feed:** gone, event `fielders_choice`. **The man charged:** the first "error by" in the words. Classes: the throw of the man who had the ball (`hit_location`); his own glove; the glove of second or short when he isn't that man; other; none.
- **Past second:** first only, with an error, the words hold "to 3rd" or a score; the batter to second is counted only among those.
- **Errors by man (item 2):** the man who had the ball when the event column says error (693's count), plus the man the words charge on every other low ball, over the balls that man had.
- **Relay (item 3):** out at second made, first only, an error in the words.

## Settings (values from part 0, first only; `fail` and `failP` are NOT set yet: that needs `t12b`'s rows)
| Setting | Value: the four; the pitcher | Acts in (read from the code, `resolve`'s ground play in `ball.js`) |
|---|---|---|
| share of failures with an error | .922 (354 of 384); .894 (42 of 47) | only after the race at second is won, under two outs, a force, a FED ball; second, third and short by `fail`, first too, the pitcher by `failP`; never the catcher, never a carried ball |
| of those, charged to the man at the bag | .121 (43); .095 (4); the rest to the man who had the ball | same place; charged through `play.err`, as the relay's error is |
| of those, the runner past second | .280 (99); .500 (21). Home instead of third 5 of 99; 0 of 21: not built | moves every runner one more base, as the relay's error does |
| of those, the batter to second | .323 (32 of 99); .190 (4 of 21) | only if second is empty by then |
| the code's own wild feed | no draw where the flat failure acts | today it is drawn BEFORE the race; `errorPlay` moves the runner from first to second only, so it gives no extra base either; stays for the catcher, two outs, throws to first, third and home |

## Two conflicts, sent to the architect before any season's rows are read
1. **Most of the four's "catch at the bag" errors are the man's OWN glove on the ground ball**, not the feed's. 703's pattern counted "fielding error by second or short" without asking who had the ball.
2. **The scorer's play can't pass `gametest` from `ball.js` and `game.js` alone.** `tools/lib/gamecheck.js` (line 136) wants exactly one out on a fielder's choice with an error, and line 128 wants at least one man advanced by it.

## Told beforehand (this session; no season read)
1. Errors by man with the words' errors in: second and short end within two errors of MLB's, third stays low (MLB's third also has .51 of 100 on hits, which ours can't make): 3 in 5. Overturned by third inside, or second or short outside.
2. Nothing in item 2 moves past the null pair: 4 in 5. Overturned by any row that does.
3. The architect's line 1 (all four men within two errors) fails: 7 in 10.
