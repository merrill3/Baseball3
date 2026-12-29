# Step 7b2h8: the chop, by who fields it: the outside answer's checks (paper and the bench; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2h8` from the work branch. **Report:** `state.md` section 648 (two hashes). **Based on:** docs version 598; 584, 584a, 590, 590a, 644b; outside question 15 and its answer (`docs/overhaul/r24/gemini/chop-first-bounce.md`: the fact sheet, the short form and the architect's tests at its end; the answer whole in `gemini/answers/2026-12-29-0524-1.md`).

## Why
590 read MLB's chops as "most of the topspin's push isn't there". The outside answer says our own table shows something else first: with no push the ball is fielded where MLB's is, yet our catcher has far more of them and hits are a third of MLB's, so **the catcher and pitcher are too quick and too clean on a dead ball**; the height of the bounce is a second fault at 60 to 95 mph; and our bench's rows for a push 11 and 17 mm ahead didn't test what they say (the architect read `hop()`: the loss is capped at half the forward speed, the push isn't). Each of those can be checked on what we hold.

## Read first
`CLAUDE.md`; `state.md` 590 and 590a, then 584 and 584a; the question file whole; `tools/lib/audit/r24-07b2h5a/` (`plan.md`, `facts.py`, `chops.py`, `hop1.py`, `q15-facts.md`: the bench and how MLB's chops were read; `r24-07b2f2b/fetch6.sh` for the fetch); `hop()` and the catcher's and pitcher's fielding in `js/core/ball.js`, whole functions (when each starts, how fast each goes, what the pickup and throw take, who is sent). The working arm is `tools/lib/audit/r24-07b2w/arms/hbfw.json`; arms run with `LEVERS=... B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js`.

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
1. **The one check: hits of 100 by who fielded it** (catcher, pitcher, third, first, short or second), by exit speed (30 to 95 in the sheet's bins), under -30 and under -45 degrees, **each year alone; and each fielder's share; and where each fielded it (10th, 25th, 50th, 75th, 90th).** MLB beside ours under today's bounce, "the bat's spin, no push", and the sheet's other rows. **Say what each count is made of:** how "who fielded it" and "where" were read from MLB's record (a stringer's mark or tracked: which column, 631a), and what is left out. By the batter's speed in thirds as well.
2. **Filled-in records.** Among chops under -30 degrees by speed: exact repeats of (speed, angle), the most common pairs and how many balls sit on them; part 1's MLB rows with and without them. 630 found none among high balls; chops weren't looked at.
3. **Where it first lands.** From the height at contact, the angle and the intercept point: feet from the plate's front. Hits, who fields it and where, for balls landing on the plate, inside 3 ft, 3 to 8 ft, beyond; under -45 degrees at 60 to 95 mph above all. Does the plate make the high chops?
4. **The bench, Cross's offset as the coupled rule:** forward speed less (5/7)(D/R)(1 + up) x the downward speed, uncapped, with the spin cut to match; at 11 and 17 mm, on the sheet's own tables. Show how the sheet's 11 and 17 mm rows were made and whether the cap or the 13 ft circle hid the offset. Is "17 mm" then "no push"?
5. **The fielders as coded, and what MLB's plays allow.** In fifteen lines with the lines quoted: the catcher's and pitcher's start, speed, pickup and throw on a ball in front of the plate. Then on paper: what delay, speed or pickup for each, alone, would put part 1's hits by fielder and shares at MLB's under "no push" (fitted on 2024, read on 2025 and 2026; the sprint-speed slope of the sheet's part 4 as a check it wasn't fitted to). **This is a reach reading, not a candidate.** Anything MLB's record measures directly about these fielders (Savant's starts, the catcher's place): use it and say so.
6. **The height.** On paper, with part 5's fielders: what share kept upward, falling with the downward speed, the hard chops' hits ask for (fitted on 2024, read on 2025 and 2026), beside the published range in the answer's part 3. One number for every landing was already in doubt (590a).
7. **The verdict:** the faults by speed band, each with its size in hits a league-season; **every pair that cancels** (590a's: the height against the push on hits); each number a build would need: measured, in the game, a stand-in, or missing; an outside question for anything missing, written, not sent.

## What could cancel
A catcher too quick against a ball too dead; the height against the push (on hits, not on who); filled-in records against real weak chops; spin too high off the bat against a ground that grips too well.

## Rules
Paper and the bench only; no candidate; seeds 561 to 566 stay unspent; if seasons of ours are needed, count spent seeds 631 to 634 and no others; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; no MLB play text with names in any committed file; downloaded data stays outside the repository; run Python on it with `-I`; fetch only what is openly published and don't work round a refusal. Spread and percentiles with every measure; each year alone. Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context reaches 250,000 tokens, stop after the part you are in, write `tools/lib/audit/r24-07b2h8/HANDOFF.md`, and say so.

## Report (section 648)
The answer first: whose fault the chop's miss is, by speed band. Then told and got; the tables; the verdict; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
