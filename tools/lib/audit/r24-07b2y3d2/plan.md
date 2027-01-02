# Step 7b2y3d2 (report 747): where men end after an error, the rows' form mended. The plan, pushed before any new word is counted and before `js/` is touched (Jan 2, 2027)
Known beforehand: what the brief, 744, 744a and the named files of `r24-q744/` print. Before `js/`: off `7aa3cff8`, `joined3` `98465d0a` (seed 8 `2a331326`), `joined3n` `f953c0ae`, "all checks passed" each.

## THE TEST (the brief's part 1)
The new rows, played on MLB's own base states and outs with no draws (exact sums, as `r24-q744/inputs/check1.py`), 2024 to 2026, the kinds fumble, wild, catch, dropOut, dropIn as 744 counts them.
- **States:** kind x who is on (8) x two out or not, and kind x who is on with the outs together; every one with 30 plays. And each kind whole.
- **Cells:** the batter's share at first, second, third, home; each runner's share at each base that runner can end on.
- **Pass:** row less MLB within ONE error of the count, root of p(1-p)/n, p being MLB's share; where MLB's count is none or all, p is (count + 1)/(n + 2) for the error only. In a kind's whole the same, n being the plays that have that runner on.
- Printed beside 744's rows for every state. A cell that misses is printed with its size; nothing is changed to make it pass.
- **What the test can't show:** a state that uses its own table passes by construction. So also, a read and not a pass rule: the tables are built from two years and read on the third, each year in turn, the log score a play against one plain alternative (the chain of step 3 below for every state).

## The form
**A joint table by base state.** `ERR.bases[kind][two out ? 1 : 0][who is on, 0 to 7]` = a list of whole endings, each `[share, batter, from first, from second, from third]` (null nobody on that base, 4 home). One draw picks where everybody ends. The endings are plays that happened or can happen, so a push is inside the word, a forced runner can't hold and nobody passes: no pushing in `js/`. 744's form of a row isn't read any more (`y6` stops working).

## How thin states pool, in this order
1. The state has 30 plays or more: its own endings as counted.
2. Fewer: the same kind and the same men on, both out states together, if those have 30.
3. Fewer still: a chain, batter first and then each runner from behind, written out as a table of endings with their products:
   - the batter: the same kind, by first taken or empty (30), else the kind whole (30), else all kinds;
   - a runner, GIVEN who is the nearest player behind (the batter or the runner from which base) and where that player ended: the same kind (30); else the same kind given only where that player ended (30); else all five kinds given who and where (30); else all five given only where; if that is still under 30 it is used as counted and said so, with its weight in the arm.
   - a word is counted only on plays where the runner ahead could do what this runner must do: a runner whose player behind ended on base b ends past b (the count holds this by itself), and where "given only where" mixes forced with free runners, the forced are kept apart (forced: every base behind the runner is taken); a forced runner's words never come from free ones, nor the other way.
4. Nothing is smoothed, scaled or fitted. Plays whose ends break the order (two on one base, a runner passed) are left out and counted in the print.
30 is the brief's own line. Shares are written to five places.

## `ERR.steal`
- A made steal counts by the base stolen by the lead runner; for second, apart by third taken or empty. `p` = { second with third empty, second with third taken, third }; steals of third keep their own word if they have 30 errors, else second's whole.
- **Pickoff breaks out**, of the errors and of the steals, since our early breaks get no chance: Retrosheet's pitch string. A steal is a pickoff break when the last mark before the play, after taking out the marks that aren't pitches or throws (`.`, `>`, `*`, `+` and a catcher's `+1`-style pair), is a throw to a base by the pitcher (1, 2, 3). A steal charged to the first baseman is printed beside it as a check on this. If the strings are missing for more than 2 in 100 steals I say so and use the charged first baseman alone.
- `who` by the base stolen. Steals of home and their errors stay out (14 errors in 744), said so. Errors on which nobody moved up stay out, as in 744.

## Tests (six at most, in `afteranerror.test.js`), the small mends, arms `y7`, `y7n`, `y7f`: as the brief.

## The guard
In the recorder copy only: each error draw's chance summed by kind (nothing drawn). Arms must agree in expected within 3 a season.

## Told beforehand, mine
1. Every state with 30 plays passes (by construction), and every kind's whole too: 7 in 10; the likeliest miss is a whole in a small kind (catch or infield drop).
2. Two years' tables read on the third score worse a play than the chain in the small kinds and better in none by much: 1 in 2.
3. The man on second home with men on first and second, ours: 38 to 46 of 100: 7 in 10.
4. Pickoff breaks are 2 to 8 of 100 made steals of second and most errors charged to the pitcher or the first baseman: 3 in 5.
5. The error's cost over the out on `y7` is below `y6`'s .811: 3 in 5.
6. Runs a team-game, `y7` less `joined3`: within .03 either way: 9 in 10.
7. The 75: no more rows past two errors than the null pair has, plus two: 7 in 10.
