# Step 7b2u14: the steal, rounds 2 and 3 (a candidate on a scratch copy; no verdict)
**Read first, and only these:** `state.md` 676 and 676a (the ruling this brief carries out); `tools/lib/audit/r24-07b2u13/HANDOFF.md` and `plan.md`; `tools/lib/audit/r24arch/out/lefty.txt`. Report as `state.md` section **678**. Nothing in `js/` or `tools/tests`. **Judged seeds 683 to 686 are NOT played.** Build seeds 675 to 682 only.

## What this is
Round 1 (676) showed the handed start does its work, and that the fit broke the arm by moving a lever that has a measure of its own. This step plays **at most two rounds** (they are rounds 2 and 3 of the brief 7b2u13's three), from `c4`, with the handed start as built in round 1.

## No paper part
MLB's aims are in `r24-07b2u13/out/mlb676.txt` and `r24arch/out/lefty.txt`. Don't re-derive them. If a number you need isn't there, say so in the report rather than building a new reader.

## The levers (every one that may move, with the measure that pins it)
| Lever | Round 2 | Pinned by |
|---|---|---|
| `STEAL.handed`, `STEAL.handedFeet` | as round 1 (MLB's rate over .602; MLB's feet) | not fitted |
| `STEAL.feet` | **held at .435** | MLB's runners differ by .93 ft at release beyond speed (661a). Read that row; report what it reads. Don't move it |
| `STEAL.try.sd` | free | the ordinary jump at release: sd 2.45 ft, 5th to 95th -3.9 -3.1 -1.7 -.1 +1.6 +3.4 +4.4 (MLB, handed starts left out), and six feet or more behind 2.99 of 100 |
| `STEAL.try.seen` | free | the tenth (10.9) and the gain on tries (10.89) |
| `STEAL.level` | free | **tries of 1,000 Savant chances by the five speed bands, level and shape** (4.24, 8.38, 16.74, 29.70, 48.81) and caught 21.4 |
| `CPU.steal.habit`, `green` | free | the curve of tries by runner (10th to 90th, and never try 13.6 of 100) |
| `STEAL.after`, `STEAL.run`, `adapt`, `adaptAt` | free, as before | as `c4`'s fit (thirds of gain; third base) |
| `hold.sd` | free | pitchers' lasting spread: gain .94 ft, feet at release by tries 1.12 ft |
| the hand's levers already in the patch | free | **feet to go at the catch on ordinary tries by the pitcher's hand: right 56.48, left 55.89 (left less right -.59, error .08)**, and tries against left over right .78 |
- **Not fitted on:** the three "foot" rows, men caught by feet (the six bins), the mean distance at the catch, the lead's `share`, gain on tries by hand, caught by hand. They judge or guard.
- **No new lever.** If the hand's aim can't be reached with the levers in the patch, stop and say which lever is missing and why (my guess, not an input: the runner should know the pitcher's hand before choosing to go, so the hand's cost falls on who tries, not on the try).
- A paper figure to check, not to use: `try.sd` near .11 s.

## The read (both rounds; `read676.sh` as it is, plus two lines)
The 22 judged rows; round 1's new rows (the foot with and without runaways, the six bins, six ft behind, feet to go's 5th to 95th and width, sd at release); tries by speed band on Savant's chances **unscaled**; by kind and hand; guards (caught off left-handers, the tenth, the gain); 614's rows against `who`; runs (read only). **Added:** feet to go at the catch by hand on ordinary tries; the total of tries by plate appearance beside MLB's, with ours split by kind (second with first alone, second with first and third, third), as a read.
- One line on how ours counts a chance against Savant's (a pitch with first occupied and second open), since ours has 138,000 a season for 143,000.

## Round 3
Only if round 2 leaves rows past three errors. Say beforehand in `plan.md` what changes and why; nothing chosen after rows are seen goes unmarked.

## Told beforehand (the architect; each with what would overturn it)
1. **The foot between tries 3.1 to 3.8, and with runaways left out 4.5 to 5.0:** 7 in 10 and 3 in 5. *If the second stays under 4.4, more than the lead's weight flattens it.*
2. **`try.sd` lands .09 to .14, and the ordinary sd at release 2.3 to 2.7 ft:** 3 in 5. *If it lands under .08 again with `feet` held, my paper split of the spread is wrong.*
3. **The mean distance at the catch within two errors (55.46 to 56.42) and `share` under 25:** 7 in 10 each.
4. **The bins at -4, -2 and 0 ft each within two errors:** 3 in 5. *If they stay high with `feet` held, the session's guess (the catcher holding the ball) moves up the queue.*
5. **Caught off left-handers within two errors of 19.1 once the hand is fitted on feet to go:** 1 in 2.
6. **Judged rows past three errors: none; past two: at most three:** 1 in 2.

## Rules
Own branch `claude/r24-07b2u14` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Long jobs in the background. Stop at 150,000 tokens of context, counted generously, **and check before starting each round**: a round is about 15 minutes of play and a long read. Commit and push after each round. Report: what was measured first, then rows, levers, what cancels, told and got, what was chosen after rows were seen, checksums (the nine old ones with the levers off; the new arms').
