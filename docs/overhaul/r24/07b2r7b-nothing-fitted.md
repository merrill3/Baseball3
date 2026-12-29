# Step 7b2r7b: the runner behind the lead, a trial with nothing fitted (scratch copy; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2r7b` from the work branch. **Report:** `state.md` section 636 (two hashes). **Based on:** docs version 587; 632, 632a, 634, 634a, 635, 635a, 635b, 635c.

## Read first
`CLAUDE.md`; `state.md` 635 and 635a (then 632, 634 as needed); `tools/lib/audit/r24-07b2q/HANDOFF.md` and the runner session's own hand-off in `tools/lib/audit/r24-07b2r7/HANDOFF.md` (how to rebuild the data and the scratch copy, the arms, the traps). `node tools/docs-index.js --grep=word` finds a section without reading the file.

## Why
MLB's runner behind the lead tags up about 420 times a season; ours never. Two readers that were to size his ask failed their controls (635). **This step sizes nothing.** It writes the rule from numbers the game already has and compares counts with counts.

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
0. **Rebuild** by the hand-offs (the newer one says it hasn't been run from nothing in one go: say what it lacked). Lever off `7aa3cff8` (seed 8 `7bb6f478`); `hbf` `d6d13505`, `b2d7bfc8`; `hbm` `d98c698d`, `833731b3`. **The recorder (`rec49.js`) writes no row for a man on first and none for a runner doubled off: add both on the scratch copy first, and prove on `hbf` that the rows it already wrote are unchanged.** An out on a try is a runner put out at the base ahead or past it; a runner doubled off is no try (635b, 635c).
1. **The rule, on the scratch copy, as an arm of its own on `hbf` (call it `hbr`), with no new number:**
   - **The defense:** as today it throws at the lead runner when it would today. **When it wouldn't throw at him (he has too much to spare) and a runner behind is going, it throws at the runner behind.** When nobody behind goes, as today.
   - **The runner behind** (from second with a man on third; from second and from first with the bases full; from first with a man on third or second): he goes only if the lead goes. **If the throw is for the lead, he has until that throw could be turned back at him:** the game's own seconds for a throw that is cut and sent on to his base, if the game has them (read `ball.js` whole: the throw's seconds, the cutoff in its comment at line 68, the relay). **If it has no such seconds, say so and stop that branch: don't make a number.** If the throw is for him, he runs the race the game already runs for a lone man at that base, with the same ask (`tagupAsk`) and his own error.
   - The manager is asked about the lead runner only, as today. The box score and the replay may be left rough on the scratch copy; say what a build would need.
   - **Every place a choice had to be made that this brief doesn't settle: write it down as Claude's default, and take the one with no number in it.**
2. **Play `hbf` and `hbr` on seeds 623 to 626** (they are build seeds: 635 played `hbf` and `hbm` there). Count in ours exactly what `tools/lib/audit/r24-07b2r7/` counted in MLB (`out/behind.txt`): he goes, of 100 flies, by state, by what the lead did, **by field and depth (fifteen cells)**, by outs, by his speed in fifths; his outs of 100 tries and where; the lead's goes and outs, unchanged or not. **MLB each year alone beside it.**
3. **Read it:** cell by cell with errors; the field order; the low at 290 to 320 ft; his outs (MLB 17 of 920); the man on first. Every A gate (A1 to A7) and B gate, and the choice's gates (628a) against `hbf`: **the lead's rows must not move by more than two errors of the pair, since the defense throws at him exactly when it did.** Runs a team-game as a check only.
4. **If it misses:** say where and which part of the rule the miss is in (the defense's throw; his time against a cut throw; his ask). **At most one number may then be sized, on MLB's 2024 and 2025 counts only, and judged on 2026's and on seeds 627 to 630.** If it would take more than one, stop: say what an outside question would ask.
5. **If the fifteen cells are reached (suggested, not decided: ten or more within 10 of 100, none past 25, his outs under 4 of 100 tries, no row of the lead's moved):** read `hbf`, `hbm` and `hbr` once on 627 to 630 (hashes first) and write a sheet: every old and new line, the order of draws, a count of where the rule acts, tests to write, its gates for a later verdict.

## What could cancel
His goes against his outs; the defense throwing behind the lead against the lead's own rows; right field's many goes against left's few inside one total; shallow and deep inside one field; none out against one out (with one out, an out on the lead ends the inning and his going isn't written down in MLB: count ours the same way).

## Rules
Paper and scratch only; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; players are never "he" in the game's own text (reports may). Never play 585 to 590. Downloaded data stays outside the repository. One named mend to a failed reader, then stop. Nothing to `main`, no pull request, `docs/plan.md` untouched.

## Report (section 636)
The answer first; told and got; the fifteen cells, MLB by year and ours; decisions; what isn't verified; the sheet or why there is none. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
