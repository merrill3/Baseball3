# Step 7b2r8: the runner's clock on hits and the infield's choice, the one verdict on seeds 585 to 590 (nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2r8` from the work branch. **Report:** `state.md` section 614 (the number kept for this verdict; two hashes). **Based on:** docs version 603; 620a, 622, 622a, 632a, 634a, 638a, 648b; the plan already written for it, `tools/lib/audit/r24-07b2r5b/v614/plan.md`.

## What changed, and why it can be played now
622a held the verdict because one row was known to miss: **outs of 100 tries, first to third on a hit in the air, under two out** (MLB 3.0, ours 1.7 to 1.8). 632 and 634 found it is one place, left field (9.2 against 2.3), about 5 or 6 outs a league-season, and that public data can't tell the runner from the throw. **The owner's choice (Dec 29, 2026): "Yup, record the left-field row as a known small miss, keep going."** So that row is READ and reported, with left, center and right apart, and is not a gate. Every other row stays gated as written. *This is the owner's change to a gate, made before the seeds were played, with the miss measured and named; it is not a gate dropped to pass (charter 5.12).*

## The arm
**`hbfw`, the working arm** (`tools/lib/audit/r24-07b2w/arms/hbfw.json`; `gametest 1000 7` `8044a012`, seed 8 `dc3a3d83`; lever off `7aa3cff8`, `7bb6f478`). It holds the runner's clock on hits with the three words (622a), the infield's choice (`BALL.two.pick`), and `WP.scale` 1 (638a). Replay both checksums first. Arms run with `LEVERS="$(cat ARM.json)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js`; without `B3_TWEAK` levers are silently ignored. The plan's lines that say `hb10` or `hb15` read `hbfw`. The reference for rows that are read "less the reference" is the plan's (`h8`); if it no longer plays on today's `js/`, use lever off and say so.

## Do
1. **Before anything is played:** write the told note for `hbfw` in `tools/lib/audit/r24-07b2r8/plan.md`: **every gate in one table, each with where it is written** (B1 to B8 and A1 to A5: `tools/lib/audit/r24-07b2r5/gates.md` and 620a; outs of 100 tries first to third on the ground under two out and with two out, within two errors; the infield's choice's own gates: `07b2q3-infield-choice-build.md` and its ruling), **what each count is made of and who scored it** (642a), MLB's value and error, your told range for six seasons and the chance of a miss. Told ranges come from seasons already counted on `hbfw` or its parents, never from 585 to 590. **If a gate's wording is unclear or two papers disagree, stop and message the architect; don't choose.** Push it.
2. Play seeds 585 to 590, `hbfw` and the reference, once. **Push the hashes unopened.** Then read once with the plan's readers.
3. **A miss is a miss.** No replay, no other seeds, nothing tuned, no row moved from gated to read after the read.
4. **Read and reported, not gated:** outs in the air under two out, all fields and by field (left, center, right), by depth in left; double plays, force plays and a runner only of 100 chances by men on base; runs, singles, doubles, triples; first to home on a double; wild pitches and passed balls a team-game beside .343; the spread between runners (tries by the runner's speed, slowest to fastest fifth) beside MLB's 22 to 32.
5. **Faults that cancel:** tries level with outs short (635c's family); B2 on the ground (ours over MLB because of our balls and men, 622a); anything the read shows.

## Rules
Nothing in `js/` or `tools/tests`; `docs/plan.md` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; no MLB play text with names in any committed file; Montreal out. Seeds 585 to 590 only: never 449 to 452, 561 to 566, 573 to 578, 627 to 630, 651 to 666. Nothing to `main`, no pull request. If your context reaches 250,000 tokens, stop after the part you are in, write `tools/lib/audit/r24-07b2r8/HANDOFF.md`, and say in the report how full your context was at the end.

## Report (section 614)
The verdict first: every gate, pass or miss, in one table with MLB, ours, the error and the gate. Then the read rows; told and got; what cancels; what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
