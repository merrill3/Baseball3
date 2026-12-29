# Step 7b2f11: where an infielder meets the ball, and what gets by at the man (a paper)
*The architect's brief, Dec 29, 2026. Opus, medium. Report as `state.md` section 664. No candidate, no new seeds beyond replaying seasons 654 already used, nothing in `js/` or `tools/tests`. Four parts; commit and push after each. It opens the ground ball's one plan (`state.md` 661b).*

## Why
Three forms of the infield's reach failed the same way (574a, 633, 654a): too sure near the man, too short far from him. All three changed the legs and kept one rule: **our man runs to the earliest place he can cut the ball off.** Outside answer 25 and my test of it (661b; `docs/overhaul/r24/gemini/infield-range-falloff.md`, read its last two sections) point at two things that are not legs:
- **Where he meets the ball.** MLB's men seem to come in for slow balls and hold their depth for hard ones; ours field 11 ft nearer home (shortstop 132 ft for 143; 654). My count used where the ball ended, which reads depth about 13 of 100 short, so it shows the pattern and not the feet.
- **What gets by at the man.** Within 3 ft of his spot, balls through rise from 3.5 of 100 (launch under -5 degrees) to 49 (8 to 10 degrees), and under 3 degrees from .3 (under 75 mph) to 23 (105 up). Again mine, on the blurred ruler.
**Neither is an input until measured on the tracked places. This paper measures them, MLB and ours alike.**

## Read only this
`CLAUDE.md`; this brief; the last two sections of `docs/overhaul/r24/gemini/infield-range-falloff.md`; `tools/lib/audit/r24-07b2f10/HANDOFF.md` and the two hand-offs it names (the rebuild of MLB's tracked places and of the seasons, about 25 minutes), with `glove10.py` and `../r24-07b2f9b/dir7.py` (654's ruler: feet from the nearest man's usual spot to the ball's line, scatter alike on both sides, "through" as who ended with the ball); in `js/core/ball.js` only the function that sends an infielder to a ground ball and picks where he meets it (find it by its name from the hand-offs; **read the whole function before saying what it does**). Don't read `state.md` or other papers whole. Savant's pages as the hand-offs fetch them: one request at a time, a plain generic User-Agent, a refusal left alone. Downloaded data stays outside the repository. **Counts only in any output or committed file: no player's name, no play's words.**

## Part 1. MLB: where the ball is met (tracked places only)
For balls an infielder fielded (launch under 10 degrees, bunts and the one high park out, 2024 to 2026): feet from home where he met it, less his own start depth on that play where the list gives it (else his usual depth for that batter side and bases), **10th, 50th, 90th**, by position (first, second, short, third), by exit speed (under 75, 75 to 85, 85 to 95, 95 up) and by feet to the side he went (0 to 5, 5 to 10, 10 to 15, 15 to 20, 20 up). Nobody on, then a man on first, then the infield in. By the batter's speed in thirds for the slow balls. Outs and infield hits apart (**a group sorted by an outcome is not then read on that outcome**: give both and the whole). By year.

## Part 2. Ours, the same table, and our rule in words
The same rows on the arm `hbfw2` with MLB's scatter (654's `like`), seasons 654 used. Then, from the code: what our man's rule for the meeting place is, in three or four plain lines, and **how many seconds he gives up or gains by it** against holding his depth, by exit speed. Where ours and MLB's part: which speeds, which positions, how many feet.

## Part 3. What gets by at the man, on 654's ruler
Balls through (an outfielder ended with it), of 100, MLB and ours on MLB's mix, by feet from the man (0 to 3, 3 to 6, 6 to 10, 10 to 15, 15 up) **inside each launch band** (under -5, -5 to 0, 0 to 3, 3 to 5, 5 to 8, 8 to 10) and, under 3 degrees, inside each exit-speed band (under 75, 75 to 85, 85 to 95, 95 to 105, 105 up). Errors by games. **Where does our miss of 21.8 of 1,000 lie by launch band, and where does "too few through near, too many far" lie?** For the liners (5 to 10 degrees): the ball's height where it passes the man in MLB (worked from speed and launch, said to be worked out) against what our rule lets him catch.

## Part 4. Worked out on plays already recorded (no arm, no play)
If our men met the ball where MLB's do (part 1's middle by speed and feet to the side), with today's legs and with the three failed forms' legs (574a, 633, 654a; their levers are in the hand-offs): how many balls of 1,000 change hands in each band of feet from the man. **Does MLB's meeting place alone turn "too short far from him" around, and what does it leave near him?** Then how large a chance of not holding the ball, by exit speed and seconds to spare, would be needed near the man to reach MLB's part 3 rows; beside it, what the errors' arm `err` (650) already gives there. **Nothing here is fitted for use: it sizes the parts.**

## Told by the architect (each with what would overturn it)
1. MLB's shortstop meets balls of 95 mph and more within 6 ft of his start depth in the middle, and balls under 75 mph 12 ft or more in: 7 in 10. *Overturned if hard balls are met 10 ft or more in: then MLB charges as ours does and depth isn't the missing part.*
2. Ours meets hard balls 10 ft or more nearer home than MLB: 7 in 10.
3. Half or more of our miss in balls through lies under 3 degrees of launch: 3 in 5. *If it lies in the liners, the miss is height and not reach.*
4. With MLB's meeting place and the weaker legs of 654a, "too many through past 8 degrees from the man" shrinks by half or more: 1 in 2. *If it grows or stays, the meeting place isn't it either, and the plan needs another part.*
5. Near the man, the chance of not holding the ball that MLB's rows ask for rises with exit speed and is under 5 of 100 below 85 mph: 3 in 5.

## Report (section 664)
Lead with part 1's and part 2's middle rows side by side, then part 3's answer in one line, then part 4. Every row with its error and 10th, 50th, 90th where it is a spread. What cancels. Told and got. What isn't measured. Your context at the end (**stop and hand off if it passes 150,000 by your own estimate; parts 1 and 2 first if only two fit**). Branch `claude/r24-07b2f11`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
