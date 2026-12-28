# Step 7b2g1m: the build sheet for the working bat, m9 (paper; nothing in `js/`)

**For:** the bat session (`claude/r24-07b2g1b`), after its fact sheet for question 14. **Report:** `state.md` section 586. **Based on:** docs version 538; 576a, 578a, 581, 581a, 581b.

## Why
Owner's choice (581b, Dec 28, 2026): m9 is built as the working bat, behind a lever, off by default, recorded as "not passed, far better, with named misses". No gate moves; the bat's goal isn't called passed; the third try (seeds 449 to 452) stays unspent. **m9 exactly as benched in 581; nothing added.** The builder session builds from your sheet, so it must stand alone.

## The sheet (in `tools/lib/audit/r24-07b2g1m/sheet.md`)
1. **Every difference between the base arm (`tools/lib/audit/r24-07b2p2/arms/r1.json`) and m9,** rule by rule: what the game does today (function and lines in `js/core/`, read whole first), what m9 does, each number and the section of `state.md` it was sized in. m8's rules and m9's two (the count's number by class; the turn's speed power).
2. **The lever(s):** names, where in `js/core/tune.js`, `null` by default, the comment for each; the arm file `arms/m9.json` that turns the working bat on over r1.
3. **Proofs the builder must show:** lever off, `gametest.js 1000 7` prints `7aa3cff8`; lever on, the game's own swings give the bench's m9 (a named table of touched balls: direction, place, off-center, exit speed at 10 25 50 75 90 by pair and kind, within the draws' error); new unit tests, listed.
4. **What else m9 moves on the bench against r1,** so nothing surprises the read: misses and fouls of 100 swings by kind of pitch, squared-up share, exit speed, launch, the share of balls fair. Name each pair that cancels (578a's: four-seamers in and out of the corner; misses against fouls).
5. **The read** (not a try): six fresh seasons, **seeds 567 to 572**, beside r1 on the same seeds: the 60 gates and the old 72; the four named misses; strikeouts and misses by kind of pitch (the owner's rule: read, and not clearly worse than today's game); 510c's runs and homers as checks only; spreads between hitters, not only league middles. **Your told numbers for each, written now.**
6. **What the builder must not do:** open any other term; fit anything; touch seeds 449 to 452.

## Rules
- Paper only; nothing in `js/`; checksum `7aa3cff8`. Commit and push; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request.

## Report (section 586)
A short section pointing at the sheet, with your told numbers and anything in the build you think is risky. Message the architect in six lines or fewer.
