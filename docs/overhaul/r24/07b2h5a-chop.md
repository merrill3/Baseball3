# Step 7b2h5a: what a bat can put on a ball: the chop's topspin (paper; nothing in `js/`)

**For:** the ball session (`claude/r24-07b2h4`'s session; branch as it has it). **Report:** `state.md` section 584. **Based on:** docs version 537; 574 (verdict 4 and its tables), 574a, 553, 557, 582a.

## Why
574 found why hits on chops are too few: our topspin rule, a line through ordinary grounders, runs on to 6,000 to 9,000 rpm on chops, and the first bounce then speeds the ball up. Stopping its growth at -30 degrees gave the catcher his chops (37, 15, 10 of 100 against MLB's 38, 18, 7) and brought hits on chops from 5 to 9 short to within 2. 574a ruled it a step of its own (7b2h5), **with a paper first: "stop at -30" was sized on who fields chops, an outcome; the rule should come from what a bat can do.** The engine seat is free, so if this paper ends in a rule and a bench pass, the build can follow.

## Do (tell your numbers first in `plan.md`, pushed)
1. **Read the code first** and write down, function by function, how a ball's spin off the bat is set today (the line and its numbers in `js/core/tune.js` near `BALL.low` and the `spin:` comment; the collision in the swing; 557's finding that the line gives less topspin than our own collision in the same swing) and how a bounce uses it.
2. **What is published** (search; say source, what was measured, on how many balls): spin off the bat against launch angle and offset for topped balls (Nathan; Cross; Kensrud and Smith; Sawicki, Hubbard and Stronge; any lab or tracked data), the most a bat can put on, and what a bounce does to a ball with heavy topspin. Published, reasoning and guess kept apart.
3. **The form physics gives:** spin against how far under or over the ball's middle the bat meets it, with friction's limit (the ball slides, then rolls on the bat). Where does it stop growing? Is it launch angle that should carry it, or the offset and the bat's speed?
4. **MLB's side, outcomes only as checks:** chops (under -30 and under -45 degrees) by exit speed: who fields them, how far out, hits of 100, the batter's time to first where public. Percentiles; 2026 apart; survivors named (a chop that dies in front of the plate is seen only as an out or a hit).
5. **Candidates on the bench** (MLB's balls through our field, the lever on a scratch copy; g4 as the base): the physics form with its own numbers, beside "stop at -30" and today's. Read: who has chops, feet out, hits on chops by speed (574 saw 13 too many at 50 to 60 mph), the 66 reach cells on **Savant's own distance** (579a), launch, double plays, balls through of 1,000, infield hits (582: they hang on the back door too; say how the two interact). Both sets of years.
6. **If one form stands by physics and passes the bench:** the sheet for a build (what changes, function by function; the proofs; the gates and their first-try widths; told numbers for six fresh seasons, seeds 561 to 566). If none does: what is missing.

## Rules
- A number in the rule comes from physics or a published measure, not from the rows that judge it. Measured or guess on every claim. Nothing mended that cancels against something else without naming the pair (hits on chops against infield hits; the pitcher's and catcher's shares).
- Nothing in `js/`; checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request. If your context is near its limit, say so and stop at a pushed commit.

## Report (section 584)
The measure first (the spin a bat can give, against ours); the form; the bench; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer.
