# Step 7b2f12: a low ball ends three ways (a paper)
*The architect's brief, Dec 29, 2026. Opus, medium. Report as `state.md` section 666. No candidate, no new seeds (seasons 631 to 634 replayed on a scratch copy), nothing in `js/` or `tools/tests`. Four parts; commit and push after each. Write `plan.md` in your folder (what each script will count, and your own told lines) before any row is seen.*

## Why
665 and 665a: balls through alone was the wrong ruler. Ours has MLB's infield hits (60.8 for 61.3 of 1,000 low balls) by a wrong road: about 21 too many outs 10 ft and more from the man, 21 infield hits by the back door (`firstToBall` past 125 ft: a ball no man could cut off, run down deep, always a hit), and too few ordinary infield hits because our men run in at everything (664). MLB's infield hits come at every exit speed (5 to 6 of 100 low balls even at 95 mph and up; `r24arch/out/three665.txt`), so shutting the door isn't MLB either. **Before any plan: the three ways, by feet from the man and exit speed, both sides.**

## Read only this
`CLAUDE.md`; this brief; `state.md` sections 664, 664a, 665, 665a only (grep for them); `tools/lib/audit/r24-07b2f11/HANDOFF.md`, `plan.md`, `by11.py`, `place11b.py`, `lib664.py` and the hand-offs it names for the rebuild; in `js/core/ball.js` only `firstStop`, `firstToBall` and the function that decides the play at first (**read each whole before saying what it does**). Savant one request at a time, a plain generic User-Agent, a refusal left alone; **run the 100-minute download with the harness's background option so you are woken**. Downloaded data stays outside the repository. **Counts only: no player's name, no play's words, in any output or committed file** (a reader may sort plays by words in the play's text, and prints only counts).

## Part 1. Which scatter is MLB's near the man
The lists give each man's start on each play. For each position, batter side and bases (nobody on; a man on first): the spread of his start around his usual spot, across and in depth, **10th, 50th, 90th and the standard deviation**, by year. Beside it what `meas` (654) and `like` (621) assume. Which is nearer, by position? If neither, say what MLB's is. **Every later table is read on the nearer one, the other shown beside it.**

## Part 2. The three ways
Low balls (launch under 10 degrees, no bunts, Denver out, 2024 to 2026), by who ended with the ball: **an out in the infield (or an error), an infield hit, through**, of 100, by feet from the nearest man's usual spot (0 to 3, 3 to 6, 6 to 10, 10 to 15, 15 to 20, 20 up) inside each exit-speed band (under 75, 75 to 85, 85 to 95, 95 to 105, 105 up). MLB; ours on MLB's mix (`hbfw2`, seasons 631 to 634); **ours with the door's balls shown apart.** Errors by games. Then each of the three in all, of 1,000 low balls, by feet and by speed: where ours has too many outs, where too few ordinary hits, where the door's hits fall. By year. By position of the nearest man.

## Part 3. MLB's hard infield hits, by counts
Infield hits at 85 mph and more: how many are far from the man (15 ft and more), how many are written as deflected or knocked down, how many had a throw that was late or none (sorted by the words of the play; **counts only**), how many were fielded by the pitcher. The same for ours, as far as our log says. For the far ones: where MLB's man picked the ball up (on outs the list's place; on hits say plainly that the place is doubtful, 651) against where ours does through the door (126, 143, 157 ft).

## Part 4. On paper: one set of legs, no door
On the recorded balls, with 665's mended paper (its check first: through within 5 of 1,000 of the seasons', the same man 95 of 100): one set of legs for every ball (try today's quicker own legs, `BALL.after`'s, and `P0`'s; no second chance past 125 ft), **the play at first deciding out or hit**, at our meeting place and at MLB's (664's middles). For each: the three-way table of part 2, beside MLB's. Which pairing comes nearest on all three at once, and what is left where. **Nothing here is fitted for use: it sizes the parts for a plan.** A group sorted by an outcome is not then read on that outcome.

## Told by the architect (each with what would overturn it)
1. By who ended with it, MLB's infield hits at 95 mph and more are 3.5 to 6 of 100 low balls in the band: 9 in 10.
2. Among balls an infielder ended with, MLB's share of hits climbs steadily with feet from the man (under 6 of 100 within 6 ft, 25 or more past 20 ft), where ours jumps (the door's balls all hits, the rest nearly all outs): 7 in 10. *If MLB's also jumps, a second kind of play is real and the door is a fair picture of it.*
3. Our outs in the infield are 15 to 25 of 1,000 too many, nine tenths of it 10 ft and more from the man: 7 in 10.
4. Ours has too few infield hits under 85 mph without the door (by 10 of 1,000 or more) and about MLB's at 95 and up with it: 1 in 2.
5. No pairing in part 4 comes within 5 of 1,000 on all three ways in every band of feet: 3 in 5. *If one does, the plan is that pairing.*
6. MLB's starts spread nearer `meas` than `like`: 1 in 2 (I don't know).

## Report (section 666)
Lead with part 2's table in all (the three ways, MLB and ours, by feet), then part 1's answer in a line, then parts 3 and 4. Every row with its error; spreads with 10th, 50th, 90th. What cancels. Told and got. What was chosen after rows were seen. What isn't measured. Your context at the end (**stop and hand off at 150,000 by your own estimate, which has run low for two sessions before you: count generously; parts 1 and 2 first**). Branch `claude/r24-07b2f12` from `claude/optimistic-rubin-5osy34`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
