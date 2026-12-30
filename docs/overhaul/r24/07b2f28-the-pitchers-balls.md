# Step 7b2f28: the pitcher's balls: why do balls our pitcher ends with become hits half again as often as MLB's? (paper only; no lever, no arm)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 693 (the fair ruler; its lines on the pitcher) and 693a, 691 and 691a, 688a, 696a; `tools/lib/audit/r24-07b2f26/HANDOFF.md`, `r24-07b2f22/HANDOFF.md` (`fit22.py ... misplay`, written and never run); in the copy's `js/core/ball.js`, whole: how the pitcher gets to a ground ball (his start, his reach, which balls are his against an infielder's), his misplay (`BALL.misplay.P`), what he does with the ball. Report as `state.md` section **697**. Nothing in `js/` or `tools/tests`. Ours is `t6` (`e4225206`) on spent seasons 631 to 634. **Seeds 687 to 690 and 561 to 566 are NOT played. Nothing is fitted.**

## What is known
On the fair ruler (a ball is the man's who ended with it; off a glove to the outfield is through; ours on MLB's mix), of 1,000 low balls: the pitcher has 70.8 for MLB's 66.7; hits on them 13.2 for 8.7; errors .4 for 1.3. Nearest second's spot he gives up 5.7 hits for 2.7, nearest short's 5.6 for 2.9. The catcher has 10.1 for 5.8. On chops at -65 to -51 degrees his share is 79, 47, 25 of 100 at 40, 50, 60 mph for MLB's 55, 56, 51 (691).

## Part 1. Where the 4.5 hits are
By the bat alone (exit speed in bands of 10 mph; launch in four bands; spray in three: toward third, the middle, toward first; ours on MLB's mix): balls he ended with, hits, errors, outs of 1,000 low balls, MLB (by year) and ours, and the surplus with its error. **Which cells hold the 4.5?** Beside it, the same cells' balls that went through to the outfield and that the middle men ended with (so a ball he has that MLB's shortstop had shows as one moving, not as a new hit).

## Part 2. What kind of hit
Ours, in the cells that hold the surplus: of 100 hits on balls he ended with, how many are (a) a misplay scored a hit, (b) a ball off him that nobody could play (a deflection), (c) a clean pickup and a throw that lost, (d) a clean pickup and no throw. MLB's side from what the lists give (a hit he fielded; where it was fielded; a deflection is in the play's coding or it isn't: counts only). **Rule, set now:** a kind is "the surplus's kind" if it holds half the surplus or more.

## Part 3. The one form
`fit22.py`'s misplay form for the pitcher, run on paper on the same balls with `t6`: what one number does to his hits, errors and outs in part 1's cells; **a reading only.** Then say which of these would hold the surplus, with the number: his misplay's level or share scored an error; balls he shouldn't have (they are the shortstop's or second's in MLB); his throw (stop to release); nothing shown.

## Told beforehand (the architect; each with what would overturn it)
1. **Half the surplus or more sits on balls of 70 mph and up through the middle** (comebackers): 1 in 2.
2. **The surplus's kind is (a) or (b), not a lost throw:** 3 in 5.
3. **MLB's pitcher errs three times as often (1.3 for .4) because ours scores his misplays as hits: moving the share alone holds a third of the hits or more:** 2 in 5.

## Rules
Own branch `claude/r24-07b2f28` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first (your own told lines; each reading's rule before you look). No row sorted by what a man did is judged. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000.** Report: the measure first; MLB's years beside every number; the spread; what cancels; told and got; what was chosen after rows were seen.
