# Step 7b2u2: the steal, WHEN we try (a candidate on a scratch copy)
*The architect's brief, Dec 29, 2026. Not dispatched until the owner answers on usage. Opus, medium. Report as `state.md` section 659. Seeds: build 667 to 670 (may be replayed), judged 671 to 674 (played once, read once). Nothing in `js/` or `tools/tests` changes: the patch lives in `tools/lib/audit/r24-07b2u2/` and is applied to a copy outside the repository.*

## Why (658, 658a)
We try second 3,063 times a season for MLB's 3,850, and it is when, not who: two out 4.7 of 100 chances for 9.7 (`CPU.steal.twoOut` .6 has the wrong sign); none out 8.2 for 7.0; ours reads no score (behind by four or more 6.8 for 1.5; level 6.9 for 10.1; ahead by two or three 6.7 for 12.3), no inning, no pitcher's hand (MLB 7.5 off left-handers, 9.0 off right-handers; ours alike). Third: tries level in all (1.87 for 1.77) but none out 2.3 for .9, behind by four or more 2.0 for .4, left-handers 1.9 for 2.4. *Checked by the architect on Retrosheet 2024 and 2025 with his own count: tries by outs 20.6, 35.4, 44.0 and 22.8, 35.6, 41.6 of 100; by score 83 330 491 1,141 656 837 409 and 63 294 525 1,187 653 765 374 (658: 21.5, 35.8, 42.7; 73 302 507 1,141 631 785 410).*

## Read only this
`CLAUDE.md`; this brief; `js/core/manager.js` lines 108 to 124 (`steal`) and `CPU.steal` in `js/core/tune.js`; `tools/lib/audit/r24-07b2u/HANDOFF.md` and its `cells.py`, `mlb658.py`, `ours658.sh`, `out/cells.txt`; `tools/lib/audit/r24-07b2y2/HANDOFF.md` with `copy650.sh`, `play650.sh`, `judge650.sh` as the pattern for a copy, a patch, a proof and a verdict. **Don't read `state.md` or the other papers whole.** A reader prints counts, never a play's words; no play text with players' names in any committed file or output.

## Part 1. MLB's cells, like for like
Rebuild 658's cells to the letter, then print them again **leaving out, on both sides, tries made on a full count with under two out** (184 a season in MLB, 27 in ours; that go belongs to a later step, with the ball in play behind it). These are the targets. Chances are unchanged.

## Part 2. The lever (Claude's default for the form)
`CPU.steal.when`, off as `null` (then the code runs exactly as today, `twoOut` and all). On: `go` is multiplied, in place of `twoOut`, by `O[outs] × S[score][late] × H[hand]`, with tables of their own for second and for third (`O`, `H`), and one score table for both. Score is the batting side's lead in seven groups (-4 or worse; -3, -2; -1; level; +1; +2, +3; +4 or more), `late` is the 7th on. Nothing else is touched: not `min`, `full`, `rate`, `judge`, `green`, not who is safe. **Proof:** lever off, `gametest 1000 7` is `7aa3cff8` with no levers and `39096a04` on `hbfw2`; lever on, all checks passed; hash the patched files.

## Part 3. The fit, on seeds 667 to 670 only
Arm: `hbfw2` plus the lever. Start every multiplier at 1 (and `twoOut` gone). Each round: play the four seasons, set each multiplier to itself times MLB's cell over ours, repeat until every fitted cell is within one error, at most six rounds. Keep each round's table in `out/`. **These cells are inputs read back; say so wherever they pass.**

## Part 4. The verdict, once
Before 671 to 674 are played: push the arm, the judging script and your told range for every row. **Check your context first; if it is over 150,000 by your own estimate, write `HANDOFF.md` and stop: a fresh session plays the read.** Hashes of every output are pushed before any is opened.

**Judged (26 cells; errors are the pair's, MLB's years and our four seasons):**
- *Fitted, tries of 100 chances, less the full count under two out.* Second: outs none, one, two; the seven score groups; the seven score groups from the 7th on; left-hander, right-hander (19). Third: outs none, one, two; left-hander, right-hander (5).
- *Not fitted.* Tries of second in all, like for like. Outs of 100 tries of second in all (today 20.4, one error 1.0): it must not move by more than two errors.
- **A sheet needs: no more than three of the 26 past two errors, none past three; and of 614's 37 rows no more than four past two errors, none past three, none of the choice's own rows** (first out at third or home, double plays by state, infield hits). *A perfect model passes this about 9 times in 10: 26 cells at two errors give three or fewer misses 97 times in 100, the 37 rows 97.*

**Read, not judged (print each with MLB, ours, the error, the four seasons' lowest and highest):** outs by score for second (21 cells, how many are past two errors: this is the check that outs and score multiply); third by score; tries by the runner's speed, each side's own fifths; the spread among runners of 60 chances and among clubs, 10th, 50th, 90th; outs of 100 tries by outs, by score and by jump; first and third; innings; runs a team-game; steals and men caught a season at each base.

## Told by the architect (each with what would overturn it)
1. No more than two of the 24 fitted cells past two errors on the judged seeds: 4 in 5. *Overturned by the late score groups if four seasons of ours are too few for them.*
2. Tries of second in all within two errors: 7 in 10. *Overturned if outs and score don't multiply (the 21 cells).*
3. Outs of 100 tries stay between 19.4 and 21.4: 4 in 5. *Overturned if the new tries with two out go to slower runners than today's.*
4. By speed, the two slowest fifths end over MLB by .5 of 100 or more each and the two fastest under by 1 or more: 3 in 5. *Overturned if MLB's two-out chances lean to fast runners more than ours.* This is the next step's work (who), not a fault of this one.
5. 614's rows pass as set: 4 in 5. Runs move by less than .03 a team-game: 4 in 5.
6. The 90th runner's tries stay under 17 of 100 for MLB's 19.7: 7 in 10.

## Not in this step
The full count under two out; who tries (the jump against speed, the habit, the runner's judgment); first and third and whether the defense throws; the lone go from second; steals of home; pitchers' times to the plate. No second candidate: if the verdict misses, report and stop.

## Report (section 659)
The cells with MLB, ours, the error, the told range, the four seasons' lowest and highest, pass or miss; the fitted tables; what cancels; told and got; what isn't verified; your context at the end. Branch `claude/r24-07b2u2`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Then message the architect in eight lines or fewer.
