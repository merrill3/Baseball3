# Step 7b2u7: the steal's race, refitted by 668a's rulings (scratch copy; no verdict)
*The architect's brief, Dec 30, 2026. Opus, medium. Report as `state.md` section 669. **Scratch copies only: nothing in `js/` or `tools/tests`. Build seeds 675 to 678 only; seeds 679 to 682 are NOT played.** Four parts; commit and push after each. Write `plan.md` (what changes, what is fitted on which row, your own told lines) before any season is played.*

## Read only this
`CLAUDE.md`; this brief; `state.md` sections 668 and 668a only (grep); `tools/lib/audit/r24-07b2u6/HANDOFF.md` and `plan.md`, with `patch668.py`, `fit668.py`, `what668.py`, `read668.py`, `round.sh`; in the scratch copy's `js/core/ball.js` only `stealMargin`, `steal`, `stealOdds` (**whole, before saying what they do**). Savant as the hand-off fetches it, one request at a time, a plain generic User-Agent. Tables with names stay outside the repository; **counts only in anything committed or printed.**

## Part 1. Two small levers more (`patch669.py`, on top of 668's)
1. `STEAL.path`: the feet between the bags, 87.75 by the rule book (off: 90). The steal's runner runs `path - lead`; the reader gives our distance at the catch from the bag, as MLB's.
2. `STEAL.adaptAt`: the share of the battery's answer to a fast runner (`STEAL.adapt`) that falls before release (a quicker delivery) against after it (off: as today).
All levers off must still play `7aa3cff8`, `39096a04`, `dab3db07`, `2dae6f0f`; with 668's levers alone, `a1` still plays `7387b0ea`.

## Part 2. Refit on the build seeds, on these rows and no others (at most six rounds; `what668.py` first, play second)
| Lever | Fitted on (MLB) |
|---|---|
| `STEAL.after` (second) | **the catcher's tenth, distance at the catch and runners' speed held: 10.7 (1.2)** |
| `STEAL.level` (second) | caught of 100 tries of second, 21.7 |
| `STEAL.try.seen` | runners' distance at the catch against the catcher's time: +.52 ft a tenth (.14) |
| `STEAL.adaptAt` | slow runners' gain on tries less fast ones', 1.6 ft |
| `STEAL.run`, `STEAL.try.sd` | as 668: the tries' gain 10.90 ft; 3.77 ft from try to try |
| tables and `green` | tries of second of 100 chances 8.14; by score, inning and outs as 659 |
| third's level, spread, rate | caught 19.1, by played rounds; its catcher's tenth 5.0 (1.4); tries 1.74 |

## Part 3. Read on the build seeds: the rows NOT fitted
Each with its error, MLB beside it, and `who` and `a1` beside ours: caught by fifths of catchers; a foot farther from second at the catch (3.2 (.8)); our distance at the catch, from the bag (56.1; by catcher 55.0 56.1 57.3); caught by thirds of gain and by thirds of speed; runners' spread in men caught (5.6 (.9)); runners' tries 10th, 50th, 90th; the habit (.67) and what lead and gain explain (17 of 100); 614's 37 rows with `r24-07b2u2/sd614.json`; runs a game against `who`. **Read, not judged (668a): the foot on the same tries (-3.4 to -3.6), the same season's foot with speed held (-2.83 (.60)), first and third (8.4), third with two out (12.3).** Say which judged rows are past two errors and past three, and how the fitted levers came out (the level above all: how many seconds, which way).

## Part 4. What the level stands for (worked out, no play)
With the fitted arm: split `STEAL.level` into what the path took (2.25 ft), our catchers' .10 s, the tag's .12 s, and the rest. Beside it MLB's own budget from its tables: the runner's time from the catch to the bag on 561's curve from 56.1 ft at his speed there, against the catcher's 1.96 s, with 78 of 100 safe at the fitted spread: how many seconds MLB's runner is given after the throw arrives. **Is our rest about MLB's? Nothing is changed by it.**

## Told by the architect (each with what would overturn it)
1. Fitted to the tenth, the spread after the catch comes out .20 to .27 s and a foot farther at the catch reads 2.5 to 4.5: 7 in 10.
2. `seen` comes out .5 to .9: 3 in 5. *If no value reaches +.52, the runner's knowing isn't what moves that row.*
3. With the path at 87.75, our distance at the catch is within 1 ft of 56.1 and the level falls below +.30 s: 3 in 5.
4. The fast third's outs (22.3 for 18.9) come within two errors once `adaptAt` is fitted: 1 in 2.
5. Runners' spread in men caught (5.6 (.9); `a1` 2.4) rises to 3.5 or more: 3 in 5.

## Report (section 669)
Lead with part 3's judged rows (ours, MLB, errors), then the read-only rows, then the fitted levers, then part 4. Spreads with 10th, 50th, 90th. What cancels. Told and got. What was chosen after rows were seen. Checksums and the patched files' hashes. Your context at the end (**count generously; at 150,000 close the part you are on and write HANDOFF.md**). Branch `claude/r24-07b2u7` from `claude/optimistic-rubin-5osy34`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
