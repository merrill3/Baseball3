# Step 7b2f57: a sweep: which judged rows and inputs read infield DEPTH from the hand-made mark, and which readers split plays by the description's adverbs (reading code and counting; nothing under `js/`; no season played; report 745)
**Your branch: `claude/r24-07b2f57`. Nothing under `js/` or `tools/tests`. No verdict; no fix: a list.**
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 724b and 742a (why), 717 and 717a (the ground ball's 75 rows in six groups and their ruler), 722 and 722a (`t16f`'s judged play: which rows missed), 689 and 689b only for where the steal's 30 rows are read (by offset). Then the READERS those sections name, and only the functions that make a row.

## Why
- **724b:** Savant's hand-made mark (`hc_x`, `hc_y`) is a click on each park's diagram. On the infield its depth is 6 to 9 ft shallow at second, third and short (first base about right) and differs by park by 2 to 16 ft. Its DIRECTION and everything in the outfield stand. The tracked point (Savant's infield Outs Above Average play data) is the place.
- **742a:** MLB's play text drops "sharply" and "softly" from any play that made two outs: a word in the description follows the result.

## Do
1. **The 75 rows of the ground ball, one line each:** its name and group; MLB's side read from (a) the hand-made mark's DEPTH (distance from home, or a cut by it, or a distance between the mark and a base or a fielder), (b) the mark's direction only, (c) the tracked point, (d) neither (counts by who fielded it, exit speed, launch, the result); and whether a word of the description enters, and which word. Give the reader's file and line.
2. **The same for the steal's 30 rows** (likely none; say so in one line if so) and for **the inputs `t16f` was built from** that came from MLB's positions (where fielders stand, depths of pick-up, "within N ft of second", the hole's side and the like): which measure each used.
3. **For each row under (a): how much could 6 to 9 ft move it?** Where the tracked point exists for the same plays on this data (the joined table the earlier readers made), re-count MLB's value with the tracked depth in place of the mark's and print old and new with errors. Where it can't be re-counted, say so and why.
4. **For each row with a word:** does the word's presence depend on the result (count the word on plays that made no out, one, two: counts only)? Re-count the row without the word where that is possible.
5. **The list that matters:** rows whose MLB value moves past one error; for each, whether `t16f` passed or missed it in 722 and whether the new value makes ours nearer or farther.

## Told beforehand (the architect)
1. **Ten or fewer of the 75 read depth from the hand-made mark:** 3 in 5. 2. **At least two rows move past two errors when re-counted with the tracked depth:** 1 in 2. 3. **No row of the steal's 30 is touched:** 9 in 10. 4. **At least one of `t16f`'s inputs (not only its judged rows) came from the mark's depth:** 1 in 2. 5. **A description's adverb enters five rows or fewer:** 3 in 5.

## Rules
Own branch only; never `main`; no pull request; none of the five docs. Counts only from MLB's side: no play text, no names, no raw rows printed or saved, to a file or your own screen; never print a downloaded file's first lines, header included (take column names from the earlier readers). If MLB's files must be fetched again: the earlier steps' routine, a generic User-Agent, one request at a time, stop if a site refuses; data stays outside the repository; Python on it with `-I`. Write only into `tools/lib/audit/r24-07b2f57/`; before each commit `git status --short` shows nothing outside it and `state.md`. Change no earlier reader: copy what you re-count. Order if room runs short: 1, 3, 5, 2, 4; a `HANDOFF.md` names what isn't done. Stop at 70,000 tokens by your own estimate; start the report at 52,000; read code by function, not by file.
