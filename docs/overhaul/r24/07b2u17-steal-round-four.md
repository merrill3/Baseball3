# Step 7b2u17: the steal, round 4, the last (owner's OK, 682b), two arms (a candidate on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 682, 682a, 682b; `tools/lib/audit/r24-07b2u16/HANDOFF.md`, `plan.md`, `patch682.py`, `out/table.txt`; in the patched copy's `js/core/ball.js` the whole of `stealMargin`, `steal`, `stealOdds` and whatever reads `when.hand` (read each whole before you say where a lever acts). Report as `state.md` section **684**. Nothing in `js/` or `tools/tests`. **Judged seeds 683 to 686 are NOT played.** Build seeds 675 to 682 only. **One round, two arms. There is no round after this one.**

## The levers: what moves, what pins it, where it acts (check the third column against the code first; if it is wrong, tell the architect before any season is read)
| Lever | | Pinned by | Acts in |
|---|---|---|---|
| `STEAL.level`, second | **back to `e2`'s .149, held** | | the race itself and what the runner judges |
| `STEAL.level`, third | back to `e2`'s .430, held | | the same |
| `CPU.steal.when.hand`, right | free | tries of 1,000 Savant chances, the five bands' level | how often only |
| `CPU.steal.when.hand`, left | free | tries against left-handers over right-handers, .78 | how often only |
| third's total | a how-often lever if the copy has one; if none, third's tries are read and you say how far short | third's tries by plate appearance | how often only |
| `CPU.steal.habit` | held .734 | (its row: fitted) | how often, by runner |
| `steal.green`, `STEAL.hold.sd`, `STEAL.feet`, `try.sd`, `seen`, `after`, `run`, `adapt`, `adaptAt`, the handed start | held at `e3`'s | | |
| **`e4h` only:** `STEAL.leftCost` | free | feet off the base at release, ordinary tries, left less right, **+.27 (.07)** | what the runner judges |
| **`e4h` only, new:** the lead **on a try** off a left-hander | **a table's number, not a fit: -.23 ft** (MLB's lead on tries, left less right: -.26, -.26, -.16) | | the race and what the runner judges |
- A lever that acts in the race is never moved to mend a count of tries.
- **Arm `e4`:** the table without the two `e4h` rows (`leftCost` 0, no shorter lead). **Arm `e4h`:** all of it.
- 🚩 **The shorter lead on a try copies an outcome** (on all chances MLB's lead is only .07 ft shorter: most of the .23 is who goes). So in `e4h` these rows are **fitted, not judged:** the lead on tries by hand; feet at release by hand; **gain on tries off left-handers** (it is the two together). **The hand is judged by rows nothing is fitted on:** feet to go at the catch, left less right (MLB -.59 (.08)); men caught off left-handers (19.1 (1.1)); caught, left less right (-4.2 (1.0)).

## Play and read
Both arms on 675 to 682, in the background. 682's tables with `e3`, `e3h`, `e4`, `e4h` and MLB: what was measured first (the foot between tries; six ft behind; feet to go at seven points; men caught by feet; tries by speed; the curve; never), the 22 rows each marked fitted or unfitted, by hand, the guards (men caught of 100 first), the levers, and `e4h` less `e4` row by row with its own error. Also, for both arms, the lead on tries and feet at release by hand read the way Savant's season tables read them (all tries).

## Which arm goes on (ruled beforehand; a hand that changes nothing else passes this 9 times in 10)
`e4h`, if **(a)** at least two of the three judging by-hand rows are nearer MLB than in `e4`, and **(b)** no other unfitted row is worse than in `e4` by more than **2.6 times the difference's own error**. Otherwise `e4`.
**Whether the judged play follows (ruled beforehand):** only if the arm that goes on has no unfitted judged row past three errors **and** men caught of 100 within two errors of 21.4. Otherwise the steal is recorded as it stands. You report the rows; the architect rules.

## Told beforehand (the architect; each with what would overturn it)
1. **Men caught 20.3 to 21.2 of 100 in `e4`:** 7 in 10. *Under 20: the level wasn't the cause.*
2. **Caught at 4 ft behind the mean still short, 37 to 40 for 41.9; the foot between tries 3.1 or more:** 3 in 5 each.
3. **Tries by speed within two errors in all five bands; the habit's row .66 to .72:** 7 in 10.
4. **`e4h`: feet to go left less right -.30 to -.50:** 1 in 2. **Caught off left-handers 19.0 to 20.8:** 3 in 5.
5. **`e4h`: gain off left-handers 10.78 to 10.98 (fitted):** 7 in 10.
6. **`e4h` goes on:** 3 in 5. **The round is clean by the rule above:** 3 in 5.

## Rules
Own branch `claude/r24-07b2u17` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Long jobs in the background. `plan.md` first, with the lever table as you checked it against the code and your own told lines. No refit after a row of `e4` or `e4h` is read. Commit and push after the fit, the play and the read. Report: the measure first, rows, levers, what cancels, told and got, what was chosen after rows were seen, checksums (the nine old ones with the levers off; `e2` `d1552027`, `e3` `7041e4ca`, `e3h` `62c4d6dd`; the two new arms').
