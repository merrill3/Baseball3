# Step 7b2q4: the runner who isn't forced, on a ground ball (paper; a scratch copy only if part 5 is reached; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2q4` from the work branch. **Report:** `state.md` section 639 (two hashes). **Based on:** docs version 591; 637 and 637a (the census), 623, 628 and 628a (the infield's choice and what it left), 629 (its build), 638a (the working arm).

## Why
The census (637): on a grounder MLB's runner who isn't forced is thrown out at the next base 319 times a league-season, ours 15; a fielder's choice with an error 294 against 27; the batter takes second on a throw 297 against 158. 628a left a known miss in the same place: with men on first and third and under two out, MLB gets the out at home on 12.2 of 100 grounders, ours on .6, since our infield never comes in. **So two things may be missing: a runner who goes when he needn't, and a defense that plays him.** Which, and how much of each, is this step.

## Read first
`CLAUDE.md`; `state.md` 637 (its rows "Runner out at the next base, not forced", "Fielder's choice", "Batter takes second on the throw") and 637a; 628a's gates and known misses; `tools/lib/audit/r24-07b2o/HANDOFF.md` (MLB's words and Retrosheet's codes: fetching, run order, traps) and `tools/lib/audit/r24-07b2q/HANDOFF.md` with `r24-07b2q2/sheet.md` (the infield's choice as built: `BALL.two.pick`); `tools/lib/audit/r24-07b2f7/HANDOFF.md` for Savant's infield files, which give where each infielder started (a 15 ft grid). The working arm is `tools/lib/audit/r24-07b2w/arms/hbfw.json` (`gametest 1000 7`: `8044a012`); arms run with `LEVERS="$(cat ARM.json)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js`, and without `B3_TWEAK` the levers are silently ignored.

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
1. **The code as it is, in fifteen lines:** on a grounder, what a runner who isn't forced does (read `ball.js` `groundBall` and what it calls, whole; `game.js` where runners are moved); what the defense weighs (`askAt`, `BALL.two.pick`); whether infielders stand anywhere but their one place; what the batter does when the throw goes elsewhere.
2. **MLB by counts, each year alone, whole shapes.** Every grounder to an infielder with a runner who isn't forced (second alone; third alone; second and third; first and third: the man on third; first and second can't have one), by outs (none, one; two apart). For that runner: **held, moved up safe, put out at the next base, put out another way (a rundown)**; for the defense: the out at first, at him, both, none, an error; for the batter: out, safe, second on the throw. **By who fielded it and on which side of the runner the ball was** (to his left or right; in front of him or behind), by how hard it was hit, by score and inning. Tries and outs apart.
3. **Where MLB's infield stands** (Savant's starting places): how deep each infielder starts by state, outs, score and inning. Is "in" a place that can be told from "back" in a 15 ft grid? **A control first: with nobody on, the depths' spread says what the grid can tell.** How often the infield is in with a man on third and under two out, each year; and the runner's and the defense's rows of part 2 again by that depth.
4. **Ours beside,** the same counts on `hbfw` (seeds 631 to 634: already read by 638, so only counted here; play no other seed; never 585 to 590 or 627 to 630). From the log, with the recorder where the log doesn't name a thing; say which.
5. **The rule in plain words:** what MLB's shape says the runner goes on (the side of the ball, the depth of the infield, the contact, the outs) and what the defense throws on. **Each number it would need: measured here, already in the game, or missing.** A candidate on a scratch copy only if every number is measured or already in the game; then `hbfw` beside it on 631 to 634, counted the same way, with every gate of 628a, every A and B gate, double plays of 100 chances by state, runs as a check only. **If a number is missing: no candidate; say what an outside question would ask.**
6. **What it would move elsewhere:** double-play chances, the choice's gates, first and third at home, runs.

## What the player sees (not yours to decide)
Bringing the infield in is a manager's call. **Claude's default, flagged for the owner: computer clubs decide it by MLB's own habit; whether the owner is asked from the dugout is theirs.** Don't design a question.

## What could cancel
A runner who holds too often against a defense that never plays him (no outs either way); outs at the next base against bases gained on the out; the side of the ball inside one total; under two out against two out (with two out he runs on contact and the defense takes first); the batter's extra base against the runner's out; an error on the try against a hit.

## Rules
Paper, and a scratch copy for part 5 only; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; no MLB play text with names in any committed file (counts and stripped phrases only); downloaded data stays outside the repository; fetch only what is openly published and don't work round a refusal. An error over a few seasons is set beside the error over the plays themselves, and the larger is used (636c). Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context is two thirds used before part 5, stop after the part you are in, write `tools/lib/audit/r24-07b2q4/HANDOFF.md`, and say so.

## Report (section 639)
The answer first: which is missing, the runner or the defense, and how much of each, in plays a league-season. Then told and got; the tables (each year); ours beside; the rule; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
