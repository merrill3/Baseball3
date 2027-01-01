# 7b2f53 (721): plan, written and pushed before any MLB row of this step or any row of ours was read
**Seen before this was written:** the brief; 713, 713a, 715, 715a, 715b; the short form of answer 31; 715's and 713's scripts; `caughtBall`, `cover`, `toBase` and `backTime` in the copy, whole; the two checksums (`7aa3cff8`, `d367397a`, with the arm's 80 levers loaded).

## What the code does (read whole)
- **`caughtBall`:** the runners are taken from third down to first. Each one who races is played on in turn, so more than one can be doubled off in one play (the next throw starts from the bag and time of the last out). A runner not going turns back at `BALL.freeze` seconds after contact (a spread of its own), at the catch at the latest, and only on a liner an infielder has. The ball is at his bag at the sooner of a throw (catch + release + flight, or the covering man if he is later) and the fielder's own foot (catch + .1 + his run). He is out by a soft chance around ball + `BALL.tag` (.12 s) less his arrival. No choice whether to throw.
- **`cover`:** the covering man starts half a reaction after contact, whatever the bases and whatever the ball does; the soonest of SS, 2B at second, 3B, SS at third, 1B, 2B, P at first, not the man who caught it.
- **`backTime`:** his walk is stopped first (`drift`: time and extra feet), then he runs back.

## 🚩 The brief's table against the code
**`read` and `late` can't be told apart by any row.** Out if `read + lean + way back > catch + release + flight + late + tag`. Both are plain shifts of one margin for every runner, base, launch and time in the air, so only `late - read` is fixed. The fall across seconds in the air has a slope of one second for one second whatever `read` is: it tests the form, not the number. The architect was told before any row was read. Unless the answer says otherwise I fit **three** numbers: `gap = late - read`, `lean`, `wait`; the fall is then an unfitted test, and I print the `late` that goes with each `read`.

| Number | The one contrast that pins it | Where it acts in the code |
|---|---|---|
| `read` | **none** (the brief: the fall across seconds in the air, runners not forced) | `tOff` in `caughtBall`, in place of `freeze` |
| `late` | with `read` only as `late - read`: the level, all runners under 25 degrees, pooled | added to `tBall`, own foot and throw alike |
| `lean` | forced less not forced, man on second, under 10 degrees, middle men's catches | `tOff` of a forced runner under 10 degrees; he alone keeps `drift`'s brake |
| `wait` | corner men's less middle men's catches, man on second, first empty | `cover`'s time: catch + `wait` + his run, in place of half a reaction after contact; only at second and third with first empty |

## Chance, count, error (as 715)
One runner on one base; a ball caught in the air by the pitcher or an infielder, launch under 25, under two outs; no bunts; high parks and Coors out. Doubled off: out at the base held, on a play that made two (MLB), by the play's own result (ours). Ours going with the pitch are out of the count; MLB's can't be taken out without the hand-entered mark, so they stay in, and I say so. Error: the larger of the binomial and the years' spread over root n. A gap's error: the two squared, summed, rooted. Under 30 chances: printed, not ruled on. Balls in play a game printed beside MLB's before any row.

## Part 1's rules
- **a.** Launch: under 5, 5 to 10, 10 to 17, 17 to 25. Corner: first and third baseman; middle: second baseman and shortstop. **The force** if the gap for all four infielders under 10 is past two errors and past the gap at 17 to 25 by two errors of the difference. **The cover** if corner catches at 10 to 25 (the brief says 12; my bands have 10) keep a gap past two errors, no smaller than half their gap under 10. Both, one or neither may hold.
- **b.** From the play's words, counts of patterns only: "doubled off" is by his own foot if the catcher of the ball is the only fielder named, by a throw if another man is named after him; the last named takes the throw. What no pattern reads is counted and printed. First an agreement check: the pattern's first fielder against the one the row names.
- **c.** Third: third only; first and third; second and third; full. Full: runners doubled off at any base of 100 catches, by base, none and one out. First: second empty, taken. **One runner a play** is supported if with the bases full the outs at any base are nearer the one-man rate than the sum of the three bases' lone rates.
- **d.** Each man's share of the catches, man on second, first taken and empty.
- **e.** Sprint speed that year (Savant's page): under 26.5, 26.5 to 28, 28 up ft/s; slow less fast, and a straight line's slope for one ft/s with its error. **No slope** if inside two errors; I also print the slope paper B's race would have, so "no slope" can be told from "too few".
- **f.** None against one out, each base.
- **g.** Savant's own pages only.

## Part 2's rule
Paper B must first give 713's by-base rows back (19.0, 7.3; 65.5, 47.2; 7.6, 4.5) with `t14`'s seasons or, on `t16f`'s, within the seasons' spread; 715's rows (55.7, 57.3; 5.1, 6.3) the same way.
Set, not fitted: the way back from the splits; no brake for a man who doesn't lean; `BALL.tag` kept at .12 as the code has it (any change of it is inside `late`); never back before .15 s after contact; the soft chance as the code has it; **one runner a play: of the runners on and not going, the one with the widest margin (arrival less ball) is raced, the others are safe.**
**Fit:** three pins (level; lean's contrast; wait's contrast), three numbers, least squares of gap over error, where the error is MLB's and ours' binomial together; a grid (`gap` -1.2 to 1.2, `lean` -.4 to 1.2, `wait` -.3 to 3) then a finer one. Errors and trades: from the slopes of the pins at the fit (the matrix of slopes, turned over), and by 300 redraws of MLB's pins. **Not to be trusted:** the brief's ranges (`lean` 0 to .6, `wait` 0 to 1.5, error over .15 s); `gap` outside what the ranges of `read` and `late` allow (-1.1 to +.6); a number at the end of its grid; a pin not met within one error.

## Part 3's rule
The brief's rows, paper for MLB, within two errors (both sides' errors together). How often a right model has all within two: the paper taken as true, MLB's count redrawn in every row 2,000 times (rows share runners, so the draw is by runner, each in all its rows at once), error as above.

## Told beforehand (mine)
1. The gap by launch is largest under 10 and at least halves by 17 to 25: 1 in 2. 2. Corner men's catches keep a gap past two errors at 10 to 25: 2 in 5. 3. Outs at any base with the bases full are under the sum of the lone rates by over two errors: 4 in 5. 4. With the bases full the man on first is the one doubled off most: 7 in 10. 5. Corner catches, first empty: inside two errors of no slope: 7 in 10, mostly because they are few. 6. By a throw more than by his own foot, man on second, whoever caught it: 7 in 10. 7. `wait` comes out over 1.5 or at its grid's end (a late cover alone can't make corner catches so low): 1 in 2. 8. `lean` inside 0 to .6: 3 in 5. 9. Paper: third not forced stays under MLB by over two errors: 3 in 5.

## Amended by the architect before any row was read (Jan 1, 2027)
1. **Three numbers are fitted:** `gap = late - read`, `lean`, `wait`. The fall across the seconds in the air is an unfitted test of the form (start from contact). The `late` that goes with each `read` from .2 to .9 is printed.
2. **A second look, labelled so, after the main fit:** the defense's extra goes on THROWS only (`rel`), nothing on a catch the fielder carries to the bag himself. The runner's side (`own`: his `read` less his reach on a dive, which still can't be told apart) is pinned by outs **by the fielder's own foot** of 100 catches: the first baseman's catches with a man on first and a middle man's with a man on second, pooled. Four pins, four numbers. Not trusted if an error is over .15 s or those rows are under 150 catches. In the paper an out is by own foot when his own foot is sooner than the throw with `rel`.
3. The cover is as the code has it unless first is empty.
