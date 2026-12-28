# Step 7b2r5f: is `home` flat? The throw home by its length, and the luck in two parts (paper; nothing in `js/`)

**For:** the runner session (`claude/r24-07b2r4`). **Report:** `state.md` section 585. **Based on:** docs version 538; 577, 577a, 580, 580a, 580b; outside answer 13 (`docs/overhaul/r24/gemini/tagup-luck.md`, the end).

## Why
Outside answer 13's main point: Savant's outfield arm strength is the average of a man's top 10% of throws (true; read on Savant's page), so our throw flies too fast by an amount that grows with its length, and one flat `home` can't stand in for it. It says that tilt alone would make three of 580's puzzles: the run-in, speed worth half, and the outs at .2 to .4 s to spare. And that the luck is two things: what the runner sees before he goes, and what happens after. This paper runs its check. No arm, no build.

## Do (tell your numbers first in `plan.md`, pushed)
1. **By the catch's distance from home** (under 220 ft, 220 to 260, 260 to 300, 300 up; and by the throw's own length): flies, tries of 100, outs of tries; where half go and the width; **`home` fitted in each band** (the turn at .45, the rest as 580). Is it flat? If not, its form: a share of arm strength for the throw's speed, or seconds a foot, with errors, 2026 apart. *The two trade: say what in the data parts a slower throw from a later release.*
2. **One reading with everything in:** seconds to spare, the catch's distance, launch (or hang time), the runner's speed, the arm, the outs, how far he ran in. What is a ft/s of speed worth now (580: .061; Savant's own running splits say .11, `tools/lib/audit/r24arch/out/legs.txt`)? What is left of the run-in's 22 points? Are fast runners in a band of seconds on shallower flies, and by how much?
3. **Where he lets go:** a fielder who catches it coming in releases nearer home. Size it from his run's speed at the catch and the release time, by physics and not by fit; say what part of the run-in it is.
4. **The width inside fixed bands** (distance, launch, field, outs): against .41 pooled.
5. **The luck in two parts**, after the clock's form is mended: one the runner sees (it widens the choice), one he can't (it makes outs on good margins), read together on the goes and the outs; a skewed one tried (a bad throw is late, a good one only on time). Table B again at the best reading: of 100 outs, how many at each distance from the price, beside MLB's 9 22 41 24 4. **Say plainly whether any reading puts the outs where MLB's are.**
6. **The words:** the price's error is hypot(.2, .12), not .2; put it right wherever the sheet said it.

## Rules
- Nothing fitted to the rows that judge it: fit on 2024-25, read 2026; say which tables were read before a form was chosen. Measured or guess on every claim; percentiles beside middles; survivors named (only a runner who went can be out).
- Nothing in `js/`; checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request. Your context is long: if it nears its limit, stop at a pushed commit and say where you are.

## Report (section 585)
The measure first (`home` by distance; speed's worth); the width; the two lucks and the outs' places; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer.
