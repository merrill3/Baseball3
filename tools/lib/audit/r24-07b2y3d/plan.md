# Step 7b2y3d (report 744): where men end after an error that lost an out; the steal throw that gets away. The plan, pushed before MLB's shares are read and before `js/` is touched (Jan 2, 2027)
Known beforehand: only what the brief, 729, 740 and 741a print. Before `js/`: off `7aa3cff8`, `joined3` `98465d0a` (seed 8 `2a331326`), `joined3n` `f953c0ae`, all checks passed.

## The code against the brief (read before this plan)
- On `joined3` the **fumble** doesn't go through `errorPlay`: it is the ground ball's misplay (`BALL.misplay`), scored an error at the end of the ground ball, each runner where the plan sent them, the batter on first. The lever is put there too.
- The **drop** has its own function, `droppedBall` (batter to second 35 of 100 in the outfield; men on second and third two bases). The lever is put there.
- The **failed feed to second** already has MLB's share of "goes far" (.28; the pitcher .50) and "the batter too" (.323; .19), state.md 692's words in `BALL.two.err`. MLB's count can tell it apart (the out lost was at second, under two out, a force, a ground ball first fielded by the pitcher or an infielder), so it gets a row of its own in `ERR.bases`.
- `knocked` uses `errorPlay` for a single, not an error: not touched.

## MLB's side
729's rows (`lib729.mlb()`, 2024 to 2026, bunts out): errors that lost an out with nobody out on the play. Kinds: `fumble`, `wild`, `catch`, `feed` (taken out of the three before it), `dropOut`, `dropIn` (the charged fielder's place).
- **Batter:** share ending at first, second, third, home.
- **Runner from first / second / third:** share taking 0, 1, 2, 3 bases, apart for "the batter stayed at first" and "the batter went past first", as 730 does. The second is used only with 30 runners behind it, else the two are one.
- The manner is `afterError`'s: the batter is drawn, then each runner from behind; nobody passes, a player behind pushes the one ahead, a forced runner moves.

## THE TEST that decides whether a kind is split
- Splits looked at, and no others: **for the batter** (share on second or better): nobody on against somebody on; under two out against two out. **For a runner, the batter at first:** from first (share taking two or more), under two out against two out; from second (share taking one or more; and, apart, two) and from third (share scoring), under two out against two out, and forced against not forced (that is "who is on").
- **A split stands only if both cells have 30 errors or more AND the two shares differ by more than two errors**, one error being the root of the two cells' squared, each the larger of its count's and its years' (spread of three years over root three). Otherwise the kind has one row.
- If both splits stand for one cell, they are crossed only if all four cells have 30; otherwise the one with more errors between its cells is kept.
- Every test made is printed, with how many were made: about 1 in 20 passes by luck.
- No number is smoothed, scaled or fitted. A share of a thin row is given as counted, with its count.

## The steal's throw (`ERR.steal`)
- Chance: MLB's errors on steals made over steals made, by the base stolen only if the same test lets it (30 errors in each, past two errors); drawn on a made steal that has a throw in our game (today's `stealThrow` line: not on the early break). MLB's per THROW isn't known unless a public page counts it: the count is not scaled for it.
- Bases: the runner thrown at, extra bases 0, 1, 2; a man already on third scores or not, apart for "the runner stayed" and "the runner went" with 30 in each. At least one moves, as in MLB (else no error is charged).
- By who: the charged fielder's shares as counted.

## Reading (631 to 634, spent): inputs by kind; then what an error costs, runs on the play, steal errors, the 75 and the 30 with the null pair, runs, hits, earned share.

## Told beforehand, mine
1. The batter's split by outs stands for no kind: 3 in 5.
2. A man on second unforced moves more often with two out after a fumble, past two errors: 7 in 10.
3. A wild throw's batter takes second more often with nobody on, past two errors: 1 in 2.
4. An error's cost on `y6` is within two errors of MLB's .833: 7 in 10.
5. Our steal-throw errors a season come in under MLB's 159 on made steals, because some of our steals have no throw: 3 in 5.
6. Inputs read back within two errors in at least nine of ten cells: 7 in 10; the ones that miss are men pushed from behind.

## Changed on the architect's answer, before any of our seasons was read (after MLB's shares were)
- No row for the failed feed: `BALL.two.err` keeps its own two words. MLB's feed row is counted and printed beside ours, a read only.
- Every kind's row may be left out, and then that kind plays as `joined3`. One more arm, `y6f` (`y6` without the fumble's row), to read the fumble's effect on the 75 apart.
- Seasons begun with the first `y6` were stopped and deleted unread.
