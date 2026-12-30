# Step 7b2f17: the infield's fourth try, part 3: balls the pitcher touches (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 679 and 679a (and 677's section 3 for the misplay's form); `tools/lib/audit/r24-07b2f16/HANDOFF.md`; `tools/lib/audit/r24-07b2f15/copy15.sh`; the pitcher's fielding in `js/core/ball.js` (read the whole function before you say what it does). Report as `state.md` section **681**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 are NOT played. At most two rounds.** The base is `t1c` (679).

## What is known
On hard low balls the pitcher touches first, MLB's batters hit 26.1 of 100 and lose 16.2 (4.8) for each second slower; ours 6.8 and no fall. Soft chops 10.0 for 2.8. His errors 1.3 of 1,000 low balls for .6. He is over half of what infield hits by sprint speed still lack (.61 a ft/s for .51). *My reading, to check, not an input:* a hard ball an MLB pitcher touches is mostly a deflection, so it nearly always costs time; ours is a clean pickup or nothing.

## Part 1. The aims, on paper (MLB from the downloads of 7b2f16; counts only)
1. **How often:** of 1,000 low balls, how many the pitcher touches first, by exit speed (the five bands of 677) and by hard or soft, chop or not: MLB and ours (`t1c`). *If ours touches far more or fewer, say so before anything is fitted: the part may be about reach, not about misplays.*
2. **What happens:** on those, outs, hits and errors of 100, by the batter's time to first (four bins are enough for the pitcher) and by exit speed, MLB and ours; and who ends with the ball (the pitcher or another infielder).
3. **The offset:** infield hits on balls of 10 degrees and up, of 100 balls in play, by who touched them first and by exit speed, MLB and ours (ours gives 1.02 for .46).

## Part 2. The part (`t3`)
The pitcher gets his own misplay, in 677's form: **at most two new numbers** (his chance in place of the infielders' `at`, and his own mean time lost; the slope `ev` and the scorer `err` stay the infielders' unless part 1 shows they can't). Fitted on part 1's read 2 (hits and errors by time and exit speed, balls he touches first). With its lever off, `t1c`'s checksum `cfa2be74` comes back.
- **Not fitted on:** who ended with the ball (the judge), infield hits by sprint speed, the four infielders' curve, the 55 rows, double plays, balls of 10 degrees and up.
- If part 1 shows the gap is how often he touches a ball at all, stop after part 1 and report: that is a different part and a ruling.

## Part 3. The read
679's tables with `t3` beside `t1c` and MLB: the curve by man (the pitcher's own row now fitted; the four must not move); who ended with it, in all and by exit speed; infield hits by sprint speed, in all and by who touched first; soft chops by man (read; part 4's); errors by man; double plays (level, fall, and by the batter's side); the rows by feet; part 1's read 3; runs (read only).

## Told beforehand (the architect; each with what would overturn it)
1. **Ours touches as many low balls as MLB's pitcher, within a quarter:** 1 in 2. *If not, the part is reach.*
2. **His chance of a misplay on a hard ball lands over 60 of 100, and his mean time over the infielders' 1.33 s:** 3 in 5 each.
3. **Who ended with it: hits from -4.8 to within 3 of MLB; outs stay within 5:** 3 in 5; 7 in 10.
4. **Infield hits by sprint speed within two errors of .61:** 1 in 2.
5. **The level of infield hits of 100 balls in play goes over MLB's by more than .3** (the balls of 10 degrees and up are no longer offset): 3 in 5. *This is expected and isn't mended here; it is why read 3 is in the brief.*
6. **The four infielders' falls each move by under one error:** 4 in 5.

## Rules
Own branch `claude/r24-07b2f17` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Long jobs in the background. `plan.md` first with your own told lines. Stop at 150,000 tokens of context, counted generously; check before each round. Commit and push after each part. A paper fit isn't corrected cell by cell from played arms. Report: the measure first, then rows, levers and what they trade against, what cancels, told and got, what was chosen after rows were seen, checksums (lever off: `39096a04`, `7aa3cff8`; `t1c` `cfa2be74`).
