# The second try's verdict (report: `state.md` section 600): how to play and read it. A hand-over note, in case another session does it
**Wait for the architect's word that the builder's proofs are in** (step 7b2r5j, branch `claude/r24-07b2r5j`). Seeds 555 to 560 are played **once**.
1. Check out the builder's branch in a folder of its own (`git worktree`); not on `claude/r24-07b2r4`.
2. Its off, `a8` and `g8` checksums (`node tools/gametest.js 1000 7`, with `LEVERS` and `B3_TWEAK=tools/lib/audit/r24arch/tweak.js`): `7aa3cff8`, `0798a1eb`, `eb4c1a9b`. Its seasons 104 to 107 against `out/hashes-104-107.txt` (`manifest.json` and `ok` left out).
3. The recorders' copy, **from the builder's checkout** (the script copies the checkout it stands in): `sh tools/lib/audit/r24-07b2r5/copy75.sh /root/w/copy82`. **Don't run `clock78.py` on it:** the build has the patch. If the hook that finds the tag-up lines stops on an assert, say so; don't loosen it.
4. `COPY=/root/w/copy82 sh tools/lib/audit/r24-07b2r2/play50.sh /root/w/r82 a8 arms/a8.json 555 556 557 558 559 560`, the same for `g8` (arms in this folder; about 2 minutes an arm).
5. Read: `SEEDS=555,556,557,558,559,560 REF=g8 python3 -W ignore told.py /root/w/r82 a8 g8` (gates, reads, where the outs come); `season75.py /root/w/r82 a8 g8` with the same `SEEDS`; then `eight.py`'s rows with its seeds, folder and the `8**.5` changed to six seasons.
6. Judge by `../r24-07b2r5/gates.md`, A1 to A7 as written, "less g4" read less `g8`. Told: 597's table. The runner-on-third split of singles is a read beside the gate, never in its place. Speak to: speed, across, second to third, outs by field, the outs as one line.

**What only this machine holds:** MLB's plays (`/root/w9/m.pkl`, `/root/w9/q-g4x.pkl`), `/root/w/outparks`, `/root/w/r77` (part A's six seasons, which `told.py` prints last). A fresh session has none of them and must get MLB's plays again (`../r24-07b2r/mlb.py`) before it can read. So the verdict is best read here.
