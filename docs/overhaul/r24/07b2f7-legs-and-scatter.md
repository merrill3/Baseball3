# Step 7b2f7: the infield's legs and scatter, one paper for the pair (nothing in `js/`)

**For:** a fresh cloud session, branch `claude/r24-07b2f7`. **Report:** `state.md` section 624 (two hashes: your told numbers pushed first, then the report). **Based on:** docs version 570. Base arm `tools/lib/audit/r24-07b2r5i/arms/g8.json` (`eb4c1a9b`).

## Read first, in this order
1. `tools/lib/audit/r24-07b2f6/HANDOFF.md` (how to rebuild and run everything; the traps).
2. `state.md` 621 and 621a, 615 and 615a, 605 and 605a, 598 and 598a (find them with `grep -n "^##* 621\. " state.md`; read with an offset, not the whole file).
3. `docs/overhaul/part1-charter.md` section 5.11 (R2, R3, R5).

## Where things stand (measured)
Of 1,000 low balls (launch under 9.5, Savant's whole degrees) ours let 198 through the infield, MLB 194: three faults that cancel. **Legs too long:** on MLB's balls with MLB's starts today's legs let 177 through. **Scatter too wide:** our men stand 7.5 ft off their spot each way at random; MLB's by man, deep; across: third 10; 5, short 4; 5.5, second 3.5; 6, first 6.5; 3.5. **The bat's balls** (+9 or so): not yours; another session's. Two tries at the legs alone missed (`P0`, `Q0`: the table in the hand-off), both made with the old scatter and first base at 7.5.

## Tell first
Before each part that reads or tosses: what you expect, pushed.

## Parts
1. **Rebuild** by the hand-off's list; say what it took and what in the list was wrong. Proofs: levers off `7aa3cff8`; `g8` `eb4c1a9b`; the scratch engine tosses `Q0` as recorded.
2. **Remake the worlds with 621's starts** (first base as measured). **The two rulers' controls again** on the remade worlds: zero (within .5; cells 0 to 1.8) and a known difference read as about three quarters of itself. If a control fails, stop and say so.
3. **`v0`, `P0`, `Q0` read again** on both rulers, 2024-25 and 2026 apart, **with MLB's directions as written and as put right**: how much of each old miss was first base and scatter.
4. **One candidate.** Scatter fixed at 621's pairs: it is measured, not a free number. Legs fitted on 2024-25's odd games only; read on the even games and on 2026. Name the point, push it, toss once. No second point in this step.
5. **Gates (598a's, never loosened), every one at once, under both directions:** MLB's plays run again within 1.1 of 100 at third, short and second, 2024-25 and 2026 each; the 66 cells, at most 4 past 8. **Read beside them, as whole shapes:** by feet aside (third's level hid misses that cancelled: -3.6 to +6.2), by speed, by hand; infield hits of 1,000 (MLB 68 to 71) and outs of 100 (71.9).
6. **Seasons, as a check and not a judge** (the bat isn't mended, so expect about 9 over MLB): the candidate's legs and scatter on `g8`, scratch seeds 607 to 610: low balls through written Savant's way, outs, infield hits, by position; runs and homers as checks only.
7. **A sheet only if every gate is reached at once:** the words and values, the checksums, the gates, what a verdict would read. If not: which gate, by how much, and stop. **No build: a new try at the infield's reach in `js/` needs the owner's OK.**

## What could cancel (name what you find)
Legs against scatter; third against the middle; feet aside one way against the other; backhand against forehand; the rulers' three-quarter reading against a real miss; directions as written against put right; 2025 against 2024 and 2026.

## Rules
- Paper only: nothing in `js/` or `tools/tests/`. Scratch copies outside the repository. Downloaded MLB files stay outside the repository; Python on them with `-I`; fetch only from baseballsavant.mlb.com as the hand-off's script does, with a plain client name.
- Don't play seeds 449 to 452, 561 to 566, 573 to 578, 585 to 606, or any from 611 up. Montreal out of every engine reading.
- A number is never fitted on the rows that judge it. Spread and percentiles with every measure. A miss is a miss.
- Commit and push often to `claude/r24-07b2f7`; leave `docs/plan.md` alone; merge nothing; no pull request; never `main`.
- No model names in anything pushed. Commit messages end with the lines your environment gives.

## Report (section 624, appended to `state.md` on your branch)
Told and got; the tables; your own decisions (each "Claude's default"); what isn't verified; what you'd do next. Then message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer, with your context used.
