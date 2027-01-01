# Step 7b2f42: which part of the overhaul lost the doubled-off plays at 10 to 25 degrees? (measuring only; counting; no lever, no arm)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 710 (parts 1 and 2) and 710a; `tools/lib/audit/r24-07b2f41/` (`HANDOFF.md` first; `rec41.js` and `read41.py` give the row on any arm); the HANDOFF files that name the copy chain (`tools/lib/audit/r24-07b2f37/HANDOFF.md` and those it points back to). Report as `state.md` section **711**. Nothing in `js/` or `tools/tests`. Spent seasons 631 to 634; no unplayed seed. **Nothing is fitted; no lever is changed to test anything.**

## What is known
Runners doubled off of 100 infielders' catches with a man on, at launch 10 to 25 degrees: MLB 20.4; the game as it is (levers off) 17.5; `t12b` 10.9 (worst with a man on second: 17.3 to 7.0).

## The work
1. **The rule, written in `plan.md` before anything is counted:** the part is "found" if one step of the chain carries half or more of the drop and is past two errors of the difference; otherwise the drop is "spread".
2. Count that row (in all, and by the runner's base) on each arm of the chain, on the same four seasons: levers off, `hbfw2` (`39096a04`), `t5` (`a75a19bb`), `t7b` (`8ab20ae1`), `t9` (`8ecad8d6`), `t12b` (`3cf0d972`); then the arms between the two where it drops, until one step is found or the rule says spread. Each arm on its own copy in the chain, with the recorder loaded, **its old checksum shown first.**
3. For the step found: read in the code what it changed that a doubled-off runner feels (his lead at contact, when he turns back, who covers the bag, where the fielders stand, who catches the ball). Say it; test nothing.
4. Beside it, on the same arms, the two other bands (under 10; 25 up), so a move there is seen too.

## Told beforehand (the architect)
1. **The drop is in `hbfw2` (the working arm for bases), not in the ground ball's parts:** 7 in 10. 2. **One step carries half or more of it:** 7 in 10.

## Rules
Own branch `claude/r24-07b2f42` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first. Every reader prints its balls in play a game as proof before any row is read. Long jobs in the background. Commit and push after each arm. **Stop at 70,000 tokens by your own estimate; start the report at 55,000.** Report: the row on every arm with its error; the step found or "spread"; what that step changed; told and got; anything chosen after rows were seen.
