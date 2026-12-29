# Step 7b2h9: who takes a ball two fielders can reach, and what a fast batter is worth on a grounder (paper and the bench; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2h9` from the work branch. **Report:** `state.md` section 652 (two hashes). **Based on:** docs version 602; 648, 648a; 584; `tools/lib/audit/r24-07b2h8/` (the bench, the tosser, the readers, `arms/`).

## Why
648 found two things that are ours to read without a new measurement. **One: MLB's hits rise 3.3 of 100 for each ft/s of the batter's sprint speed on chops under 70 mph; ours 1.6 to 2.2**, and the first suspect is `BALL.adapt` (.7: the infield makes up 70 of 100 of a fast batter's gain; sized in Session 20 on a yardstick of its day, `state.md` 5597 and 5890 in line numbers). That is what Speed is worth on the infield, on every grounder, not only chops. **Two: our pitcher takes balls MLB's third baseman takes** (third has 8 of 100 soft chops, MLB 17; MLB's third picks up as near as 50 ft, ours seldom inside 72), and our code gives a ball to the first fielder in a fixed list who could have it (`GLOVES`, `ball.js` 666; `firstStop()`).

## Read first
`CLAUDE.md`; `state.md` 648 and 648a whole; `js/core/ball.js` `firstStop()`, the lines round 906 (`hurry`), `safeBy()`; the whole function each time before saying what it does. The working arm is `tools/lib/audit/r24-07b2w/arms/hbfw.json`.

## Tell first (pushed before each part is read).

## Parts
1. **The slope, everywhere.** MLB: hits of 100 for each ft/s of sprint speed on ALL ground balls (launch under 10), by who has it, exit speed band, launch band, direction, and the batter's side (a left-handed batter starts nearer first: control for it, and for what kinds of balls fast batters hit; say what the slope is within one batter-kind of ball). Each year; errors. The same for ours on the bench and in played seasons already counted (no new seeds). **The spread too:** how hits differ between the slowest and fastest tenth of batters, 10th to 90th.
2. **`adapt`'s part.** On the bench, `adapt` at .7, .35 and 0 (levers only; prove each arm differs): the slope by fielder beside MLB's; what else moves (hits' level by fielder, double plays if the bench holds them). Where .7 came from and whether what it was sized on still stands. **Is there a sign in MLB that infielders hurry for fast batters** (throw speeds or exchange times by the batter's speed, from what is openly published; arm-strength pages give throws by fielder, not by batter: say plainly if it can't be read)?
3. **Who has it when two can.** MLB: at the same place a ball is picked up (feet from home, direction) and speed, the split between pitcher, catcher, third and first; where each one's share crosses half. Ours beside it. Rules tried on the bench as readings, not candidates: the fixed list (today); who gets there first; who has the better play at first (time to release plus throw). Which gives MLB's shares by place, and the hits with it.
4. **The third baseman's start and charge.** Positioning pages (`/root/w/pos`, per plate appearance): third's depth by the batter's sprint speed, side, outs and men on. How far in for the fastest fifth? Ours stands in one place. What the pick-up feet (50 65 85 96 107) ask for: a nearer start, an earlier break, or a faster charge.
5. **What cancels** (648's pairs carried: the push against quick men; the pitcher's excess against third's lack; heavy braking against height) and any new pair. Survivorship: who is left out of the sprint pages (few runs), and whether slow chops by fast batters are bunts for hits in disguise.
6. **The verdict:** a table of what a build would need, each measured, fitted or missing. **No candidate.**

## Rules
Paper and the bench; no candidate; no seeds; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; no MLB play text with names in any committed file; downloaded data outside the repository, Python on it with `-I`; fetch only what is openly published and don't work round a refusal. Spread and percentiles with every measure; each year alone. Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context reaches 250,000 tokens, stop after the part you are in, write `tools/lib/audit/r24-07b2h9/HANDOFF.md`, and say so in the report.

## Report (section 652)
The answer first: what a ft/s is worth in MLB and in ours, and why they differ. Then told and got; the tables; the verdict; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
