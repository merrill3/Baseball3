# Step 7b2u19: the steal after two missed verdicts: the measuring pass of charter 5.11 R2 (paper only; no arm, no fit, no fresh seed)
**Read first, and only these:** `CLAUDE.md`; this brief; `docs/overhaul/part1-charter.md` section 5.11, rule R2 only; `state.md` 686 and 686a, 684a, 672a and 673a (rulings); `tools/lib/audit/r24-07b2u18/` and `r24-07b2u17/HANDOFF.md`; `tools/lib/audit/r24arch/held.py` and `out/held.txt`; in the patched copy's `js/core/ball.js` the whole of `steal`, `stealMargin`, `stealOdds` and what they call. Report as `state.md` section **687**. Nothing in `js/` or `tools/tests`. Seasons: `e4`, `e4h` and `c4` on seeds already played (675 to 686), replayed with a recorder if a row was never kept. **No unplayed seed is played. No lever is fitted and no arm is made.**

## Part 1. Both failures on one sheet
For `c4` (679 to 682) and `e4` (683 to 686): every row past two errors, by how much, and what the second closed of the first (686a has the start). One table.

## Part 2. Why are runners who are ahead caught too often?
MLB catches 4.4, 8.3, 15.9 of 100 at -4, -2, 0 ft from the mean feet to go at the catch; `e4` 6.9, 13.0, 19.1; behind the mean ours is level or under.
1. **Everything random after the catch, read from the code:** each term in the race from the pitch reaching the catcher to the tag (exchange, the throw's time, the cover, the tag, the runner's last feet, the luck of a try and any part of it that isn't in the recorded feet to go), with its spread in seconds and in feet of the runner. The same for MLB where the lists give it (pop time, exchange, arm, the runner's speed).
2. **The curve on tries thrown on.** MLB's catcher doesn't throw on 13.9 of 100 (`held.py`: about a tenth wherever the runner is, more only far ahead). Give MLB's curve with held tries out, by your reader, beside ours. Ours throws on every try.
3. **A logistic through each curve:** the midpoint (feet at which half are caught) and the width, MLB (all tries; thrown on) and ours. Say in feet how much too wide ours is and which of part 2.1's terms could account for it. *A width is a measure; which term is at fault is a finding only if a second reading agrees (for instance the same curve by the catcher's pop time, or by the runner's speed at the same feet to go).*
4. Is "feet to go at the catch" read the same way on both sides (what Savant measures; what our recorder writes)? One paragraph, from the code and Savant's own definitions.

## Part 3. Left-handers
All twelve played seasons of `e4` together, and `e4h`'s eight: by hand, the lead on tries, feet at release, gain, feet to go, men caught, tries (ordinary tries and all tries apart), beside MLB by year. Then the parts of MLB's gap that are measured (the lead on tries -.23 ft; the pitch 1.4 mph slower = .16 ft; who goes), what `e4h`'s two numbers gave, and **what is left with no cause**. Say whether 683 to 686 reading worse than 675 to 682 is inside the seasons' noise.

## Part 4. Which door (R2, by the letter; you report, the architect rules)
For door A's three conditions, yes or no, each with its number. **The reach check (condition 3):** on the logged tries, by paper only, is there one point (the hand's two numbers; a held ball at MLB's rate by feet; the width of part 2.3 mended by the term you found) at which all 30 rows and the guards of 684a are met at once? Show the rows at that point, or say which can't be met together. If the curve's width has no cause you can show, say so plainly: it then goes outside as a question, and give the facts such a question would need (the two curves, the terms' spreads, what was ruled out).

## Told beforehand (the architect; each with what would overturn it)
1. **With held tries out MLB's curve is steeper, not flatter (so the held ball isn't the cause):** 9 in 10 (my reader shows it).
2. **Ours' width is 1.3 times MLB's or more:** 7 in 10.
3. **A random term after the catch that the recorded feet to go doesn't hold accounts for most of it:** 1 in 2.
4. **Left-handers: 683 to 686 against 675 to 682 is inside noise (under two errors on each by-hand row):** 3 in 5. **Something of MLB's gap is left with no cause, .1 ft or more of feet to go:** 7 in 10.
5. **A point exists on paper that meets all 30 rows and the guards:** 2 in 5.

## Rules
Own branch `claude/r24-07b2u19` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first with your own told lines. Long jobs in the background. Commit and push after each part. Stop at 90,000 tokens by your own estimate; parts 2 and 4 come before part 3 if the room runs short. Report: the measure first; the spread, not only the middle; what cancels; told and got; what was chosen after rows were seen.
