# Step 7b2u9: the steal's last round and the verdict's rule (scratch copy; no verdict)
*The architect's brief, Dec 30, 2026. Opus, medium. Report as `state.md` section 671. **Scratch copies only: nothing in `js/` or `tools/tests`. Build seeds 675 to 678 only; seeds 679 to 682 are NOT played, not to prove a script either.** Four parts in this order; commit and push after each. Write `plan.md` first (what each part does, your own told lines). Part 4 is dropped first if context runs short.*

## Read only this
`CLAUDE.md`; this brief; `state.md` sections 670 and 670a only (grep); `tools/lib/audit/r24-07b2u8/HANDOFF.md` (its step 4 is this step's part 3) with `read670.py`, `hold670.py`, `fit670.py`, `round.sh`; `tools/lib/audit/r24-07b2u4/null662.py`, `rule662.json`, `judge662.sh` (the shapes). Savant as the hand-offs fetch it, one request at a time, a plain generic User-Agent. Tables with names stay outside the repository; **counts only in anything committed or printed.**

## Part 1. MLB's rows, on one ruler and with MLB's own years' errors (no play)
1. **Every judged row** (670's two tables, less the rows 668a, 669a and 670a made read-only: the release's feet, thirds of gain, first and third, third with two out, men caught by the pitcher's hand): MLB's value by year (2024, 2025, and 2026 where the table has it), and **its error as the larger of the sampling error and the spread between those years**. Say for each which it was.
2. **The 90th pitcher against the 10th:** sort ours as MLB's are sorted, by a season's measured gain (the same pitches, the same least count of chances), on both sides. If our seasons don't record that gain, record it (the reader's side only) or use the gain on tries on both sides; say which.
3. **Pitchers' spread in tries against:** MLB's by year, the same way.

## Part 2. One round, `c3` (two at most)
`STEAL.hold.sd` to its aim (pitchers' lasting spread of gain on tries .95 ft; `c2` gave .85); the rest refitted as 670 did. Read all rows on the build seeds with part 1's rulers and errors: ours, MLB, errors; which are past two and past three.

## Part 3. The verdict's rule and the judged play
1. `rule670.json`: the judged rows with MLB's value and error.
2. **How often does a right model pass** "none past three errors and at most K past two", K = 1 to 5? Draw it (whole seasons of `who`, `b2`, `c2`, `c3`, each less its own arm's mean, so rows keep their ties; and by resampling games). **Name the K that passes 9 times in 10 or more.** Then: **do MLB's own years pass it against each other**, on the rows that can be read by year? If not, the rule is too hard: say what rule they do pass.
3. 614's 37 rows keep their own rule (`r24-07b2u2/sd614.json`; 650c, 659a).
4. `judge670.sh play SEEDS` and `read SEEDS`: plays the arm and `who`, commits the seasons' hashes before reading, prints every row and the verdict. **Proved end to end on 675 to 678.** A fresh session will run only this on 679 to 682.
5. **Say plainly whether `c3` meets the rule on the build seeds.** That is not a verdict. If it doesn't, name the rows, and the judged seeds stay unplayed.

## Part 4. Why are runners caught less off left-handers? (a read, if Savant's tables give it; else say so)
MLB: gain the same off both hands; tries .78 as often; caught 19.1 for 22.1. Read what can be read by the pitcher's hand: who goes (runners' speed, their own safe rate off right-handers), the lead, the distance at the catch, the catcher's time. **A group sorted by an outcome is not then read on that outcome.** Nothing is built.

## Told by the architect (each with what would overturn it)
1. On MLB's ruler our 90th against 10th reads 2.1 to 2.6: 7 in 10.
2. `hold.sd` comes out .070 to .078 s and the spread in tries against .48 to .52: 3 in 5. *If it stays under .47, something besides the delivery sets pitchers apart (throws to first, their clubs), and it is noted, not guessed at.*
3. MLB's years differ by more than the sampling error on at least a third of the rows: 3 in 5.
4. K comes out 3 or 4: 3 in 5.
5. `c3` meets the rule on the build seeds: 3 in 5. The distance at the catch stays about half a foot short: 4 in 5.

## Report (section 671)
Lead with part 2's rows (ours, MLB, errors), Hold's first; then the rule, its pass rate, and MLB's years under it; then whether `c3` meets it on the build seeds; then part 4. Spreads with 10th, 50th, 90th. What cancels. Told and got. What was chosen after rows were seen. Checksums (the six old ones, `c2` `a0fd223e`, `c3`) and the patched files' hashes. Your context at the end (**count generously; at 150,000 close the part you are on and write HANDOFF.md**). Branch `claude/r24-07b2u9` from `claude/optimistic-rubin-5osy34`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
