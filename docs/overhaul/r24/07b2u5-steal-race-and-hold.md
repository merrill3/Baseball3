# Step 7b2u5: the steal's race in seconds, and Hold (a paper)
*The architect's brief, Dec 29, 2026. Opus, medium. Report as `state.md` section 663. No candidate, no new seeds, nothing in `js/` or `tools/tests`. Four parts; commit and push after each.*

## Why (661, 661a, 662, 662a)
- The runner's side now reads like MLB in who tries (662), but **a lasting foot at release is worth 7.2 men caught of 100 tries for MLB's 2.5 (error 1.0)**, and on the same tries a foot is worth 1.8 times MLB's in log odds (-.370 for -.203). More luck on a try raised the outs (24.9, then 30.9 of 100); no lever on the runner's side moves the foot.
- 🚩 **Owner's choice, Dec 29, 2026: a hidden pitcher rating named Hold** (DESIGN.md 10.2): how well a pitcher keeps a runner close. MLB: what a pitcher lets a runner gain is the pitcher's own and lasts (661). The owner also asked whether the new ratings complicate things, so **the first thing this paper settles is whether Hold is something we already have** (`state.md` 661e).
- The architect's reading, **not measured, and this paper's to test:** our race is too narrow in seconds (one delivery of 1.05 s for every pitcher, one `STEAL.sd` of .12 s, every throw alike), so every foot counts too much.

## Read only this
`CLAUDE.md`; this brief; `tools/lib/audit/r24-07b2u4/HANDOFF.md` (the copies, the arm `arms/who.json`, `emu662.py` and `luck662.py`, which work out levers on seasons already played); `tools/lib/audit/r24-07b2u3/part2.py`, `part3` and `part4.py` with `out/part3.txt`, `out/part4.txt` (MLB's pitchers and catchers as 661 read them, and the fetch of Savant's pages); in `js/core/`: `stealMargin`, `steal`, `stealOdds` in `ball.js`, `STEAL` and `CPU.steal` in `tune.js`, `steal` in `manager.js`. **Don't read `state.md` or other papers whole.** Savant's public pages one request at a time, a plain generic User-Agent; a refusal is left alone. Downloaded tables stay outside the repository. **Counts and ids only in any output or committed file: no player's name.**

## Part 1. Is Hold something we already have? (MLB)
From Savant's pitcher running-game page (661's), pitchers with enough opportunities, 2024 to 2026: what a pitcher lets a runner gain on pitches the runner stayed on (and on tries), against: his hand; his fastball's speed; his height if the page or another public table has it; his share of pitches that are fastballs; his extension; starter or reliever; walks and strikeouts a batter. Give each tie (r, with its error) and **how much of the spread between pitchers all of them together explain, right-handers and left-handers apart.** 10th, 50th, 90th of the gain allowed by hand. Does it last as well after those are taken out (next year r)? Selection: do pitchers who are easy to run on face fewer chances (pulled, or pitching with a base open less)?
**Say plainly: is Hold its own thing, or mostly something named above?**

## Part 2. MLB's race in seconds
- **The catcher's side.** From Savant's pop-time page by catcher and season (pop time to second on tries, exchange, arm) and the catcher's page 661 used: men caught of 100 tries against the catcher's time, per tenth of a second, with pitchers held as 661 did if it can be done; the spread between catchers in seconds (10th, 50th, 90th) and how much lasts. The same for third if the numbers bear it.
- **The pitcher's side.** Men caught of 100 tries against him per foot he allows on tries, and tries against per foot allowed on held pitches (661 has these in log odds: give them in points too).
- **Put together:** from "outs for a tenth of a second" and "outs for a foot", how many seconds a foot at release stands for in MLB, and the race's spread in seconds that MLB's slopes imply at 21.7 out of 100. Say what is measured and what is worked out.
- If no public table gives seconds for the pitcher's delivery, say so; don't estimate it from video or prose.

## Part 3. Ours, the same rows (the arm `who`, seeds 675 to 678, seasons already played or replayed)
The same slopes in ours: outs for a tenth of a second of our catcher's time (`xfer`, the throw), for a foot; the spread between our catchers and pitchers; and every piece of our race in seconds (`delivery`, the pitch's flight, `xfer`, the throw, `BALL.tag`, the runner's time) with its spread from play to play and from player to player, beside MLB's where part 2 has it. **Which pieces have no spread at all in ours.**

## Part 4. What an arm would need (worked out, not played)
With `emu662.py` on seasons already played: for a grid of luck (.08 to .30), a shift of the race's level (seconds given to every runner or taken), the runner's misjudgment (`judge` .4 to 1.0 of today's) and a spread between pitchers of the size part 1 measures: which sets bring **a lasting foot to MLB's 2.5 (within its error), outs of 100 tries to 21.7, the thirds by gain to 24.8, 20.6, 15.5, and tries to MLB's**, all at once; or that none does. Third base beside it (28.1 out of 100 for 19.1). **No arm is played or judged; no fitted number here is an input until a candidate's brief says so.**

## Told by the architect (each with what would overturn it)
1. MLB's men caught move by 4 to 9 points for a tenth of a second of the catcher's time, ours by 12 or more: 3 in 5. *Overturned if MLB's is as steep as ours: then MLB's race isn't wider and the reading in 662a is wrong.*
2. Beyond his hand, all the named measures together explain under a quarter of the spread between pitchers in gain allowed: 7 in 10. *If over half, Hold is mostly something we have, and that goes to the owner before anything is built.*
3. Left-handers and right-handers differ more between the groups than pitchers do inside either: 3 in 5.
4. Some set in part 4 reaches all four at once, with luck between .15 and .25 and the level moved: 1 in 2. *If none does, the form of the race (a margin and one noise) is what's wrong, and that is a question for outside.*
5. Catchers differ by under .08 s between the 10th and 90th in ours and over .12 s in MLB: 1 in 2 (I haven't read ours).

## Report (section 663)
Lead with part 1's plain answer on Hold, then the race's spread in seconds, MLB and ours. Every row with its error, 10th, 50th, 90th where it is a spread, by season where it can be. What cancels. Told and got. What isn't measured. Your context at the end (**stop and hand off if it passes 150,000 by your own estimate**). Branch `claude/r24-07b2u5`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
