# Step 1b: one shared judge

*Tools only, `js/` unchanged; Opus medium, a cloud session; branch `claude/r24-01b-judge`; report `state.md` **458**.*

**The question.** Can one tool, given a step's rule as a file, say before the step is sent whether the rule is sound, and afterwards judge the build? Twelve of 23 ship runs were lost with the plan as a cause (451), most of them through a rule or a judge written by hand.

## What is built: `tools/lib/audit/rule/`
**The rule file (JSON),** one a step: its lines (id, what is read, over which seasons, the band as numbers or as "head plus or minus", the kind: gate, guard or read), the lever or the measured reason for each gate, MLB's value with its seasons and interval, the script of each guard that isn't read from seasons, the seeds (fitting, judge, reserved).

**Commands**
1. `lint`: stops on a gate with no lever or reason; a guard whose script doesn't exist or doesn't run on today's engine; a line nothing in a season file provides; two lines that can't both hold; a band that narrows as the judge gets longer; a judge seed that is spent or reserved (79-90, 97-99, and everything the log below lists); an MLB value from one season alone.
2. `chance`: from stored seasons of the build and the head, the chance that every line passes at 6, 12 and 24 seasons, two-stage as in `r24b2/chance.py`, and each line alone. **And the other way:** the chance that today's engine passes, and that a build a stated step off on each gated number passes.
3. `judge`: one verdict from the stored judge seasons, only if the rule file was committed before the first judge season was made (read from git).
4. `season`: `r24b2/season.js` made general: the league line, and **the by-pitch card** (map rule 9b) for all types by side and role: whiffs, chase, ground balls / liners / fly balls / popups, exit speed, hard-hit %, batting average and wOBA against, run value. MLB's side of the card comes from `r24arch/bytype/bt.py` extended to the same rows, for 2021-26 by season.
5. `seeds.json`: which seeds are spent, by which step, and which are reserved.

## Beside it (small, each its own commit)
- **The base kit re-pinned** to the engine with the sweeper (checksum 265673ac), as R2.4t's report (state 393) and `drift/drift.js` did it; the old kit kept.
- `tools/e2e/save-check.js`: made to expect today's save version by reading `B3.save.VERSION`, and its "export: wrong contents" failure explained. If the export itself is wrong, stop and report; don't change the check to pass.
- `tools/test.js --jobs=N`: runs the test files in N processes with the same output and the same exit code; the default stays as it is.

## It must reproduce the past (the gates)
1. The sweeper's rule as a file: the same 28 verdicts as `r24b2/out/judge.txt`, and the chance to pass 95.0 % at 12 seasons (within 1 point: the resampling is random).
2. Movement's second try: the same single miss (the changeup's hanger, 2.564 against 2.51). *Corrected Dec 23, after sending: its seasons were never stored, so the head and the build are remade on the old engine for the spent seeds 125 to 148; lines that need the no-Mastery arms are listed as not re-read.*
3. **The rule of `phase2-r24.md` 3.7 as first written,** before its reader: `chance` puts it far under 85 % (the reader read 28 to 38), and `lint` names the band that narrows with the judge's length.
4. The unchanged head fails the sweeper's rule.
5. `node tools/test.js`, `gametest.js 1000 7` and `boot-check.js` pass; checksum 265673ac; a test file for `rule/` in `tools/tests/`.

**Not in it:** no new gate for any step, no change to an old verdict, no `js/` change. If a past verdict can't be reproduced, say which side is wrong and why; don't adjust the tool to agree.

**Prediction (the architect):** 1, 2 and 4 come out at once; 3 needs the two-stage draw to agree with the reader's; the export failure is a stale check.
