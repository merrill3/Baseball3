# Step 7b2u18: the steal's second judged play (owner's OK, 673b): the rule priced first, then seeds 683 to 686 played once and read once
**Read only this:** `CLAUDE.md`; this brief; `state.md` 684a (the rule) and 671a; `tools/lib/audit/r24-07b2u17/HANDOFF.md`; `tools/lib/audit/r24-07b2u9/HANDOFF.md` (the first verdict's procedure and scripts: `judge670.sh`, `rule670.json`, `null671.py`, `rows671.py`). Report as `state.md` section **686**. Nothing in `js/` or `tools/tests`. **Nothing is built, fitted or changed in the arm: it is `tools/lib/audit/r24-07b2u17/arms/e4.json`, checksum `d86d3bda`.**

## Part A. Price the rule. NO judged seed is played in this part
1. The copy and the proof (`copy684.sh`): `e4` must play `d86d3bda`. The build seasons 675 to 682 of `e4` and `who` (replay them; they are the same games).
2. Make `rule684.json` and a judge script from the first verdict's, for the rule of 684a: **30 judged rows** (the 20 unfitted of the 22; the foot between tries of one catcher; six feet or more behind; feet to go at the 5th and 95th; men caught at -4, -2, 0, +2, +4, +6 ft from the mean), MLB's number and error for each as 684's tables have them (the same reader both sides; the error the larger of sampling and MLB's years). Guards and reads as 684a.
3. **Price it as `null671.py` did:** a right model's readings drawn with the rows' own correlations from our seasons, four seasons a draw. Give the pass rate for K = 2, 3, 4, 5, 6 (no row past three, at most K past two). **K is the smallest that passes at least 90 of 100.** Say how MLB's three years fare against each other on the rows that have years, and what the rule can't catch (two or three arms you have played that should fail: `c4`, `e3`; do they?).
4. **Prove the judge on the build seeds** (675 to 678 and 679 to 682 apart): print `e4`'s rows and what the rule would say. *This is no verdict; it is the seeds the arm was fitted on.*
5. Commit and push. **Message the architect with K, the pass rates and the proof, and end your turn. Do not play a judged seed until the architect answers.**

## Part B. Only after the architect's word
1. Play seeds **683, 684, 685, 686** once, `e4` and `who`, in the background. **Commit and push the hashes before anything is read.**
2. Read once. Commit and push the read.
3. **Once the rows have been read, nothing is run again:** not the play, not the read, not another seed. A script that stops before the read may be mended and run again (say what was mended). A row that looks wrong is reported as it is.

## Report (section 686)
The verdict first, by the rule's letter. Then every judged row (ours with its error, MLB with its error, how far off, ours by season), the rows past two and past three named; the guards; the reads (never tries, by hand, the curve, runs against `who`); 614's rows past two. The architect's six told lines of 684a scored. Checksums and hashes. Your context at the end.

## Rules
Own branch `claude/r24-07b2u18` only; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Counts only: no MLB play text, no names, no raw rows printed or saved. Long jobs in the background. Stop at 90,000 tokens by your own estimate (sessions' estimates run at half the real count): print only what the brief names.
