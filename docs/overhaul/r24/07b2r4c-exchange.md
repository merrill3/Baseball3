# Step 7b2r4c: the outfielder's catch-to-release, and why the tag-up to third looks quick (paper; nothing in `js/`). The 7b2r4 session, after 7b2r4b, branch `claude/r24-07b2r4`

**One goal:** the outside answer to question 8 (`docs/overhaul/r24/gemini/throw-home.md`, the end; `state.md` 569) says the throw home isn't slow: **our defense lacks a real catch-to-release at every base** (ours: .05 s after a catch, plus a turn of 0 to .5 on throws home; Savant's catchers, set and still: .65), and the fit hid it at third. **Test that on your plays, and say what the runner's clock should be built with.** Report in `state.md` **570**. Opus, medium. Short; commit and push after each part; read this brief again if you are compacted.

🚩 **Corrected (569a): the goal's "ours: .05 s after a catch" is wrong.** The game's catch-to-release is `xfer`, .90 to .95 s, with the turn on top on throws home. The tests below stand, with .93 as our starting exchange; test 6 asks whether one free exchange for both bases comes out at ours, and what is left at home. Add: the logged catch-to-release table, and the four clocks added up (fly and hit, third and home).

**Tell first** (in `plan.md`, pushed before measuring): for each test, what you expect.

**Do**
1. **The mismatch in the prompt** (mine): a hand sum at 265 ft gives the runner -.6 s, the table's 25th percentile (about 280 ft) +.06. Which settings printed 561's percentiles of seconds to spare? Give seconds to spare, third to home, by depth (220 to 250, 250 to 280, 280 to 310, 310 up) at 10 50 90, with the settings named.
2. **Is third's clock told apart from third's asking?** (a) The error of home's and third's seconds with every other number free to move (a profile, not one at a time). (b) Made-up runners with home +.45 and **third +.5**, asking as MLB's price says (a try for third with one out must be safe 89 of 100): does the fit give +.5 back, or +.07?
3. **The race alone:** out against safe among those who tried, by base, no holds in it: the seconds each base asks.
4. **None out and one out apart,** by base.
5. **Second to third on routine high flies only** (long hang time, the catch sure), and, if the plays' words or the runner's place say it, runners who were on the bag at the catch. *A runner at second goes halfway on a ball that may drop and then can't tag: those read as holds.*
6. **The fit with a real exchange in it:** one catch-to-release for both bases (free; and held at .65, .8, .95), the turn on top by angle at both bases, the flight as plain air drag (beside our rule), then what is left at home less third. **Is what is left at the plate about +.15 to +.25 (the answer's guess for the catcher's sweep tag), and is it the same on hits?** On hits: with the exchange in, how much of the pick-up's .33 (7b2r4b's number on g4) is left?
7. **Faults that cancel:** if third's clock was hiding a missing exchange, what was hiding with it (the runner's start from second, his asking, our flight rule .04 of release speed slow against tracked throws)?

**Then say:** the numbers 7b2r5 should be built with (the exchange, the turn, the tag at the plate, the pick-up, the runner from second), each measured or a guess with its error, 2026 apart; and what is still without a cause.

**Rules:** percentiles beside middles; fit on 2024 and 2025, read 2026 apart; no gate changed; nothing in `js/` (checksum `7aa3cff8`); MLB's files stay outside the repository; Montreal's and Denver's parks out as before. Tools under `tools/lib/audit/r24-07b2r4c/`. Leave `docs/plan.md` and the map to the architect; merge nothing to the work branch; no pull request. Message the architect in ten lines or fewer when done.
