# Step 7b2f9: Savant's two records of a ground ball, the outside answer's tests (paper; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2f9` from the work branch. **Report:** `state.md` section 651 (two hashes). **Based on:** docs version 601; 573, 574a, 631, 631a, 633, 633a, 647b; outside question 17 and its answer (`docs/overhaul/r24/gemini/savant-ground-ball-records.md`: the fact sheet, the short form and the architect's test at its end; the answer whole in `gemini/answers/2026-12-29-0600-1.md`).

## Why
The infield's reach is closed with its limit named (574a), and its level rests on which of Savant's two places for a ground ball is true: 631a reads everything where it was tracked, and by that today's legs reach 12 to 13 of 1,000 too many (633a). The outside answer agrees the written place is a person's click, but says three things that could move the level: **the tracked place may carry more error than a 15 ft cell alone; our join drops the densest balls; and the fair comparison is our own seasons put on Savant's grid, cell by cell.** It also names where balls on nobody's list sit, and a likely rule for who is charged with a hit. All of it can be tested on what we hold.

## Read first
`CLAUDE.md`; `state.md` 631, 631a, 633, 633a (and 573 for the grid); the question file whole; `tools/lib/audit/r24-07b2f7/HANDOFF.md` (the rebuild, the join, the traps) and `r24-07b2f8/`. The working arm is `tools/lib/audit/r24-07b2w/arms/hbfw.json` (`gametest 1000 7`: `8044a012`); arms run with `LEVERS=... B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js`.

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
1. **Park by park.** Written less tracked, mean and spread, for each of the 30 home parks, each year: outs by infielder and batter's side; hits through. Beside it, tracked less the bat's prediction by park. Is the spread between parks beyond chance (draw it), and does a park keep its lean the next year? A marker is local; cameras are surveyed.
2. **The three spreads in one cell** (written, tracked, the bat's prediction): inside tight cells (one infielder, one batter's side, a band of speed), outs and hits apart, shallow against deep. Each record's own error with its error; does tracked's fall as the ball is met deeper, as a 15 ft cell would (1.8 degrees at 135 ft)? **Then price the made-up world again with tracked's measured error:** what do 631's "95 and 90 of 100" become?
3. **The map of hc.** Say in one line which formula was used (no .75 factor). Fit a map (shift, two scales, turn) on outfielders' catches only, apply it to the infield, and show what is left by infielder and side. The grid: the architect found cells given at their centres (15k + 8); confirm.
4. **The join.** What it keeps of each cell (infielder, result, speed band); any key in the JSON that raises it; **every row of 631 and 633 that leans on joined pairs, weighed back to all balls: which move.**
5. **Balls nobody's list holds.** Every ball under 10 degrees in the pitch file that is on no infielder's list, by who fielded it, result, bunt, launch band (5 to 10 degrees apart), exact repeats of speed and angle (filled in), direction. Each year. How many of 1,000 low balls, and what our game does with the like.
6. **Who is charged with a hit.** On hits between two infielders, by feet from each: MLB's charge against (a) nearest by angle, (b) nearest by feet, (c) the better chance by our own fielders' clock, throw included; with and without a man on first. Which rule gives MLB's 42 of 100 toward first from the second baseman?
7. **Our seasons on Savant's grid.** Seeds 631 to 634 (spent, counted): our starts and meeting points put in 15 ft cells by the rule of part 3, charged by the rule part 6 picks, then cell by cell beside MLB: outs of 100 by feet to go and time, by direction (toward the line, the hole, in, back), by infielder and speed band, with errors. **Today's legs' level by this reading, with its error, beside 633a's 12 to 13.** Every pair that cancels (633's survivors' fault is the pattern: who leaves our count and stays in the truth's).
8. **The verdict:** how sure "everything tracked" is now; the level and its error; what would have to be true for the reach to be reopened. **No candidate. A new try at the infield's reach in `js/` is the owner's to allow.**

## What could cancel
Tracked's own error against the join's lean toward hard balls; a hit charged to the wrong infielder against a ball on nobody's list; rounding that blurs outs away from a fielder against rounding that blurs hits toward one; starts taken at release against starts our game takes at contact.

## Rules
Paper only; no candidate; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; no MLB play text with names in any committed file; downloaded data stays outside the repository; run Python on it with `-I`; fetch only what is openly published and don't work round a refusal. Spread and percentiles with every measure; each year alone; an error over three seasons beside the error over the balls, the larger used. Never play 585 to 590, 627 to 630, 651 to 666. Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context reaches 250,000 tokens, stop after the part you are in, write `tools/lib/audit/r24-07b2f9/HANDOFF.md`, and say so.

## Report (section 651)
The answer first: which record is true and how sure, and what today's legs' level is with its error. Then told and got; the tables; the verdict; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
