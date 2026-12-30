# Step 7b2u10: the steal's verdict (the judged seeds, played once and read once)
*The architect's brief, Dec 30, 2026. Opus, medium, short. Report as `state.md` section 672. **Nothing is built, fitted or changed. Seeds 679 to 682 are played once, by the script, and read once.** No other seed is played. Nothing in `js/` or `tools/tests`.*

## Read only this
`CLAUDE.md`; this brief; `tools/lib/audit/r24-07b2u9/HANDOFF.md` (it is the whole procedure); `state.md` section 671a only (grep "^### 671a"). Do not read the readers' code unless a step stops.

## Do
1. The copies and the proof, as the hand-off's step 1: the arm `c4` must play `76e3a75d`, the patched files' hashes as `out/patched.txt`. If not, stop and report.
2. `sh judge670.sh play 679 680 681 682` in the background (the harness's background option, so that you are woken). **Commit and push `out/verdict/hashes.txt` before anything is read.**
3. `sh judge670.sh read 679 680 681 682`, once. Commit and push `out/verdict/read.txt`.
4. **The rule, set before the play (671a):** the 22 judged rows: none past three errors, at most 3 past two; 614's 37 rows: at most four past two, at most one past three. The script prints the verdict by it.

## If something stops
A script that stops before the read may be mended and run again (say what was mended). **Once the rows have been read, nothing is run again:** not the play, not the read, not another seed. A row that looks wrong is reported as it is, with what you suspect.

## Report (section 672)
The verdict first. Then every judged row (ours, MLB, the error, how far off), the rows past two and past three named; the guard rows; 614's rows past two; runs a team-game against `who`; our rows by season where the script prints them. The checksums and hashes. Your context at the end. Branch `claude/r24-07b2u10` from `claude/optimistic-rubin-5osy34`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
