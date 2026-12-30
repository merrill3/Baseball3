# Step 7b2u20: the steal: R2's reach check, finished (paper only, on logged tries; no arm played, no fresh seed)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 687 and 687a, 684a (the rule) and 684b; `tools/lib/audit/r24-07b2u19/` (`HANDOFF.md` if there is one, the reach scripts, `out/`); `tools/lib/audit/r24-07b2u17/HANDOFF.md`. Report as `state.md` section **689**. Nothing in `js/` or `tools/tests`. **The tries are `e4`'s twelve played seasons (675 to 686), as logged.** `e4h`'s played seasons are used only to check the emulator (step 1). No season is played with new levers; no unplayed seed.

## The point, written before anything is read. Nothing else moves; no shift is added afterwards
| Lever | At the point | Pinned by | Acts in |
|---|---|---|---|
| `STEAL.after`, second (the coin) | fitted | **the caught curve's width, MLB 3.03 ft (.12)** | the race |
| `STEAL.level`, second | fitted | men caught of 100, 21.4 | the race and what the runner judges |
| `STEAL.leftLead` | **.23 ft, a table's number** | | the race and what the runner judges |
| `STEAL.leftCost` | fitted | feet off the base at release, ordinary tries, left less right, +.26 (.07) | what the runner judges |
| `CPU.steal.when.hand`, right; left | fitted | the five speed bands' level; left over right .78 | how often |
| third's factor | fitted | third's tries | how often |
| `CPU.steal.habit` | fitted only if its row is past one error at the point | its row, .67 | how often, by runner |
| everything else (`green`, `hold.sd`, `feet`, `try.sd`, `seen`, `run`, `adapt`, `adaptAt`, the handed start) | `e4`'s | | |
| the held ball | **MLB's own rate by feet (687: 37, 24, 16, 12, 11, 10, 9 of 100), laid on; read with and without** | | after the catch |

## Do
1. **Check the emulator first.** Laid on `e4`'s tries with `e4h`'s levers, does it give `e4h`'s played by-hand rows (lead, release, gain, feet to go, caught; 684) and its 30 rows? Give each miss in errors. *684: the paper said +.27 at release and play gave +.21.* If a by-hand row is off by more than two errors, say so and carry that row's error into everything below.
2. **Fit the point** in the table's order (the race first, then who goes, since runners know the coin; repeat until nothing moves).
3. **Read at the point, errors as for four seasons, outcomes redrawn at least 40 times:** all 30 judged rows; the guards that can be read on paper (men caught; habit; left over right; the five bands); the by-hand rows; never tries. With the held ball and without. For the twelve seasons together, and for 675 to 678, 679 to 682 and 683 to 686 apart.
4. **How often the rule is met** across the redraws, for each foursome. *That is the nearest thing to a chance of passing that paper can give: say what it leaves out (614's rows; anything the emulator can't see).*

## Condition 3 is met only if all of these hold (the architect's rule, set now)
(a) over the twelve seasons, no judged row past three errors and at most three past two; (b) the readable guards hold; (c) read apart, at least two of the three foursomes meet (a); (d) across the redraws the rule is met at least **7 times in 10** on each foursome's tries; (e) gain off left-handers within two errors over the twelve seasons. You report each as yes or no with its number; the architect rules the door.

## Told beforehand (the architect; each with what would overturn it)
1. **The coin lands .18 to .20:** 4 in 5. **The level rises above .149:** 7 in 10.
2. **The emulator gives `e4h`'s by-hand rows within two errors each:** 1 in 2.
3. **(a) is met over the twelve seasons:** 3 in 5. **(c):** 1 in 2. **(d):** 2 in 5.
4. **(e), gain off left-handers within two errors:** 1 in 2.
5. **All five, so door A opens:** 1 in 3.

## Rules
Own branch `claude/r24-07b2u20` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. `plan.md` first (your own told lines; the fit's order). Nothing is chosen after rows are seen: if something has to be, stop and say what and why in the report, and give the reading without it too. Long jobs in the background. Commit and push after each step. **Stop at 70,000 tokens by your own estimate** (the last session ran to 125,000 against a line of 90,000). Report: the measure first; yes or no for (a) to (e) with numbers; what cancels at the point; told and got.
