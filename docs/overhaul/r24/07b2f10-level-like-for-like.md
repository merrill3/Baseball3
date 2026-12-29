# Step 7b2f10: the infield's level like for like: the old bench rerun, MLB's scatter from outside the fit, and the glove (paper; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2f10` from the work branch. **Report:** `state.md` section 654 (two hashes). **Based on:** docs version 608; `state.md` 621, 631, 633, 651, 651a, 651c, 651d, 649d; **start from `tools/lib/audit/r24-07b2f9b/HANDOFF.md`** (its traps are the brief's), then `../r24-07b2f7/HANDOFF.md`.

## Why
651c found that MLB's "through" was counted by the first man to touch the ball and ours by who picked it up. Counted alike (an outfielder ended with it), our infield keeps 17.6 (1.3) of 1,000 low balls too many with 621's scatter, 11.8 with MLB's listed starts, 6.3 in today's game. Three pairs cancel on this play (651d). And the older bench (`../r24-07b2f9/cause9.py`, 633), which turned three candidates away, counted the unlike way too.

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
1. **The old bench, rerun like for like.** `cause9.py` with "through" as who ended with the ball on both sides: today's legs, and `P0`, `Q0`, `N1`, each with its error, by year, by speed (0 to 80, 80 to 90, 90 to 98, 98 up) and by degrees from the man. Beside each, what 633 printed. **Say plainly whether the three were turned away by the count and not by the reach.** No try is reopened here.
2. **651's cells of "through" by feet from the man, read again** like for like, sideways only.
3. **MLB's own scatter, from outside the fit.** The starts per plate appearance on the positioning pages' 10 ft grid (a square's number is its corner: half a square added), split into what the club chose (the batter, the side, the count, men on, outs) and what is left; the grid's own share taken out; **the reader tried first on planted scatter of 0, 3, 6 ft.** Sd, and the 10th, 50th, 90th of a man's distance from his club's usual spot for that batter, each position alone. Then the level read once more with that scatter in place of 621's.
4. **The glove.** Read the whole of what `BALL.quick` does before saying what our "gets by" is. Beside a scorer's "deflected by": is ours the same event? **A count that doesn't depend on it:** of balls that pass within 0 to 3, 3 to 6, 6 to 10, 10 to 15 ft of a man's reach line (your ruler, nobody charged), how many end as an out, an infield hit, an outfielder's ball, on each side, by speed. *Each side's three shares add to 100; say what each holds (errors, fielder's choices, deflected balls).*
5. **The three pairs, sized together** (651d): legs against scatter; reached against lost past the glove; through against infield hits. For each: its size, its error, and what the game would read if only one side were mended.
6. **The verdict:** what a reopening of the reach would need, each measured, fitted or missing. **No candidate. No seeds beyond the seasons the hand-off already names.**

## Rules
Paper only; `js/` and `tools/tests` untouched; MLB's data outside the repository; no play text with names in any committed file or printed output; Python on downloaded data with `-I`; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files. Spread and percentiles with every measure; each year alone. **For every count say what it holds on each side** (first touch or who ended with it; errors in or out). A fit is not a measurement: say which each number is. Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context reaches 250,000 tokens, stop after the part you are in and write `tools/lib/audit/r24-07b2f10/HANDOFF.md`; **say in the report how full your context was at the end.**

## Report (section 654)
The answer first: the level like for like with MLB's measured scatter, and whether 633's candidates were turned away by the count. Then told and got; the tables; what cancels; the verdict; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
