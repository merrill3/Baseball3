# Hand-off from 7b2g13 (757): every part done; the report is `state.md` 757
1. **MLB's files:** `mkdir -p /root/w; sh ../r24-07b2g4d/fetch.sh && sh ../r24-07b2g4g/misses.sh` (59 files of each, about 45 minutes, in the background). 2. **Ours (part 4 only):** `sh ../r24-07b2g4g/copy.sh`, `play.sh check`, `play.sh` (about 4 minutes). 3. `sh all.sh`.
**To score a candidate:** `score757.py` with its recording's path; the seasons there are 631 to 634 (spent). MLB's side, the holds and the draws are `/root/w/p757.npy`, `b757-*.npy`, `hold757.pkl`.
**Files:** `plan.md` (fixed first); `test757.py` (made-up balls, known answers); `out/rows.txt` (all 129 rows, MLB); `out/ours.txt` (the same with today's game); `out/sim.txt`; `out/after.txt` (forms chosen after).
**Traps:** in `sim.txt` a k of 17 in C and 36 in D means "no k reaches it". A year tested with the three years' own spread can never be past 1.42 errors. Our missed swings' depth is where the bat would have met the ball.
**Not done:** the hardest bound for unread fouls in B (755a has it: 1.03); ties between the engine's own rows (the simulated model has MLB's); how the k's move with a count of seasons other than four.
