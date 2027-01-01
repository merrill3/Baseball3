# Step 7b2y3c3 (report 741): missed catches and drops, the judged play. The plan, pushed before any fresh season is played (Jan 1, 2027)
A fresh read session. Nothing in `js/`, no arm made, no lever changed. Seasons 695 to 698, unplayed; arms `joined2`, `joined2n`, `y5`, `y5n`.

## The rule, copied word for word from `state.md` 740a
- 🚩 **THE PASS RULE for missed catches and drops (first try; one judged play; seeds 695 to 698, unplayed; arms `joined2`, `joined2n`, `y5`, `y5n`; a fresh read session).** One error is the root of MLB's squared (the larger of its count's and its years') and ours squared (the larger of the count's and the four seasons').
  1. **Eleven judged rows, none an input or a mended row** (`y5`): drops of 1,000 fair catches by first, second, third, short and right (MLB 2.3, 4.0, 3.5, 4.9, 2.2); missed catches a league-season, both words together, at first and at second (56, 25) and with 0, 1, 2 out (26, 39, 22); outs lost to drops a league-season (118). **PASS: no more than one of the eleven past two errors, and none past three.** *A perfect model passes about 9 times in 10.* Said beforehand: "missed at first" carries the pitcher's too many throws (worth about +.8 errors); it stays in.
  2. **Guards; breaking one is a MISS:** no input read back past three errors (the outfield by the run; liners and the rest under 80 ft; the infield by the kind of ball; the chance per throw by who covers); missed catches by the new word in all no more than three errors from the lever times Hands; of the ground ball's 75 rows (errors counted alike; the two "throw" rows by own throws, as 740 mended) no more move past two errors, `y5` against `joined2`, than the null pair's count plus three; of the steal's 30 no more than the null pair's plus two.
  3. **Read, not gated:** center and left (the known miss), outfield liners, flies and pops; outs lost to errors in all and by kind; reached on error and plays with an error a team-game; runs, hits and the earned share, both copies with the levers less both without, season by season; the pitcher covering first, as played and on MLB's number of throws; where the batter and runners end (the next step's).
  4. **On a pass** `y5`'s words join the working set (`joined3` = `joined2` plus `ERR.catch` and `ERR.drop`), off by default, and 7b2y3d starts from it. **On a miss:** charter 5.11 R2.

## How many times each arm is played
Once for each recorder a reader needs, as 735 did; no season twice with one recorder. None of the three recorders draws a number, so the games are the same; `same741.py` checks it.
- `hit` (730's recorder on 736's copy): all four arms, 16 runs. The eleven rows, the inputs, the new word, everything read, and the throw rows by own throws come from this one alone.
- `gb` (the ground ball's 75) and `st` (the steal's 30): `joined2`, `joined2n`, `y5`, 12 runs each. `y5n` isn't in either guard, so it isn't played there.
- A season that fails its checks is reported, not replayed with another seed.

## How it is read, fixed now (*Claude's defaults*)
- `read741.py` runs 736's reader and 740's own errors (its part 9) on these seasons; `rows741.py` is 736's `rows736.py` with the two throw rows by own throws. "Past" is more than, on the unrounded gap, either way. The verdict is `y5`'s; the null copies are printed beside.
- 🚩 **"Fair catches" in the rule, and foul catches in 740's table.** The five MLB numbers the rule names (2.3, 4.0, 3.5, 4.9, 2.2) are 740's, whose reader has foul catches under both sides' rates. **The verdict reads the rows that give the rule's own numbers** (foul catches in, both sides alike). The same five on fair catches only are printed beside, and if they would change the verdict the report says so.
- **Inputs, the strict reading:** our error alone (the larger of the count's, taken at the lever, and the seasons'), none of MLB's. Seven drop rows: outfield under 80 ft and 80 or more; liners, and flies with pops, under 80; infield liner, fly, pop; against the plain lever. The chance per throw: each base and who covers it that the game has, against the lever times the mean Hands. One past three is a MISS.
- **The new word in all:** the gap over the root of what was expected, for `y5` alone and for both copies together; either past three is a MISS.
- **The 75:** `y5` against `joined2`, and `joined2` against `joined2n`, both with errors alike and own throws. The counts with the throw rows as read are printed beside.

## Told beforehand (mine)
1. PASS: 3 in 5. 2. First base's drops over MLB's by one error or more: 1 in 2. 3. Short under MLB's: 1 in 2. 4. Missed catches at first over MLB's: 4 in 5. 5. The new word within two errors of the lever, both copies together: 4 in 5. 6. The 75 no more than the null pair's plus one: 3 in 4. 7. Outs lost to all errors, `y5`, 1,200 to 1,260: 3 in 5.

## Added before any fresh season was played (the architect's message, Jan 1, 2027)
One more row, read and NOT gated; nothing in the rule changes and nothing more is played: games won by the home club of 100, and runs a game home less visitors, each of the four arms, errors by season (`home741.py`, from the `hit` plays). The reason: the code has no home part, yet `joined` read 51.0 (.5) on 631 to 634.

## The spent proof (added after it, before any fresh season)
On 631 to 634 740's printed rows come back: every one of the sixteen, the inputs, the new word (314 for 284, 617 for 570), runs; the 75: 2 with own throws (3 as read), null pair 3; the 30: 0, null pair 1 (`out/spent-*.txt`). On fair catches only the five drop rows give no different verdict there. The seven checksums are in `out/sums.txt`.
