# Step 7b2g1d: the bat's door, tested again on paper (nothing in `js/`)

**One goal:** say whether the bat's third and last try may be built (charter 5.11 R2, Door B), now that two of 547c's three conditions have moved. Paper only. Report in `state.md` section 554. Branch `claude/r24-07b2g1d` (from the work branch). Opus, medium. *The 7b2g1b session carries it on.*

**What moved since 547c**
- **(a) Pitch speeds are MLB's** (552, 552a): the base is `tools/lib/audit/r24-07b2p/arms/v3.json`. Every table of 547b that was read on our pitches must be made again on v3's (seasons 104 to 107, played with v3; never 449 to 452, which are held for the try).
- **(b) Curves' direction has two measured leads, not yet a cause** (547f; `docs/overhaul/r24/gemini/curves-late.md`, the second half; `tools/lib/audit/r24arch/late554.py`): **surprise** (the lean is -1.6 degrees on curves from pitchers who seldom throw one, -.95 from those who often do; with two strikes every slow kind leans .6 to .9 less, fastballs not at all) and **the arc** (with the swing's length and tilt held, curves' leftover is gone). And the misfit is wider than "late": opposite hands are 4 to 5 degrees too narrow over the 10th to 90th percentile, left against left is shifted whole.
- **(c) A point that meets every gate at once,** 2026 read beside: still to show.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 547b, 547c, 547f, 552 (verdict and part 5), 552a; your own folder `tools/lib/audit/r24-07b2g1b/`; `r24arch/late554.py` and its output. Remake my tables in `late554.py` first: check, don't trust (two things to check hardest: the sign of `attack_direction`, and whether "length held" is saying anything, since length and place run together).

**Do**
1. **Surprise, as the engine could know it.** What a hitter expects of this pitcher in this count is already in the game (`CPU.pitch`'s mix by count; the hitter's set for the pitcher's fastball). On MLB's swings, does one term in *how unexpected the kind was* (the pitcher's own share of that kind in that count, or the like: say which form fits, in its measured shape, not as a line) take the leftover out of **every** kind's table at once (547b's table by kind and depth), in all four hand pairs, on 2024 and 2025, with 2026 beside? Inside kinds as well as between them: 547b's one-cause tests failed exactly there.
2. **The arc.** Is "length and tilt held" a second cause, the same cause, or nothing (collinear with place)? Fit place in steps and length in steps together; say what one hitter's swings at the same place and length show.
3. **The spread** against opposite hands and the whole shift left against left: do (1) or (2) mend them, or are they 547b's other open points (each hitter's own direction, 4.2 degrees apart in MLB and 1.7 in ours)?
4. **Survivors:** our model draws a direction for touched balls only. Missed swings at slow pitches point 2 to 3 degrees more to pull (547f). Say whether the direction and the miss must be drawn together for the gates to hold, and what it costs.
5. **The door:** with the best of (1) to (3), does one point meet all 72 gates of 547b on paper, each read as the mean of six draws, with 2026 beside (say how many it fails there and whether those are inside luck)? **Open** only if every gate is met and the cause of each new term is measured, not fitted to the gates.

**Then say:** open or not. If open: the third try's build in the fewest numbers, each with where it comes from; the gates (written so no number can simply be fitted to them); told numbers for seasons, misses and strikeouts first (552: the bat misses .8 too often now; curves and sweepers 3.7 and 3.0 too often, splitters 2.9 too seldom). If not: what is still missing, and the outside question you would ask.

**Rules:** percentiles beside every middle; measured or guess on every claim; no gate loosened; don't gate a table by the key it is fitted by; survivors named; MLB's files stay outside the repository; checksum `7aa3cff8` (nothing in `js/` changes). **Stop and write the puzzle** if a part has no cause.

**Report** (section 554, in 547b's style): the verdict first; the tables with every cell; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
