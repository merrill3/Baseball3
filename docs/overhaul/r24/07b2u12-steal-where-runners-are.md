# Step 7b2u12: the steal, where runners are at the catch (a measure, then one refit on a scratch copy; no verdict)
*The architect's brief, Dec 30, 2026. Opus, medium. Report as `state.md` section 674. **Scratch copies only: nothing in `js/` or `tools/tests`. Build seeds are 675 to 682 (all spent). Seeds 683 to 686 are NOT played.** Three parts in this order; commit and push after each; `plan.md` first with your own told lines. Who goes (673's part 3) is NOT this step's: its tables are refit only as far as the tries' totals need.*

## Read only this
`CLAUDE.md`; this brief; `state.md` sections 673 and 673a only (grep); `tools/lib/audit/r24-07b2u11/` (`plan.md`, its readers of Savant's list of tries, `feet673.py`, `mend673.py`, `emu673` and what its hand-off or report names); `r24-07b2u9/HANDOFF.md`, `rows671.py`, `round671.sh`; `r24-07b2u8/fit670.py`. In the scratch copy's `ball.js` only `stealMargin` and `steal`, whole. Savant as 673 fetched it, one request at a time, a plain generic User-Agent. Tables with names stay outside the repository; **never print a raw row or the head of a download, to a file or to your own screen; counts only.**

## Part 1. Where the spread comes from (no play beyond replaying `c4` on 675 to 682)
On MLB's tries (delayed steals left out, and said how they are told apart) and on ours, the same code:
1. The sd and the 5th, 10th, 25th, 50th, 75th, 90th, 95th of: the lead; the gain; **the feet off the base at release (lead and gain added)**; the feet to go at the catch. The correlations between lead and gain, between the feet at release and the feet covered from release to the catch.
2. **How the spread grows from release to the catch:** the sd at the catch over the sd at release, both sides. In ours it should be about his speed at the catch over his speed at release.
3. **Say which it is:** (a) MLB's tries are narrower than ours at release once lead and gain are added (the gain alone is widened by a loose first instant); (b) they are as wide at release and narrow after it (then what narrows them: the pitch's flight, who is thrown on, something else); (c) neither can be told.

## Part 2. One refit, arm `d1` (at most four rounds, on eight seasons)
By part 1's answer. If (a): `STEAL.try.sd` fitted on **the feet to go at the catch: MLB's sd and its 10th and 90th** (not on the gain's spread); `STEAL.after` on the catcher's tenth (10.2); the level on men caught; `STEAL.run` on the mean gain; Hold on pitchers' lasting spread (.95 ft) **read the same way on both sides**; the rest as `c4`. If (b): fit what part 1 names, and say so in `plan.md` before the round. If (c): stop after part 1 and report.
**With every lever of this step off, the old checksums** (`7aa3cff8`, `39096a04`, `dab3db07`, `2dae6f0f`, `7387b0ea`, `d7cee792`, `a0fd223e`, `76e3a75d`).

## Part 3. The rows, on the eight seasons (no verdict)
1. The 22 judged rows of `rule670.json`, ours and MLB's, errors as 671.
2. **New rows, to be judged next time (673a):** the foot between tries of one catcher-season (MLB 3.39 (.11) without delayed steals; by year); men caught of 100 by feet from the side's mean (-4 to +6 by twos); tries six feet or more behind, of 100; the feet to go at the catch, 5th to 95th.
3. **Read:** the gain's spread and the foot at release (ours against MLB's 3.61 and -3.5): **if MLB's gain carries a loose first instant, how many feet of error would give both MLB's spread and MLB's flat foot from ours? One number should serve both; say whether it does.**
4. The guard rows; 614's rows against `who`; runs.

## Told by the architect (each with what would overturn it)
1. It is (a): MLB's lead and gain on a try pull against each other (r under -.2) and its feet at release spread 3.3 ft or less: 3 in 5. *If MLB's are as wide as ours at release, my reading in 673a is wrong and the narrowing is after the release.*
2. Fitted, `try.sd` comes out .13 to .16 s (from .196) and `after` rises to .22 to .27 s: 3 in 5.
3. The foot between tries then reads 3.2 to 3.8 (from 4.42): 7 in 10; the catcher-season foot 3.2 to 4.0 at a tenth of 10.2: 7 in 10.
4. One error of 1.5 to 2.8 ft in the gain serves both MLB's spread and its flat foot at release: 1 in 2.
5. Runners' spread in men caught (5.6 in MLB) falls under 4.5: 1 in 2. *A narrower jump takes luck out of each runner's outs, and may take his own differences out with it.*

## Report (section 674)
Lead with part 1's table and its answer; then part 3's rows (ours, MLB, errors), the new rows first; then the fitted levers. Percentiles with every spread. What cancels. Told and got. What was chosen after rows were seen. Checksums and the patched files' hashes. Your context at the end (**count generously; at 150,000 close the part you are on and write HANDOFF.md**). Branch `claude/r24-07b2u12` from `claude/optimistic-rubin-5osy34`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
