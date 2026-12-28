# Step 7b2g1j: the verdict sheet for the bat's last try (paper; nothing in `js/`)

**For:** the bat session (`claude/r24-07b2g1b`). **Report:** `state.md` section 576. **Based on:** docs version 526; 572, 572a, 572b.

## Why
The bat's third try is its last. The owner has allowed the high inside sinker's gate to be set aside as a named miss for step 7d (572b). But on m8's bench one more gate is past the draws' luck in 2024-25 and three on 2026, so the pass rule has to be written, and what m8 should read under it, **before** anything is built. This is not another pass on the door: m8's numbers don't change here.

## Do, in this order (tell your numbers first in `plan.md`, pushed)
0. **The plane.** Run `python3 -I tools/lib/audit/r24arch/plane.py` on one of your pitch files from each year. Savant's notes say `plate_x` and `plate_z` moved from the front of the plate to its middle in 2026; the architect's files read the front plane in every year. Say what yours read. If 2026's are on the middle, stop and message the architect.
1. **The gates' own floor.** MLB against itself on the same 63 pair gates, read exactly as the bench reads ours: redraw MLB's swings by pitcher and by hitter, judge one draw by another (and half against half), 200 times or more. How many gates does MLB fail against itself: the whole spread (10 25 50 75 90), on 2024-25 and on 2026, and 2024-25 against 2026. Which gates fail most often? *This is the number of misses a perfect model shows.*
2. **Outside answer 10's one check** (`docs/overhaul/r24/gemini/high-inside-sinker.md`, the end): high inside sinkers, the four pairs apart, balls met under 20 in and at 20 to 25 in, three tiers (fouls; fair and not squared up; fair and squared up, by Savant's own squared-up reading or exit speed against bat and pitch speed): ours less MLB in direction at the same place, 10 50 90, with errors by people; 2026 beside. Then the same residual by arm angle at the same release width, and by release width at the same arm angle (the `arm_angle` column), the pairs apart.
3. **The pass rule, written out,** for the architect to rule on: the first try's gates at their own widths; the left v left sinker's pair gate set aside (owner's choice, 572b); and how the rest is read given part 1. Then m8 scored under it on the draws you hold, and what a fresh set of draws should read (a spread, not a point).

## Rules
- No gate's width changes; m8's numbers don't change; no new point is scored. Measured or guess on every claim; percentiles beside every middle; 2026 never sets a number.
- Nothing in `js/`; checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request.

## Report (section 576)
The floor first; the check; the rule; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer.
