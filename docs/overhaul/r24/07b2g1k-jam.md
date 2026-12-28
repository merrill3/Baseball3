# Step 7b2g1k: outside question 12's fact sheet, then the jam in the high inside corner (paper; nothing in `js/`)

**For:** the bat session (`claude/r24-07b2g1b`). **Report:** `state.md` section 578. **Based on:** docs version 529; 576, 576a.

## Job 1 (short): the fact sheet for outside question 12
`tools/lib/audit/r24-07b2g1j/q12-facts.md`, as you wrote `q10-facts.md`: plain text a stranger can read, every number from a file in `out/` (name it), none from memory. The three cells without a cause: right v left slider's 10th (+2.6), left v right curve's 10th (+2.3), right v right curve's middle (-1.4; fails on 2026 too). In it: the problem in three lines; the words; how our bat sets its direction and place (the m8 form) in six lines; for each cell ours and MLB's whole spread (5 10 25 50 75 90 95) with errors by people, both sets of years; the same cells cut by the pitch's speed, height, side, the count, and where met; what the neighbours do (the same pitch to the other hand, the other pitches to the same pair); what was ruled out and how; survivors; what each answer would change; your questions. Push it and message the architect in two lines, then go on to job 2.

## Job 2: the jam in the corner
On high inside sinkers ours square up 58 of 100 fair balls and MLB 37, and ours miss 18.5 of 100 swings against 12.5 (572, 576). The game places the ball along the bat by straight lines (`SWING.along` in `js/core/tune.js`: `at`, `per`, `foot`, `up`, `sd`, and `hand`'s price for a jam; 516). Tell your numbers first in `plan.md`, pushed.
1. Does your bench carry `SWING.along` as the game has it? Say so first; if not, say what it uses.
2. **The place along the bat,** ours against MLB's, read as 516 read it: the whole spread (5 10 25 50 75 90 95) by inside (thirds) by height (thirds) by pitch (sinker, four-seamer, the rest) by pair, both sets of years. Where do the straight lines fail: only in the high inside corner, only on sinkers, or along a whole edge?
3. **The price at a given place:** exit speed lost against inches short of `hand.from`, ours beside MLB's, in that corner and outside it.
4. **Misses in the same cut:** where MLB touches the ball and ours doesn't, what kind of touch is it (a foul, a jammed fair ball)?
5. Which of place, price and miss carries the 58 against 37, in balls of 100. Pairs that cancel named. Survivors named: a place is seen only on a ball that was touched.

## Rules
- No number of m8 or of the game changes; nothing is fitted; no new point is scored; 2026 is read beside and never sets anything. Measured or guess on every claim.
- Nothing in `js/`; checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request.

## Report (section 578)
The measure first; what carries it; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer. Then rest.
